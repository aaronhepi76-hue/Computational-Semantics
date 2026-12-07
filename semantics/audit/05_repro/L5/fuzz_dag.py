import random
from pydantic import ValidationError
from fable_harness.ir import ExprDAG
random.seed(7)
def rnode(n):
    k = random.choice(["var","const","unop","binop","ite","tuple_proj","forall"])
    r = lambda: random.randint(0, n+1)
    if k=="var": return {"kind":"var","port_id":"p"}, []
    if k=="const": return {"kind":"const","val":{"kind":"bool","value":True}}, []
    if k=="unop": a=r(); return {"kind":"unop","op":"not","arg":a}, [a]
    if k=="binop": a,b=r(),r(); return {"kind":"binop","op":"and","left":a,"right":b}, [a,b]
    if k=="ite": a,b,c=r(),r(),r(); return {"kind":"ite","cond":a,"then_idx":b,"else_idx":c}, [a,b,c]
    if k=="tuple_proj": a=r(); return {"kind":"tuple_proj","tuple_idx":a,"field_index":0}, [a]
    m = random.randint(0,4); body=[]; ok=True
    for bi in range(m):
        bn, ch = rnode(m)
        if bn["kind"]=="finite_forall": bn, ch = {"kind":"var","port_id":"q"}, []
        ok &= all(c < bi for c in ch); body.append(bn)
    br = random.randint(0, m+1); lo=random.randint(-3,3); hi=lo+random.randint(-2,70)
    ok &= (br < m) and (lo <= hi) and (hi-lo+1 <= 64)
    return {"kind":"finite_forall","bound_var":"k","lo":lo,"hi":hi,"body_nodes":body,"body_root":br}, ([] if ok else [10**9])
mism=0; acc=0; N=20000
for t in range(N):
    n=random.randint(1,6); nodes=[]; expect=True
    for i in range(n):
        nd, ch = rnode(n); nodes.append(nd); expect &= all(c < i for c in ch)
    root=random.randint(0,n); expect &= root < n
    try: ExprDAG.model_validate({"nodes":nodes,"root_idx":root}); got=True
    except ValidationError: got=False
    acc+=got
    if got!=expect:
        mism+=1
        if mism<3: print("MISMATCH", expect, got, nodes, root)
print(f"{N} random DAGs, accepted={acc}, validator/oracle mismatches={mism}")
