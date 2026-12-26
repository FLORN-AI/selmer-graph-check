"""Cross-check Theorem 2.9 of Pan and Tian after specialization.
https://arxiv.org/pdf/2503.21462#page=14
Python 3.10+, standard library. Rows are integers with one bit per column.
For enumeration each graph is an abstract pattern, not a prime tuple.
"""
if not __debug__:
    raise SystemExit("Run without -O.")
from itertools import combinations
from math import prod
from collections import Counter

def rank(rows):
    pivots={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k not in pivots:
                pivots[k]=x
                break
            x^=pivots[k]
    return len(pivots)

def bit(x):
    return x.bit_count()&1

def A2(A):
    # Input symmetric.
    return [sum(bit(u&v)<<j for j,v in enumerate(A)) for u in A]

def local(a,p):
    assert a
    if not p:return int(a<0)
    v=0
    while a%p==0:v^=1;a//=p
    if p==2:return v^(a%8-1)
    return v+2*int(pow(a,(p-1)//2,p)==p-1)

def old(n,ps):
    # 73 models each factor at fixed places in the abstract graph check only.
    D=6*prod(ps)
    a=372*D
    b=589*D
    H=[-1,2,3,7,19,31]
    units=ps+H
    assert len(units)==n+6
    rows=[]
    for p in (0,2,3,7,19,31):
        k={0:1,2:3}.get(p,2)
        def pair(u,v):return local(u,p)+(local(v,p)<<k)
        basis=[pair(a*b,a), pair(-a,a*(a-b))]
        if p==2 or (p==7 and n%2):
            x=3 if p==2 else (prod(ps)*pow(73,-1,7))%7
            assert local(x*(x+a)*(x+b),p)==0
            basis.append(pair(x,x+a))
        assert rank(basis)==k
        # Columns x, y, h1, h2.
        u=[pair(t,1) for t in units]
        v=[pair(1,t) for t in units]
        columns=u[:n]+v[:n]+u[n:]+v[n:]
        for z in range(1,1<<(2*k)):
            if all(not bit(z&g) for g in basis):
                row=sum(bit(z&t)<<i for i,t in enumerate(columns))
                if row:rows.append(row)
    return list(set(rows))

def leg(t,p):
    assert t%p
    return int(pow(t,(p-1)//2,p)==p-1)

def PT(n,ps):
    # Z_Sigma and the four D matrices in Theorem 2.9.
    e,f,q=-372,-589,6
    B=old(n,ps)
    for i,p in enumerate(ps):
        h=sum(leg(t,p)<<k for k,t in enumerate([-1,2,3,7,19,31]))
        a,b,c,d=[leg(t,p) for t in (e*q,e*f,e*(e-f),-e*q)]
        assert (a,b,c,d)==(1,0,1,1)
        B.append((a<<i)^(b<<(n+i))^(h<<(2*n)))
        B.append((c<<i)^(d<<(n+i))^(h<<(2*n+6)))
    return B

def compare(n,L,B):
    # Add L to both diagonal blocks.
    R=B.copy()
    for i,row in enumerate(L):
        R[-2*n+2*i]^=row
        R[-2*n+2*i+1]^=row<<n
    dim=2*n+12-rank(R)
    M=[a^(1<<i) for i,a in enumerate(L)]
    predicted=2+n%2+n-rank(A2(M))
    assert dim==predicted,(n,L,dim,predicted)
    return dim

def test(n):
    edges=list(combinations(range(n),2))
    base=PT(n,[73]*n)
    stats=Counter()
    for mask in range(1<<len(edges)):
        L=[0]*n
        for k,(i,j) in enumerate(edges):
            if (mask>>k)&1:
                b=(1<<i)|(1<<j)
                L[i]^=b
                L[j]^=b
        stats[compare(n,L,base)]+=1
    print(n,'vertices',sum(stats.values()),'graphs, dimensions and counts',dict(sorted(stats.items())))
    return sum(stats.values())

def example(ps):
    n=len(ps)
    assert len(set(ps))==n
    L=[0]*n
    for p in ps:
        assert all(p%d for d in range(2,int(p**0.5)+1))
        assert p%8==1 and [leg(t,p) for t in (3,5,7,19,31)]==[0,1,1,0,1]
    for i,j in combinations(range(n),2):
        if leg(ps[i],ps[j]):
            b=(1<<i)|(1<<j)
            L[i]^=b
            L[j]^=b
    print(ps,'character of 5',[1-2*leg(5,p) for p in ps], 'dimension',compare(n,L,PT(n,ps)))

if __name__=='__main__':
    total=sum(test(n) for n in range(7))
    print('Total',total)
    assert total==33868
    for v in ([],[73],[73,313],[73,313,1753],[73,313,1753,3673]):
        example(v)
