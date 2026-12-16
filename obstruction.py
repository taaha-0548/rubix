"""Diagnostic for the 81,648 obstruction (free-orientation model).

Samples Hamiltonian cycles of H\\G/Rot (H = <U R' D D>) from Posa rotations with
seeds 1-3 and tabulates each lift h = g^k * r (g = U R' D D, r a rotation).
Observed: r is a function of k mod 15, and r = identity only for k in {0, 15, 30},
so the lift never generates H. A cycle of length 81,648 would need a lift generating H.

Run: python3 obstruction.py > results/obstruction_table.txt
"""
import sys, math, collections, os, numpy as np, time

import cube2free as cf, freesearch as fs
from search import hamiltonian_path, rotate_until
SP="results"
t0=time.time()
mpt,mtt=cf.right_tables(cf.move_elements()); rot,rg=cf.rotations(); rpt,rtt=cf.right_tables(rot+rg)
g=cf.word_value(cf.parse("U R' D D")); gcp=np.array(g[0],dtype=np.int8); gco=np.array(g[1],dtype=np.int8)
if False:
    label=np.load(SP+"/label.npy"); reps=np.load(SP+"/reps.npy")
else:
    label,reps,_,_=fs.label_double_cosets(gcp,gco,rpt,rtt,np.array([24,25,26]),cf.PERMS,cf.TWISTS,cf.N)
    pass
adj=fs.quotient_adj(label,reps,mpt,mtt); B=int(label[0])
target=(adj==B).any(axis=1); target[B]=False
gk=[cf.IDENTITY]
for _ in range(44): gk.append(cf.mul(gk[-1],g))
rotidx={r:i for i,r in enumerate(rot)}
def decomp(h):
    e=cf.decode(int(h))
    for k in range(45):
        r=cf.mul(cf.inv(gk[k]),e)
        if r in rotidx: return k, rotidx[r]
joint=collections.Counter()
for seed in (1,2,3):
    path,pos,plen,_,_=hamiltonian_path(adj,B,seed,50_000_000)
    for tries in range(100):
        rotate_until(path,pos,adj,target,seed*1000+tries,50_000_000)
        word,h=fs.lift(np.append(path,B).astype(np.int32),label,mpt,mtt)
        joint[decomp(h)]+=1
        rotate_until(path,pos,adj,np.zeros(len(reps),dtype=np.bool_),seed*999+tries,1+tries%5)
print("distinct (k, rot) pairs:", len(joint))
for (k,r),c in sorted(joint.items()): print(f"k={k:2d} rot={r:2d} order(rot)={cf.order_of(rot[r])} count={c}")
print(f"{time.time()-t0:.0f}s")
