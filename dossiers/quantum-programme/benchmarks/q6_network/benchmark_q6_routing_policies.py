#!/usr/bin/env python3
"""Compare route-allocation policies under a shared finite-memory repeater toy model.

Multipath means each demand chooses one route from a set of edge-disjoint candidate
paths (not simultaneous splitting of one Bell pair across paths). See documentation.
"""
import argparse, json, statistics
import networkx as nx
import numpy as np

N=64; P_LINK=0.35; P_SWAP=0.90; W0=0.90; COHERENCE=40.0
CUTOFF=20; F_MIN=0.80; MEMORY_PER_NODE=6
POLICIES=["shortest","q6_coordinate","load_aware","multipath_least_load","multipath_stochastic"]

def q6_graph():
    g=nx.Graph(); g.add_nodes_from(range(N))
    for x in range(N):
        for bit in range(6):
            y=x^(1<<bit)
            if x<y:g.add_edge(x,y)
    return g

def make_graphs(seed, random_graphs):
    graphs={"Q6":q6_graph(),"Ring_C64":nx.cycle_graph(N),
            "Grid_8x8":nx.convert_node_labels_to_integers(nx.grid_2d_graph(8,8))}
    for k in range(random_graphs):
        graphs[f"Random_6reg_{k:02d}"]=nx.random_regular_graph(6,N,seed=seed+k)
    return graphs

def q6_coordinate_path(source,target):
    x=int(source); target=int(target); path=[x]
    for bit in range(6):
        if ((x^target)>>bit)&1:
            x ^= (1<<bit); path.append(x)
    return path

def path_score(path, edge_load, node_load):
    score=0.0
    for u,v in zip(path,path[1:]):
        score += 1.0 + 2.0*edge_load.get((min(u,v),max(u,v)),0)
    score += 0.5*sum(node_load.get(v,0) for v in path[1:-1])
    return score

def assign_paths(graph,pairs,policy,rng,is_q6=False,k_paths=3):
    edge_load={}; node_load={}; assigned=[]
    for source,target in pairs:
        if policy=="q6_coordinate" and is_q6:
            path=q6_coordinate_path(source,target)
        elif policy=="load_aware":
            def weight(u,v,attrs):
                return 1.0+2.0*edge_load.get((min(u,v),max(u,v)),0)+0.25*(node_load.get(u,0)+node_load.get(v,0))
            path=nx.shortest_path(graph,source,target,weight=weight)
        elif policy in ("multipath_least_load","multipath_stochastic"):
            try:
                candidates=[list(p) for p in list(nx.edge_disjoint_paths(graph,source,target,cutoff=k_paths))[:k_paths]]
            except (nx.NetworkXError,nx.NetworkXNoPath):
                candidates=[]
            if not candidates:
                path=nx.shortest_path(graph,source,target)
            elif policy=="multipath_least_load":
                path=min(candidates,key=lambda p:(path_score(p,edge_load,node_load),len(p),p))
            else:
                scores=np.array([path_score(p,edge_load,node_load) for p in candidates],dtype=float)
                weights=np.exp(-(scores-scores.min())/1.5); weights/=weights.sum()
                path=candidates[int(rng.choice(len(candidates),p=weights))]
        else:
            path=nx.shortest_path(graph,source,target)
        assigned.append(path)
        for u,v in zip(path,path[1:]):
            e=(min(u,v),max(u,v)); edge_load[e]=edge_load.get(e,0)+1
        for v in path[1:-1]:node_load[v]=node_load.get(v,0)+1
    return assigned

def simulate_paths(paths,rng,horizon):
    flows=[{"path":p,"links":{},"done":False} for p in paths]
    occupancy=[0]*N; max_occupancy=0; attempts=0; swaps=0
    for slot in range(horizon):
        edge_used=set()
        for fi in rng.permutation(len(flows)):
            flow=flows[int(fi)]
            if flow["done"]:continue
            path=flow["path"]; links=flow["links"]
            if links and slot-min(links.values())>CUTOFF:
                for u,v in links:occupancy[u]-=1; occupancy[v]-=1
                flow["links"]={}; links=flow["links"]
            for u,v in zip(path,path[1:]):
                e=(min(u,v),max(u,v))
                if e in links or e in edge_used:continue
                if occupancy[u]>=MEMORY_PER_NODE or occupancy[v]>=MEMORY_PER_NODE:continue
                attempts+=1; edge_used.add(e)
                if rng.random()<P_LINK:
                    links[e]=slot; occupancy[u]+=1; occupancy[v]+=1
                break
            if len(links)==len(path)-1:
                internal=max(0,len(path)-2); swaps+=internal
                if rng.random()<P_SWAP**internal:
                    ages=[slot-t for t in links.values()]
                    werner=(W0**len(links))*np.exp(-sum(ages)/COHERENCE)
                    fidelity=(1+3*werner)/4
                    if fidelity>=F_MIN:
                        flow["done"]=True; flow["delivered_slot"]=slot+1; flow["fidelity"]=float(fidelity)
                for u,v in links:occupancy[u]-=1; occupancy[v]-=1
                flow["links"]={}
            max_occupancy=max(max_occupancy,max(occupancy))
    delivered=[f for f in flows if f["done"]]
    return {"delivery_fraction":len(delivered)/len(flows),
      "mean_latency_slots":float(np.mean([f["delivered_slot"] for f in delivered])) if delivered else None,
      "mean_fidelity":float(np.mean([f["fidelity"] for f in delivered])) if delivered else None,
      "max_node_memory_used":max_occupancy,"elementary_attempts":attempts,"swap_attempts":swaps,
      "mean_hops":float(np.mean([len(f["path"])-1 for f in flows]))}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--repetitions",type=int,default=10); ap.add_argument("--horizon",type=int,default=250)
    ap.add_argument("--flows",type=int,nargs="+",default=[8,16,32]); ap.add_argument("--random-graphs",type=int,default=5)
    ap.add_argument("--seed",type=int,default=20270103); ap.add_argument("--out",default="routing_policies_results.json")
    args=ap.parse_args(); graphs=make_graphs(args.seed,args.random_graphs); runs=[]
    for gi,(name,g) in enumerate(graphs.items()):
      for nf in args.flows:
       for rep in range(args.repetitions):
        traffic_rng=np.random.default_rng(args.seed+gi*100000+nf*1000+rep)
        pairs=[]
        for _ in range(nf):
            s,t=traffic_rng.choice(np.arange(N),2,replace=False); pairs.append((int(s),int(t)))
        for pi,policy in enumerate(POLICIES):
            route_rng=np.random.default_rng(args.seed+gi*300000+nf*3000+rep*10+pi)
            paths=assign_paths(g,pairs,policy,route_rng,is_q6=(name=="Q6"))
            if any(not g.has_edge(u,v) for path in paths for u,v in zip(path,path[1:])):
                raise RuntimeError(f"invalid route generated: {name} / {policy}")
            sim_rng=np.random.default_rng(args.seed+gi*400000+nf*4000+rep)
            row=simulate_paths(paths,sim_rng,args.horizon)
            row.update(topology=name,policy=policy,flows=nf,replicate=rep,edges=g.number_of_edges())
            runs.append(row)
    summary=[]
    for name,g in graphs.items():
      for nf in args.flows:
       for policy in POLICIES:
        group=[r for r in runs if r["topology"]==name and r["flows"]==nf and r["policy"]==policy]
        vals=[r["delivery_fraction"] for r in group]
        lat=[r["mean_latency_slots"] for r in group if r["mean_latency_slots"] is not None]
        fid=[r["mean_fidelity"] for r in group if r["mean_fidelity"] is not None]
        summary.append({"topology":name,"policy":policy,"flows":nf,"replicates":len(group),
          "mean_delivery_fraction":statistics.mean(vals),"sd_delivery_fraction":statistics.stdev(vals) if len(vals)>1 else 0,
          "mean_latency_slots":statistics.mean(lat) if lat else None,"mean_fidelity":statistics.mean(fid) if fid else None,
          "mean_max_node_memory_used":statistics.mean(r["max_node_memory_used"] for r in group),
          "mean_hops":statistics.mean(r["mean_hops"] for r in group),"edges":g.number_of_edges()})
    family=[]
    for nf in args.flows:
      for policy in POLICIES:
        group=[r for r in runs if r["topology"].startswith("Random_6reg_") and r["flows"]==nf and r["policy"]==policy]
        vals=[r["delivery_fraction"] for r in group]
        family.append({"topology_family":"Random_6reg","graphs":args.random_graphs,"policy":policy,"flows":nf,
          "replicates":len(group),"mean_delivery_fraction":statistics.mean(vals),
          "sd_delivery_fraction":statistics.stdev(vals) if len(vals)>1 else 0,
          "mean_latency_slots":statistics.mean([r["mean_latency_slots"] for r in group if r["mean_latency_slots"] is not None]) if any(r["mean_latency_slots"] is not None for r in group) else None,
          "mean_fidelity":statistics.mean([r["mean_fidelity"] for r in group if r["mean_fidelity"] is not None]) if any(r["mean_fidelity"] is not None for r in group) else None,
          "mean_max_node_memory_used":statistics.mean(r["max_node_memory_used"] for r in group),
          "mean_hops":statistics.mean(r["mean_hops"] for r in group)})
    out={"metadata":{"model":"slotted multi-flow finite-memory toy repeater simulation with batch route allocation",
      "nodes":N,"memory_per_node":MEMORY_PER_NODE,"p_link":P_LINK,"p_swap":P_SWAP,"initial_werner_parameter":W0,
      "coherence_slots":COHERENCE,"cutoff_slots":CUTOFF,"fidelity_threshold":F_MIN,"horizon_slots":args.horizon,
      "repetitions":args.repetitions,"flow_counts":args.flows,"random_regular_instances":args.random_graphs,"seed":args.seed,
      "policies":POLICIES,"multipath_semantics":"each demand chooses one path from up to three edge-disjoint candidates; no splitting of one end-to-end pair across paths",
      "limitations":["centralized sequential route assignment with fixed batch; no online arrivals or route changes",
      "simplified link generation, swapping, Werner fidelity and memory decay","no purification, QEC, distance-dependent channel loss, hardware calibration, control-plane cost or adversary model"]},
      "summary":summary,"random_regular_family_summary":family,"runs":runs}
    with open(args.out,"w",encoding="utf-8") as f:json.dump(out,f,indent=2)
    print(json.dumps({"metadata":out["metadata"],"summary":summary,"random_regular_family_summary":family},indent=2))
if __name__=="__main__":main()
