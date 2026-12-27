# Own check for #1181 bands 42-43 (written from the definition, plain Python).
# 1) Band endpoints: ceil(e^k) with 80-digit Decimal exp, compared with the table.
# 2) q(n,k) for each maximiser: least prime p not dividing any of n+1..n+k (residue test, no product).
# 3) The full logs: every entry's q recomputed the same way; per-q counts; max and argmax.
import sys
from decimal import Decimal, getcontext
getcontext().prec=80
P=[p for p in range(2,3000) if all(p%d for d in range(2,int(p**.5)+1))]
def q(n,k):
    for p in P:
        if all((n+j)%p for j in range(1,k+1)): return p
def ce(k):
    x=Decimal(k).exp(); i=int(x); return i if x==i else i+1
bad=0
R=sys.argv[1]
for l in open(R+'/table_k42_43.txt'):
    f=list(map(int,l.split())); k,L,U,mq,c=f[:5]; ns=f[5:]
    okb = L==ce(k) and U==ce(k+1)-1
    qs=[q(n,k) for n in ns]
    ok= okb and all(x==mq for x in qs)
    bad+=not ok
    print('table k=%d endpoints %s, maximisers q=%s %s'%(k,'ok' if okb else 'BAD',qs,'OK' if ok else 'MISMATCH'))
for k in (42,43):
    from collections import Counter
    cnt=Counter(); n_max=[];best=0;entries=0;wrong=0
    L=ce(k);U=ce(k+1)-1
    for l in open(R+'/logs/all_n_q_at_least_5k_k%d.txt'%k):
        t=l.split()
        if not t or not t[0].isdigit(): continue
        n=int(t[0]); entries+=1
        qq=q(n,k)
        if len(t)>1 and t[1].isdigit() and int(t[1])!=qq: wrong+=1
        if not (L<=n<=U) or qq<5*k: wrong+=1
        cnt[qq]+=1
        if qq>best: best=qq;n_max=[n]
        elif qq==best: n_max.append(n)
    bad+=wrong
    print('log k=%d: %d entries, wrong %d, max q %d at %s, top counts %s'%(k,entries,wrong,best,n_max,sorted(cnt.items(),reverse=True)[:4]))
print('problems',bad)
