"""Held-out-size generalization benchmark on six-axis lattice patches.

Train: rectangular 6D patches with side lengths independently in {2, 3}.
Test: entirely held-out 4x4x4x4x4x4 patches.
A single node/axis coordinate is masked; neighbouring nodes provide legitimate
local context. Entire patch instances, never node partitions, are the samples.

Run:
  pip install torch
  python -m neural_network.patch_generalization --seeds 3 --epochs 25
"""
from __future__ import annotations
import argparse
import itertools
import json
import math
import random
import statistics
from functools import reduce
from operator import mul

TAU=(1.0+math.sqrt(5.0))/2.0
NORM=math.sqrt(1.0+TAU*TAU)


def grid_patch(shape):
    """Return normalized 6D grid coordinates and undirected axis-labelled edges."""
    if len(shape)!=6 or any(int(n)<2 for n in shape):
        raise ValueError("shape must contain six side lengths, each >= 2")
    raw=list(itertools.product(*(range(int(n)) for n in shape)))
    coords=[tuple(v/(shape[i]-1) for i,v in enumerate(point)) for point in raw]
    index={point:i for i,point in enumerate(raw)}
    edges=[]
    for point in raw:
        src=index[point]
        for axis in range(6):
            if point[axis]+1 < shape[axis]:
                other=list(point); other[axis]+=1
                edges.append((src,index[tuple(other)],axis))
    return coords,tuple(edges)


def feature_matrix(coords,target_node,mask_axis):
    """18 features: six visible coords, six mask flags, three p and three w."""
    rows=[]
    for node,coord in enumerate(coords):
        visible=list(coord); mask=[0.0]*6
        if node==target_node:
            visible[mask_axis]=0.0
            mask[mask_axis]=1.0
        physical=[]; internal=[]
        for i in range(3):
            left,right=visible[2*i],visible[2*i+1]
            physical.append((left+TAU*right)/NORM)
            internal.append((-TAU*left+right)/NORM)
        rows.append(visible+mask+physical+internal)
    return rows


def parameter_count(model):
    return sum(p.numel() for p in model.parameters())


def _torch_components():
    try:
        import torch
        from torch import nn
        import torch.nn.functional as F
    except ImportError as exc:
        raise SystemExit("PyTorch is required: pip install torch") from exc
    torch.set_num_threads(1)

    class MessageLayer(nn.Module):
        def __init__(self,width,anisotropic):
            super().__init__()
            self.self_map=nn.Linear(width,width)
            self.maps=nn.Parameter(torch.empty(6 if anisotropic else 1,width,width))
            self.anisotropic=anisotropic
            nn.init.xavier_uniform_(self.maps)
        def forward(self,x,src,dst,labels):
            out=self.self_map(x)
            for axis in range(6):
                selected=labels==axis
                s,d=src[selected],dst[selected]
                weight=self.maps[axis if self.anisotropic else 0]
                aggregate=torch.zeros_like(x)
                aggregate.index_add_(0,d,x[s]@weight)
                degree=torch.zeros((x.shape[0],1),dtype=x.dtype,device=x.device)
                degree.index_add_(0,d,torch.ones((d.numel(),1),dtype=x.dtype,device=x.device))
                out=out+aggregate/degree.clamp_min(1.0)
            return F.relu(out)

    class PatchNet(nn.Module):
        def __init__(self,anisotropic):
            super().__init__()
            width=33 if anisotropic else 60
            self.input=nn.Linear(18,width)
            self.layer1=MessageLayer(width,anisotropic)
            self.layer2=MessageLayer(width,anisotropic)
            self.output=nn.Linear(width,6)
        def forward(self,x,src,dst,labels):
            h=F.relu(self.input(x))
            h=self.layer1(h,src,dst,labels)
            h=self.layer2(h,src,dst,labels)
            return self.output(h)
    return torch,nn,F,PatchNet


def _graph_tensors(torch,edges):
    src=[]; dst=[]; labels=[]
    for a,b,axis in edges:
        src.extend((a,b)); dst.extend((b,a)); labels.extend((axis,axis))
    return (torch.tensor(src,dtype=torch.long),
            torch.tensor(dst,dtype=torch.long),
            torch.tensor(labels,dtype=torch.long))


def _sample(rng,shape,cache):
    key=tuple(shape)
    if key not in cache:
        coords,edges=grid_patch(key)
        cache[key]=(coords,_graph_tensors(cache["torch"],edges))
    coords,graph=cache[key]
    node=rng.randrange(len(coords)); axis=rng.randrange(6)
    return coords,graph,node,axis


def _features_tensor(torch,coords,node,axis):
    return torch.tensor(feature_matrix(coords,node,axis),dtype=torch.float32)


def _evaluate(model,samples,torch,cache):
    model.eval(); errors=[]; baseline=[]
    with torch.no_grad():
        for coords,graph,node,axis in samples:
            src,dst,labels=graph
            x=_features_tensor(torch,coords,node,axis)
            prediction=float(model(x,src,dst,labels)[node,axis])
            truth=coords[node][axis]
            errors.append((prediction-truth)**2)
            baseline.append((0.5-truth)**2)
    return math.sqrt(statistics.mean(errors)),math.sqrt(statistics.mean(baseline))


def run_one(model_name,seed,epochs,graphs_per_epoch):
    torch,nn,F,PatchNet=_torch_components()
    random.seed(seed); torch.manual_seed(seed)
    rng=random.Random(seed+81031)
    cache={"torch":torch}
    model=PatchNet(model_name=="anisotropic")
    optimizer=torch.optim.Adam(model.parameters(),lr=0.003)
    best=float("inf"); best_state=None
    for epoch in range(epochs):
        model.train()
        for k in range(graphs_per_epoch):
            shape=tuple(rng.choice((2,3)) for _ in range(6))
            coords,graph,node,axis=_sample(rng,shape,cache)
            x=_features_tensor(torch,coords,node,axis)
            src,dst,labels=graph
            optimizer.zero_grad()
            prediction=model(x,src,dst,labels)[node,axis]
            target=torch.tensor(coords[node][axis],dtype=torch.float32)
            loss=F.mse_loss(prediction,target)
            loss.backward(); optimizer.step()
        # Validation uses new graph instances from the training size family.
        val_rng=random.Random(seed*10000+epoch+5000)
        validation=[]
        for j in range(4):
            shape=tuple(val_rng.choice((2,3)) for _ in range(6))
            validation.append(_sample(val_rng,shape,cache))
        val_rmse,_=_evaluate(model,validation,torch,cache)
        if val_rmse<best:
            best=val_rmse
            best_state={k:v.detach().clone() for k,v in model.state_dict().items()}
    if best_state is not None:
        model.load_state_dict(best_state)
    # Balanced, deterministic test: 4 coordinate levels x 6 masked axes.
    # This avoids a noisy six-example baseline estimate on a 4^6 patch.
    test_shape=(4,4,4,4,4,4)
    coords,graph=grid_patch(test_shape)
    graph=_graph_tensors(torch,graph)
    test=[]
    for axis in range(6):
        for level in range(4):
            point=[(level+i+axis)%4 for i in range(6)]
            point[axis]=level
            node=sum(point[i]*math.prod(test_shape[i+1:]) for i in range(6))
            test.append((coords,graph,node,axis))
    test_rmse,baseline_rmse=_evaluate(model,test,torch,cache)
    return {"model":model_name,"seed":seed,"epochs":epochs,
      "training_shapes":"each side independently 2 or 3",
      "test_shape":[4,4,4,4,4,4],"test_nodes_per_patch":4096,"balanced_test_examples":24,
      "parameters":parameter_count(model),"best_validation_rmse":best,
      "test_rmse":test_rmse,"constant_0.5_baseline_rmse":baseline_rmse,
      "status":"NUMERIC_HELD_OUT_PATCH_SIZE"}


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seeds",type=int,default=3)
    p.add_argument("--seed",type=int,default=31)
    p.add_argument("--epochs",type=int,default=25)
    p.add_argument("--graphs-per-epoch",type=int,default=4)
    p.add_argument("--output",default="q6_patch_generalization_results.json")
    a=p.parse_args()
    if min(a.seeds,a.epochs,a.graphs_per_epoch)<1:
        p.error("seeds, epochs and graphs-per-epoch must be positive")
    names=("anisotropic","isotropic")
    results=[run_one(name,seed,a.epochs,a.graphs_per_epoch)
             for seed in range(a.seed,a.seed+a.seeds) for name in names]
    summary={}
    for name in names:
        rows=[r for r in results if r["model"]==name]
        values=[r["test_rmse"] for r in rows]
        summary[name]={"mean_test_rmse":statistics.mean(values),
          "sample_sd_test_rmse":statistics.stdev(values) if len(values)>1 else 0.0,
          "runs":len(values),"parameters":rows[0]["parameters"]}
    gap=abs(summary["anisotropic"]["parameters"]-summary["isotropic"]["parameters"])/max(
        summary["anisotropic"]["parameters"],summary["isotropic"]["parameters"])
    output={"results":results,"summary":summary,
      "comparison":{"relative_parameter_gap":gap,"parameter_budget_gap_percent":100*gap,
       "training_test_graph_sizes_disjoint":True,
       "warning":"This tests size extrapolation within one synthetic six-axis grid family, not transfer to unrelated graph topologies or a physical system."},
      "status":"NUMERIC_MULTI_SEED_HELD_OUT_PATCH_SIZE"}
    rendered=json.dumps(output,indent=2)
    print(rendered)
    with open(a.output,"w",encoding="utf-8") as f: f.write(rendered+"\n")


if __name__=="__main__":
    main()
