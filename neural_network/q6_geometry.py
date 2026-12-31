"""Finite Q6 geometry for the BBGN geometric-learning prototype.

Canonical bit order: (x_L, x_R, y_L, y_R, z_L, z_R).
The golden coordinates are a candidate embedding, not a canonical icosahedral
cut-and-project scheme or an acceptance-window model set.
"""
from __future__ import annotations
from dataclasses import dataclass
from itertools import combinations
from math import sqrt
from typing import Iterable
N_BITS=6; N_STATES=1<<N_BITS
AXES=("X","Y","Z"); HEMISPHERES=("L","R")
BIT_LABELS=tuple(f"{a}_{h}" for a in AXES for h in HEMISPHERES)
TAU=(1.0+sqrt(5.0))/2.0; _GOLDEN_NORM=sqrt(1.0+TAU*TAU)
@dataclass(frozen=True)
class Q6Node:
    state:int; bits:tuple[int,int,int,int,int,int]
    physical:tuple[float,float,float]; internal:tuple[float,float,float]
@dataclass(frozen=True)
class Q6Edge:
    source:int; target:int; bit_index:int; label:str; axis:str; hemisphere:str
def bits_of(state:int)->tuple[int,int,int,int,int,int]:
    if not 0<=state<N_STATES: raise ValueError(f"Q6 state must be in [0, {N_STATES-1}]")
    return tuple((state>>i)&1 for i in range(N_BITS)) # type: ignore[return-value]
def state_of(bits:Iterable[int])->int:
    v=tuple(bits)
    if len(v)!=N_BITS or any(x not in (0,1) for x in v): raise ValueError("expected exactly six binary coordinates")
    return sum(int(x)<<i for i,x in enumerate(v))
def paired_golden_projection(bits:Iterable[int])->tuple[tuple[float,float,float],tuple[float,float,float]]:
    q=tuple(bits)
    if len(q)!=N_BITS or any(v not in (0,1) for v in q): raise ValueError("expected six binary coordinates")
    p,w=[],[]
    for i in range(3):
        l,r=q[2*i],q[2*i+1]; p.append((l+TAU*r)/_GOLDEN_NORM); w.append((-TAU*l+r)/_GOLDEN_NORM)
    return tuple(p),tuple(w) # type: ignore[return-value]
def make_node(state:int)->Q6Node:
    b=bits_of(state); p,w=paired_golden_projection(b); return Q6Node(state,b,p,w)
def vertices()->tuple[Q6Node,...]: return tuple(make_node(s) for s in range(N_STATES))
def edges()->tuple[Q6Edge,...]:
    out=[]
    for s in range(N_STATES):
        for i in range(6):
            t=s^(1<<i)
            if s<t:
                a,h=divmod(i,2); out.append(Q6Edge(s,t,i,BIT_LABELS[i],AXES[a],HEMISPHERES[h]))
    return tuple(out)
def squares()->tuple[tuple[int,int,int,int],...]:
    out=[]
    for s in range(N_STATES):
        for i,j in combinations(range(6),2):
            if s&(1<<i) or s&(1<<j): continue
            out.append((s,s|(1<<i),s|(1<<i)|(1<<j),s|(1<<j)))
    return tuple(out)
def exchange_hemispheres(state:int)->int:
    b=bits_of(state); return state_of((b[1],b[0],b[3],b[2],b[5],b[4]))
def flip_channel(state:int,axis:int,hemisphere:int)->int:
    if axis not in range(3) or hemisphere not in range(2): raise ValueError("axis must be 0..2 and hemisphere 0..1")
    return state^(1<<(2*axis+hemisphere))
def antipode(state:int)->int:
    bits_of(state); return state^(N_STATES-1)
def golden_exchange_matrix()->tuple[tuple[float,float],tuple[float,float]]:
    d=1.0+TAU*TAU; return ((2.0*TAU/d,-TAU/d),(-TAU/d,-2.0*TAU/d))
def audit()->dict[str,object]:
    ns,es,fs=vertices(),edges(),squares()
    assert len(ns)==64 and len(es)==192 and len(fs)==240
    assert all(exchange_hemispheres(exchange_hemispheres(s))==s for s in range(N_STATES))
    assert all(antipode(antipode(s))==s for s in range(N_STATES))
    for b in ((0,0),(1,0),(0,1),(1,1)):
        p,w=paired_golden_projection((*b,0,0,0,0)); assert abs(p[0]**2+w[0]**2-sum(b))<1e-12
    return {"states":len(ns),"edges":len(es),"squares":len(fs),"degree":6,
      "hemisphere_exchange_involution":True,"antipode_involution":True,
      "golden_transform_orthogonal_numeric":True,"acceptance_window":"NOT_DEFINED",
      "sixty_state_reduction":"OPEN_NOT_APPLIED"}
def antipodal_orbit_split(seed:int=17)->dict[str,tuple[int,...]]:
    """Deterministic 40/12/12 state split, keeping antipodes together."""
    import random
    groups=sorted({min(s,antipode(s)) for s in range(N_STATES)})
    random.Random(seed).shuffle(groups)
    chunks={"train":groups[:20],"validation":groups[20:26],"test":groups[26:]}
    return {name:tuple(s for s in range(N_STATES) if min(s,antipode(s)) in set(keys))
            for name,keys in chunks.items()}
def induced_edges(states:Iterable[int])->tuple[Q6Edge,...]:
    """Return only edges with both endpoints in the supplied state set."""
    selected=set(states)
    if any(not 0<=s<N_STATES for s in selected): raise ValueError("state outside Q6")
    return tuple(e for e in edges() if e.source in selected and e.target in selected)
if __name__=="__main__": print(audit())
