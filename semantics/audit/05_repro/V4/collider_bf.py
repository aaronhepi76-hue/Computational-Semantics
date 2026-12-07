# Brute-force CFS Part II prose reading of IsDownstream on the collider trap (independent of harness code)
import itertools
ports=["u","v","up","w"]
def sol(edit):
    out=[]
    for u,v,up,w in itertools.product((0,1),repeat=4):
        z=dict(u=u,v=v,up=up,w=w)
        ok=True
        # components: cu full, cv full, cup: up=u^v, cw: w=v ; edits replace
        if edit in("set_u_1","set_u1_up0"): ok&= u==1
        if edit in("set_up_0","set_u1_up0"): ok&= up==0
        else: ok&= up==(u^v)
        if edit=="set_w_0": ok&= w==0
        else: ok&= w==v
        if ok: out.append(z)
    return out
sets={"1":set(),"set_u_1":{"u"},"set_up_0":{"up"},"set_w_0":{"w"},"set_u1_up0":{"u","up"}}
C=list(sets)
proj=lambda S,p:{z[p] for z in S}
def downstream(w,u):
    # clause 2
    setters_w=[a for a in C if w in sets[a] and u not in sets[a]]
    if not setters_w: return False
    if any(proj(sol(a),u)!=proj(sol("1"),u) for a in setters_w): return False
    # clause 1 unmasked
    for a in C:
        if sets[a]=={u}:
            if proj(sol(a),w)!=proj(sol("1"),w): return True
            # masked: hold m at a value, provided edits leave m's values unchanged
            for m in ports:
                if m in (u,w): continue
                if proj(sol(a),m)!=proj(sol("1"),m): continue
                for c in (0,1):
                    s1=[z for z in sol(a) if z[m]==c]; s0=[z for z in sol("1") if z[m]==c]
                    if proj(s1,w)!=proj(s0,w): return True, m, c
    return False
for w in ports:
    for u in ports:
        if w!=u:
            r=downstream(w,u)
            if r: print(w,"<-",u,r)
