"""Independent number-only booklet arithmetic. No actual document or printing operations."""
from itertools import accumulate
from collections import Counter
def pad(P,S):
    assert P>0 and 4<=S<=64 and S%4==0
    # Model the allocated logical slots as physical abstract 4-slot leaf groups.
    sections=[list(range(i,min(P,i+S))) for i in range(0,P,S)]
    q,r=divmod(P,S)
    minimal=sum(len(x)+(-len(x)%4) for x in sections)
    fixed=len(sections)*S
    return q,r,len(sections),minimal,minimal-P,minimal//4,fixed,fixed-P,fixed//4

def saddle(L,N,k,side,observed):
    assert L>=1 and 4<=N<=64 and N%4==0 and 1<=k<=N//4 and side in ('LTR','RTL') and len(observed)==4 and len(set(observed))==4
    p=list(range(L,L+N));maps=[]
    while p:
        fl=p.pop();fr=p.pop(0);bl=p.pop(0);br=p.pop()
        maps.append((fl,fr,bl,br) if side=='LTR' else (fr,fl,br,bl))
    expected=maps[k-1]
    return expected,sum(a!=b for a,b in zip(expected,observed))

def parity(p,lengths,targets):
    assert p>=1 and len(lengths)==len(targets)==3 and all(l>0 for l in lengths) and all(t in ('odd','even') for t in targets)
    starts=[];ends=[];pads=[]
    for size,want in zip(lengths,targets):
        pad=0
        while ('odd' if p%2 else 'even')!=want:
            p+=1;pad+=1
        starts.append(p);pages=list(range(p,p+size));ends.append(pages[-1]);pads.append(pad);p=pages[-1]+1
    return tuple(starts),tuple(ends),tuple(pads),sum(pads),p

def pass_order(first,mode,second):
    assert len(first)==len(second)==3 and len(set(first))==len(set(second))==3 and set(first)==set(second) and mode in ('same','reverse')
    expect=tuple(reversed(first)) if mode=='reverse' else tuple(first)
    matches=sum(x==y for x,y in zip(expect,second))
    return expect,matches,3-matches

def complete(T,totals,held):
    assert T>=0 and len(totals)==len(held)==3 and all(0<=h<=t for t,h in zip(totals,held))
    usable=[t-h for t,h in zip(totals,held)]
    # Independent proof: construct and count abstract complete sets by index.
    sets=len(list(zip(*(range(n) for n in usable))))
    return tuple(usable),sets,max(0,T-sets),tuple(n-sets for n in usable),tuple(max(0,T-n) for n in usable)

def folio(start,flags,observed):
    assert start>=1 and len(flags)==len(observed)==6 and all(type(f)==int and f in (0,1) for f in flags)
    labels=[];p=start
    for f in flags:
        if f:labels.append(p);p+=1
        else:labels.append('BLANK')
    assert all(type(v)==int and v>=1 or v=='BLANK' for v in observed)
    return tuple(labels),sum(flags),p,sum(x!=y for x,y in zip(labels,observed))

def verify():
    assert pad(37,16)==(2,5,3,40,3,10,48,11,12)
    assert pad(32,16)==(2,0,2,32,0,8,32,0,8)
    assert pad(1,64)==(0,1,1,4,3,1,64,63,16)
    assert saddle(17,12,2,'LTR',[26,19,20,25])==((26,19,20,25),0)
    assert saddle(17,12,2,'LTR',[19,26,20,25])==((26,19,20,25),2)
    assert saddle(1,4,1,'RTL',[1,4,3,2])==((1,4,3,2),0)
    assert parity(2,[3,2,4],['odd','even','odd'])==((3,6,9),(5,7,12),(1,0,1),2,13)
    assert parity(1,[2,2,1],['odd','odd','odd'])==((1,3,5),(2,4,5),(0,0,0),0,6)
    assert parity(1,[1,1,1],['even','even','even'])==((2,4,6),(2,4,6),(1,1,1),3,7)
    assert pass_order(['A','B','C'],'reverse',['C','B','A'])==(('C','B','A'),3,0)
    assert pass_order(['A','B','C'],'reverse',['C','A','B'])==(('C','B','A'),1,2)
    assert pass_order(['A','B','C'],'same',['B','C','A'])==(('A','B','C'),0,3)
    assert complete(5,[7,5,5],[1,1,0])==((6,4,5),4,1,(2,0,1),(0,1,0))
    assert complete(0,[0,0,0],[0,0,0])==((0,0,0),0,0,(0,0,0),(0,0,0))
    assert complete(2,[7,10,3],[0,1,0])==((7,9,3),3,0,(4,6,0),(0,0,0))
    assert folio(7,[1,0,1,1,0,1],[7,'BLANK',8,9,'BLANK',10])==((7,'BLANK',8,9,'BLANK',10),4,11,0)
    assert folio(7,[1,0,1,1,0,1],[7,'BLANK',8,8,'BLANK',10])==((7,'BLANK',8,9,'BLANK',10),4,11,1)
    assert folio(2,[0]*6,['BLANK']*6)==(('BLANK',)*6,0,2,0)
    rejected=[(pad,(37,10)),(saddle,(1,12,4,'LTR',[1,2,3,4])),(parity,(2,[3,0,4],['odd','even','odd'])),(pass_order,(['A','B','C'],'reverse',['C','C','A'])),(complete,(5,[7,5,5],[8,1,0])),(folio,(7,[1,0,2,1,0,1],[7,'BLANK',8,9,'BLANK',10]))]
    for fn,args in rejected:
        try:fn(*args)
        except AssertionError:pass
        else:raise AssertionError((fn,args))
    print('Six independent booklet mechanisms, 18 exact examples + 6 invalid gates passed')
if __name__=='__main__':verify()
