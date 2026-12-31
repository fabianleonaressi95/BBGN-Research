"""Leakage-controlled Q6 benchmark: anisotropic vs isotropic message passing.

Run: pip install torch && python -m neural_network.train_q6 --model both --epochs 300 --seeds 5
Each split uses its own induced subgraph, preventing cross-partition message passing.
"""
from __future__ import annotations
import argparse, json, random, statistics
try:
    import torch
    from torch import nn
    import torch.nn.functional as F
except ImportError as exc:
    raise SystemExit("PyTorch is required: pip install torch") from exc
from neural_network.q6_geometry import antipodal_orbit_split, bits_of, induced_edges, paired_golden_projection
torch.set_num_threads(1)

def graph_tensors(states):
    local={s:i for i,s in enumerate(states)}
    src,dst,labels=[],[],[]
    for e in induced_edges(states):
        a,b=local[e.source],local[e.target]
        src.extend((a,b)); dst.extend((b,a)); labels.extend((e.bit_index,e.bit_index))
    return (torch.tensor(src,dtype=torch.long),torch.tensor(dst,dtype=torch.long),torch.tensor(labels,dtype=torch.long))

def make_features(states,masks):
    bits=torch.tensor([bits_of(s) for s in states],dtype=torch.float32)
    visible=bits.clone(); rows=torch.arange(len(states)); visible[rows,masks]=0.0
    mask=F.one_hot(masks,num_classes=6).float()
    coords=[]
    for row in visible.tolist():
        p,w=paired_golden_projection(row); coords.append((*p,*w))
    return torch.cat((visible,mask,torch.tensor(coords,dtype=torch.float32)),dim=1),bits

class MessageLayer(nn.Module):
    def __init__(self,width,anisotropic):
        super().__init__(); self.self_map=nn.Linear(width,width); self.anisotropic=anisotropic
        self.edge_maps=nn.Parameter(torch.empty(6 if anisotropic else 1,width,width))
        nn.init.xavier_uniform_(self.edge_maps)
    def forward(self,x,src,dst,edge_axis):
        out=self.self_map(x)
        for axis in range(6):
            selected=edge_axis==axis; s,d=src[selected],dst[selected]
            weight=self.edge_maps[axis if self.anisotropic else 0]
            aggregate=torch.zeros_like(x); aggregate.index_add_(0,d,x[s]@weight)
            degree=torch.zeros((x.shape[0],1),dtype=x.dtype,device=x.device)
            degree.index_add_(0,d,torch.ones((d.numel(),1),dtype=x.dtype,device=x.device))
            out=out+aggregate/degree.clamp_min(1.0)
        return F.relu(out)

class Q6Net(nn.Module):
    def __init__(self,anisotropic,width=None):
        super().__init__()
        # Near-match total parameter budgets: anisotropic width 64, isotropic width 118.
        width=width if width is not None else (64 if anisotropic else 118)
        self.input=nn.Linear(18,width)
        self.layer1=MessageLayer(width,anisotropic); self.layer2=MessageLayer(width,anisotropic)
        self.output=nn.Linear(width,6)
    def forward(self,x,src,dst,axis):
        return self.output(self.layer2(self.layer1(F.relu(self.input(x)),src,dst,axis),src,dst,axis))

def evaluate(model,states,graph):
    model.eval(); src,dst,axis=graph
    masks=torch.tensor([s%6 for s in states],dtype=torch.long)
    x,target=make_features(states,masks); rows=torch.arange(len(states))
    with torch.no_grad():
        logits=model(x,src,dst,axis)
        pred=(torch.sigmoid(logits[rows,masks])>=0.5).float()
        return float((pred==target[rows,masks]).float().mean())

def run_one(name,seed,epochs,lr):
    random.seed(seed); torch.manual_seed(seed)
    split=antipodal_orbit_split(seed)
    graphs={k:graph_tensors(v) for k,v in split.items()}
    model=Q6Net(name=="anisotropic"); optimizer=torch.optim.Adam(model.parameters(),lr=lr)
    train=split["train"]; src,dst,axis=graphs["train"]; best=-1.0; best_state=None
    for epoch in range(epochs):
        masks=torch.tensor([(s+epoch)%6 for s in train],dtype=torch.long)
        x,target=make_features(train,masks); rows=torch.arange(len(train))
        model.train(); optimizer.zero_grad(); logits=model(x,src,dst,axis)
        loss=F.binary_cross_entropy_with_logits(logits[rows,masks],target[rows,masks])
        loss.backward(); optimizer.step()
        score=evaluate(model,split["validation"],graphs["validation"])
        if score>best:
            best=score; best_state={k:v.detach().clone() for k,v in model.state_dict().items()}
    if best_state is not None: model.load_state_dict(best_state)
    return {"model":name,"seed":seed,"epochs":epochs,"split":"antipodal_orbit_induced_subgraphs",
      "partition_nodes":{k:len(v) for k,v in split.items()},
      "partition_undirected_edges":{k:len(induced_edges(v)) for k,v in split.items()},
      "parameters":sum(p.numel() for p in model.parameters()),
      "best_validation_accuracy":best,"test_accuracy":evaluate(model,split["test"],graphs["test"]),
      "status":"NUMERIC_SINGLE_RUN"}

def main():
    p=argparse.ArgumentParser(); p.add_argument("--model",choices=("anisotropic","isotropic","both"),default="both")
    p.add_argument("--epochs",type=int,default=300); p.add_argument("--seed",type=int,default=17)
    p.add_argument("--seeds",type=int,default=5); p.add_argument("--lr",type=float,default=1e-2)
    a=p.parse_args()
    if a.epochs<1 or a.seeds<1: p.error("--epochs and --seeds must be positive")
    names=("anisotropic","isotropic") if a.model=="both" else (a.model,)
    results=[run_one(n,s,a.epochs,a.lr) for s in range(a.seed,a.seed+a.seeds) for n in names]
    summary={}
    for n in names:
        vals=[r["test_accuracy"] for r in results if r["model"]==n]
        summary[n]={"mean_test_accuracy":statistics.mean(vals),
          "stdev_test_accuracy":statistics.stdev(vals) if len(vals)>1 else 0.0,"runs":len(vals)}
    counts={n:next(r["parameters"] for r in results if r["model"]==n) for n in names}
    gap=(abs(counts["anisotropic"]-counts["isotropic"])/max(counts.values())) if len(counts)==2 else 0.0
    print(json.dumps({"results":results,"summary":summary,
      "comparison":{"parameters_by_model":counts,"relative_parameter_gap":gap,
       "parameter_budgets_matched_within_1_percent":gap<=0.01,
       "warning":"Widths differ to approximately match parameter budgets. This remains a tiny fixed-graph benchmark; no architectural superiority follows from these scores."},
      "status":"NUMERIC_MULTI_SEED"},indent=2))
if __name__=="__main__": main()
