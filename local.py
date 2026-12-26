"""FLORN local square-class checks. Python 3.10+."""
if not __debug__:
    raise SystemExit("Run without -O.")
from itertools import product
from math import prod
from collections import Counter

def cl(t,p):
    assert t
    if not p: return int(t<0)
    v=0
    while t%p==0:
        t//=p
        v^=1
    if p==2: return v ^ {1:0,3:2,5:4,7:6}[t%8]
    return v ^ (0 if t%p in {x*x%p for x in range(1,p)} else 2)

def code(a,b,p):
    return cl(a,p)+({0:2,2:8}.get(p,4))*cl(b,p)

def span(seq):
    S={0}
    for v in seq: S|={x^v for x in S}
    return S

places=[0,2,3,5,7,19,31]
F06=[[[3],[56,17,18],[9,12],[2,8],[8,4],[3,2],[6,3]],
     [[3],[56,17,18],[9,12],[2,8],[6,8],[3,2],[14,1]]]
def images(A,B,m,verbose=False):
    a=A*6*m
    b=B*6*m
    spaces={}
    for i,p in enumerate(places):
        if p==5:
            assert (a*b*(b-a))%5!=0
            basis=[2,8]
        else:
            basis=[code(a*b,a,p),code(-a,a*(a-b),p)]
            k={0:1,2:3}.get(p,2)
            if len(span(basis))<2**k:
                for x in (3,1,*range(2,450)):
                    if cl(x*(x+a)*(x+b),p)==0 and code(x,x+a,p) not in span(basis):
                        basis.append(code(x,x+a,p))
                        if len(span(basis))==2**k:break
            assert len(span(basis))==2**k
        spaces[p]=span(basis)
        if (A,B)==(372,589):
            assert spaces[p]==span(F06[int(m==73)][i])
        if verbose: print(p or 'inf',basis,sorted(spaces[p]))
    return spaces

def old(A,B,m):
    S=images(A,B,m,True)
    H=list(product([0,1],repeat=6))
    def val(h):return prod(t**k for t,k in zip([-1,2,3,7,19,31],h))
    def char(h):return h[3]^h[5]
    F=Counter()
    solutions=[]
    for h,k in product(H,repeat=2):
        r,s=char(h),char(k)
        assert (A,B)==(372,589)
        u=val(h)*m**r
        v=val(k)*m**(r^s)
        for p in places:
            if code(u,v,p) not in S[p]:break
            F[p]+=1
        else:solutions.append(''.join(map(str,h+k)))
    print('m',m,'counts',list(F.values()))
    print('solutions',[(z[:6],z[6:]) for z in solutions])
    assert list(F.values())==[2048,256,64,64,16,4 if m==1 else 8,4 if m==1 else 8]
    gen=['001010010001','110001101100']+(['000010011100'] if m==73 else [])
    assert {int(z,2) for z in solutions}==span(int(z,2) for z in gen)

def relation2():
    S=span([56,17,18])
    n=wrong=0
    for r,s,t,b,g,rho,sigma,tau in product([0,1],repeat=8):
        u=7**r*19**s*31**t
        v=2**b*3**g*7**rho*19**sigma*31**tau
        accepted=code(u,v,2) in S
        pre=(r==t and b==rho^tau)
        assert accepted==(pre and (g^sigma)==s)
        n+=int(accepted)
        wrong+=int(accepted!=(pre and (g^sigma)==s^b))
    print('Accepted out of 256',n,'mismatches for the discarded relation',wrong)
    assert n==wrong==32
    assert code(19,42,2)==42 and 42 in S

def graphe():
    P=[73,313,1753]
    for p in P:
        assert all(p%d for d in range(2,int(p**0.5)+1))
        assert p%8==1 and [cl(t,p) for t in (3,5,7,19,31)]==[0,2,2,0,2]
    adj=[sum((cl(q,p)//2)<<j for j,q in enumerate(P) if q!=p) for p in P]
    M=[a^((1-a.bit_count()%2)<<j) for j,a in enumerate(adj)]
    assert M==[2,7,2]
    def f(x):return sum(((x&y).bit_count()%2)<<j for j,y in enumerate(M))
    assert {x for x in range(8) if not f(x)}=={0,5}
    assert {x for x in range(8) if not f(f(x))}=={0,3,5,6}
    print('P3, kernel dimensions of M and M^2',1,2)
if __name__=='__main__':
    relation2()
    for m in (1,73):old(372,589,m)
    graphe()
