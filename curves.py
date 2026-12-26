"""Regenerate curves.csv in the current directory. PARI/GP 2.15.4, Python 3.10+.
Supply an optional GP executable as the first argument. Only constants and
generated positive integers are sent to the local arithmetic system.
"""
from functools import lru_cache
from math import isqrt, comb, prod
import sys, subprocess, csv
if not __debug__:
    raise SystemExit("Run without -O.")

@lru_cache(None)
def extend(ps, row):
    p = ps[-1]+8 if ps else 17
    while True:
        if all(p % t for t in range(2, isqrt(p)+1)):
            def symbol(t):
                return pow(t,(p-1)//2,p)
            if ([symbol(t) for t in (3,5,7,19,31)] == [1,p-1,p-1,1,p-1]
                and all(symbol(q)==(p-1 if row>>i&1 else 1) for i,q in enumerate(ps))):
                return ps+(p,)
        p+=8

def cases():
    for n in range(6):
        for mask in range(1<<comb(n,2)):
            ps=()
            M=[1<<i for i in range(n)]
            for j in range(n):
                bits=mask>>comb(j,2) & ((1<<j)-1)
                ps=extend(ps,bits)
                for i in range(j):
                    if bits>>i&1:
                        e=(1<<i)|(1<<j)
                        M[i]^=e
                        M[j]^=e
            # Exhaust the small space instead of row reducing it.
            def mul(x):
                return sum(((r&x).bit_count()%2)<<j for j,r in enumerate(M))
            k,h=[sum(f(x)==0 for x in range(1<<n)).bit_length()-1
                 for f in (mul,lambda x:mul(mul(x)))]
            yield [n,mask," ".join(map(str,ps)),6*prod(ps),k,h,2+n%2+h]

def main(gp):
    rows=list(cases())
    assert len(set(r[3] for r in rows))==len(rows)==1100
    program='setrand(271)\nrun(d)=print(d,",",#ell2cover(ellinit([0,961*d,0,372*589*d^2,0])));\n'
    program+=''.join('run(%d)\n'%r[3] for r in rows)
    out=subprocess.run([gp,'-q','-f','-s','256M'],input=program,text=True,
                       capture_output=True,check=True)
    if out.stderr.strip():
        raise RuntimeError(out.stderr[:400])
    for row,line in zip(rows,out.stdout.splitlines(),strict=True):
        d,got=map(int,line.split(','))
        if (d,got)!=(row[3],row[-1]):
            raise ValueError((row,d,got))
        row.append(got)
    with open('curves.csv','w',encoding='utf-8',newline='') as h:
        writer=csv.writer(h,lineterminator='\n')
        writer.writerow(['n','edge_mask','primes','d','null_M','null_M2','predicted','pari_ell2cover'])
        writer.writerows(rows)
    print(len(rows),'distinct twists matched. Strict kernel growth in',sum(r[4]<r[5] for r in rows))
    print('Example',next(r for r in rows if r[3]==240325782))
if __name__=='__main__':
    main(sys.argv[1] if len(sys.argv)>1 else 'gp')
