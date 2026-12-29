"""Independent tiny fictional recreation record examples; not official ranking or wagering."""
from collections import Counter
from itertools import combinations,product
def aggregate(games):
    scores=Counter()
    for home,away,h,a in games:scores[home]+=h;scores[away]+=a
    return dict(scores)
def mini(teams,games):
    # Accumulate points and goals directly by identity on supplied complete results.
    f=Counter();a=Counter();p=Counter()
    for u,v,x,y in games:
        f[u]+=x;a[u]+=y;f[v]+=y;a[v]+=x
        p[u]+=3 if x>y else 1 if x==y else 0
        p[v]+=3 if y>x else 1 if x==y else 0
    return {t:(p[t],f[t],a[t],f[t]-a[t]) for t in teams}
def ranks(records):
    tuples={r[0]:(r[1],r[2]-r[3],r[2]) for r in records}
    distinct=sorted(tuples.values(),reverse=True)
    return {k:distinct.index(v)+1 for k,v in tuples.items()}
def winner(a,b,x,y):
    return a if x>y else b if y>x else None
def bye_check(teams,rounds):
    roster=set(teams);pairs=Counter();byes=Counter();partitions=0
    for a,b,c in rounds:
        partitions+=set((a,b,c))==roster
        pairs[tuple(sorted((a,b)))]+=1;byes[c]+=1
    p={tuple(sorted(z)) for z in combinations(teams,2)}
    return partitions,pairs,byes,set(pairs)==p and all(v==1 for v in pairs.values()),all(byes[t]==1 for t in teams)
def mixer(teams,rounds):
    roster=set(teams);p=Counter();o=Counter();partitions=0
    for left,right in rounds:
        partitions+=set(left+right)==roster
        for pair in (left,right):p[tuple(sorted(pair))]+=1
        for a,b in product(left,right):o[tuple(sorted((a,b)))]+=1
    exp=[tuple(sorted(z)) for z in combinations(teams,2)]
    return partitions,p,o, sum(p[z]==1 for z in exp),sum(o[z]==2 for z in exp)
def verify():
    assert aggregate([('A','B',1,2),('B','A',0,3)])=={'A':4,'B':2}
    assert aggregate([('A','B',1,0),('B','A',1,0)])=={'A':1,'B':1}
    assert mini('ABC',[('A','B',3,0),('B','C',2,0),('C','A',1,0)])=={'A':(3,3,1,2),'B':(3,2,3,-1),'C':(3,1,2,-1)}
    assert ranks([('A',8,10,5),('B',8,10,5),('C',8,9,4),('D',7,15,1)])=={'A':1,'B':1,'C':3,'D':4}
    assert (winner('A','B',2,1),winner('C','D',0,3))==('A','D') and winner('A','B',1,1) is None
    a=bye_check('ABC',[('A','B','C'),('A','C','B'),('B','C','A')]);b=bye_check('ABC',[('A','B','B'),('A','C','B'),('B','C','A')])
    assert a[0]==3 and a[-2:]==(True,True) and b[0]==2 and b[-2:]==(True,False)
    m=mixer('ABCD',[('AB','CD'),('AC','BD'),('AD','BC')]);n=mixer('ABCD',[('AB','CD'),('AC','BD'),('AB','CD')])
    assert m[0]==3 and m[-2:]==(6,6) and n[0]==3 and n[-2:]==(2,2)
    print('six independent fictional tournament calculation distinctions')
if __name__=='__main__':verify()
