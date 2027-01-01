#!/usr/bin/env python3
"""Exploratory slotted multi-flow entanglement simulator for 64-node topologies.

Model: one request per source-destination pair; fixed shortest paths; one elementary
link attempt per edge per slot; finite per-node memory; heralded link generation;
cutoff/decoherence; probabilistic end-to-end swapping. This is not hardware-calibrated.
"""
import argparse, json, statistics
import networkx as nx
import numpy as np

N=64
P_LINK=0.35
P_SWAP=0.90
W0=0.90
COHERENCE=40.0
CUTOFF=20
F_MIN=0.80
MEMORY_PER_NODE=6

def q6_graph():
    g=nx.Graph()
    g.add_nodes_from(range(N))
    for x in range(N):
        for bit in range(6):
            y=x^(1<<bit)
            if x<y:
                g.add_edge(x,y)
    return g

def make_graphs(seed, random_graphs):
    graphs={
        "Q6":q6_graph(),
        "Ring_C64":nx.cycle_graph(N),
        "Grid_8x8":nx.convert_node_labels_to_integers(nx.grid_2d_graph(8,8))
    }
    for k in range(random_graphs):
        graphs[f"Random_6reg_{k:02d}"]=nx.random_regular_graph(6,N,seed=seed+k)
    return graphs

def one_run(graph, flow_count, rng, horizon):
    nodes=list(graph.nodes())
    flows=[]
    for _ in range(flow_count):
        source,target=rng.choice(nodes,2,replace=False)
        path=nx.shortest_path(graph,int(source),int(target))
        flows.append({"path":path,"links":{},"done":False})
    occupancy=[0]*N
    max_occupancy=0
    elementary_attempts=0
    swap_attempts=0
    for slot in range(horizon):
        order=rng.permutation(flow_count)
        edge_used=set()
        for flow_index in order:
            flow=flows[int(flow_index)]
            if flow["done"]:
                continue
            path=flow["path"]
            links=flow["links"]
            if links and slot-min(links.values())>CUTOFF:
                for u,v in links:
                    occupancy[u]-=1
                    occupancy[v]-=1
                flow["links"]={}
                links=flow["links"]
            # Each request initiates at most one missing elementary link per slot.
            for i in range(len(path)-1):
                u,v=path[i],path[i+1]
                edge=(min(u,v),max(u,v))
                if edge in links or edge in edge_used:
                    continue
                if occupancy[u]>=MEMORY_PER_NODE or occupancy[v]>=MEMORY_PER_NODE:
                    continue
                elementary_attempts+=1
                edge_used.add(edge)
                if rng.random()<P_LINK:
                    links[edge]=slot
                    occupancy[u]+=1
                    occupancy[v]+=1
                break
            if len(links)==len(path)-1:
                internal=max(0,len(path)-2)
                swap_attempts+=internal
                if rng.random() < P_SWAP**internal:
                    ages=[slot-created for created in links.values()]
                    werner=(W0**len(links))*np.exp(-sum(ages)/COHERENCE)
                    fidelity=(1+3*werner)/4
                    if fidelity>=F_MIN:
                        flow["done"]=True
                        flow["delivered_slot"]=slot+1
                        flow["fidelity"]=float(fidelity)
                # Swapping consumes all elementary pairs, including on failure.
                for u,v in links:
                    occupancy[u]-=1
                    occupancy[v]-=1
                flow["links"]={}
            max_occupancy=max(max_occupancy,max(occupancy))
    delivered=[flow for flow in flows if flow["done"]]
    return {
        "delivered":len(delivered),
        "delivery_fraction":len(delivered)/flow_count,
        "mean_latency_slots":float(np.mean([f["delivered_slot"] for f in delivered])) if delivered else None,
        "mean_fidelity":float(np.mean([f["fidelity"] for f in delivered])) if delivered else None,
        "max_node_memory_used":max_occupancy,
        "elementary_attempts":elementary_attempts,
        "swap_attempts":swap_attempts,
        "mean_hops":float(np.mean([len(f["path"])-1 for f in flows]))
    }

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repetitions",type=int,default=10)
    parser.add_argument("--horizon",type=int,default=250)
    parser.add_argument("--flows",type=int,nargs="+",default=[8,16,32])
    parser.add_argument("--random-graphs",type=int,default=5)
    parser.add_argument("--seed",type=int,default=20270102)
    parser.add_argument("--out",default="multiflow_results.json")
    args=parser.parse_args()
    graphs=make_graphs(args.seed,args.random_graphs)
    runs=[]
    for graph_index,(name,graph) in enumerate(graphs.items()):
        for flow_count in args.flows:
            for replicate in range(args.repetitions):
                rng=np.random.default_rng(args.seed+graph_index*100000+flow_count*1000+replicate)
                row=one_run(graph,flow_count,rng,args.horizon)
                row.update(topology=name,flows=flow_count,replicate=replicate,
                           edges=graph.number_of_edges())
                runs.append(row)
    summary=[]
    for name in graphs:
        for flow_count in args.flows:
            group=[r for r in runs if r["topology"]==name and r["flows"]==flow_count]
            delivered=[r["delivery_fraction"] for r in group]
            latencies=[r["mean_latency_slots"] for r in group if r["mean_latency_slots"] is not None]
            fidelities=[r["mean_fidelity"] for r in group if r["mean_fidelity"] is not None]
            summary.append({
                "topology":name,"flows":flow_count,"replicates":len(group),
                "mean_delivery_fraction":statistics.mean(delivered),
                "sd_delivery_fraction":statistics.stdev(delivered) if len(delivered)>1 else 0,
                "mean_latency_slots":statistics.mean(latencies) if latencies else None,
                "mean_fidelity":statistics.mean(fidelities) if fidelities else None,
                "mean_max_node_memory_used":statistics.mean(r["max_node_memory_used"] for r in group),
                "edges":group[0]["edges"]
            })
    result={
        "metadata":{
            "model":"slotted concurrent multi-flow, fixed shortest-path requests",
            "nodes":N,"memory_per_node":MEMORY_PER_NODE,"p_link":P_LINK,
            "p_swap":P_SWAP,"initial_werner_parameter":W0,"coherence_slots":COHERENCE,
            "cutoff_slots":CUTOFF,"fidelity_threshold":F_MIN,
            "horizon_slots":args.horizon,"repetitions":args.repetitions,
            "flow_counts":args.flows,"random_regular_instances":args.random_graphs,
            "seed":args.seed,
            "limitations":[
                "fixed shortest paths only; no coordinate or multipath policy comparison",
                "one elementary link generation attempt per request per slot",
                "one request per source-destination pair; no arrivals or queues",
                "simplified Werner-parameter decoherence and swapping",
                "no purification, QEC, physical distances, detector model, control-plane latency, or calibration",
                "no adversary or QKD security model"
            ]
        },
        "summary":summary,
        "runs":runs
    }
    with open(args.out,"w",encoding="utf-8") as handle:
        json.dump(result,handle,indent=2)
    print(json.dumps({"metadata":result["metadata"],"summary":summary},indent=2))

if __name__=="__main__":
    main()
