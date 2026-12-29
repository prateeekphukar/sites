"""Independent bounded fictional repair record arithmetic, not actual repairs or decisions."""
from collections import Counter
from itertools import combinations

def custody(records):
    assert len(records)==3
    outstanding=[];excess=[]
    for i,r,t in records:
        assert min(i,r,t)>=0
        delta=i-r-t
        outstanding.append(max(delta,0));excess.append(max(-delta,0))
    return tuple(outstanding),tuple(excess),sum(outstanding),sum(excess)

def crosswalk(current,prior):
    assert len(current)==len(prior)==3
    assert len(set(x[0] for x in current))==len(set(x[0] for x in prior))==3
    counts=Counter()
    for alias,fingerprint in current:
        matches=[x for x in prior if x[0]==alias]
        if not matches: key='unmatched'
        elif matches[0][1]!=fingerprint:key='changed'
        elif matches[0][2]=='accepted':key='aligned'
        else:key='nonaccepted'
        counts[key]+=1
    return tuple(counts[k] for k in ('aligned','changed','unmatched','nonaccepted'))

def receipts(order,cancel,cohorts):
    assert order>=0 and cancel>=0 and len(cohorts)==2
    physical=usable=held=rejected=0
    for gross,a,h,r,release in cohorts:
        assert min(gross,a,h,r,release)>=0 and gross==a+h+r and release<=h
        physical+=gross;usable+=a+release;held+=h-release;rejected+=r
    assert physical+cancel<=order and usable+held+rejected==physical
    return order-physical-cancel,usable,held,rejected,physical

def reserves(opening,rows):
    assert len(rows)==2 and opening>=0
    assert sum(r[0] for r in rows)<=opening
    left=[];stock=opening
    for reserve,issue,release in rows:
        assert min(reserve,issue,release)>=0 and issue+release<=reserve
        stock-=issue;left.append(reserve-issue-release)
    return stock,left[0],left[1],stock-sum(left)

def lineage(items,links,terminal):
    assert len(items)==len(set(items))==3 and len(links)==2
    # Begin at the independently designated original, consume edges without reuse.
    a=items[0];seen={a};used=set()
    for _ in range(2):
        candidates=[(i,d) for i,(s,d) in enumerate(links) if s==a and i not in used]
        if len(candidates)!=1:return False
        i,d=candidates[0]
        if d in seen or d not in items:return False
        used.add(i);seen.add(d);a=d
    return a==terminal==items[-1] and seen==set(items)

def wait_minutes(h,approval,parts):
    assert h>0 and 0<=approval[0]<=approval[1]<=h and 0<=parts[0]<=parts[1]<=h
    # Use set intersection of discrete half-open minute labels, not the production formula.
    x=set(range(*approval));y=set(range(*parts))
    return len(x-y),len(y-x),len(x&y),h-len(x|y),len(x|y)

def verify():
    assert custody([(3,2,0),(1,2,0),(4,1,3)])==((1,0,0),(0,1,0),1,1)
    assert custody([(2,0,2),(0,0,0),(1,1,0)])==((0,0,0),(0,0,0),0,0)
    assert custody([(0,1,0),(1,0,0),(2,1,2)])==((0,1,0),(1,0,1),1,2)
    assert crosswalk([('A','v1'),('B','v2'),('C','v3')],[('C','v3','declined'),('A','v1','accepted'),('B','old','accepted')])==(1,1,0,1)
    assert crosswalk([('A','x'),('B','y'),('C','z')],[('D','x','accepted'),('E','y','accepted'),('F','z','accepted')])==(0,0,3,0)
    assert crosswalk([('A','x'),('B','y'),('C','z')],[('C','z','accepted'),('A','x','accepted'),('B','y','accepted')])==(3,0,0,0)
    assert receipts(12,2,[(4,2,1,1,1),(3,1,2,0,0)])==(3,4,2,1,7)
    assert receipts(10,0,[(4,0,4,0,4),(6,6,0,0,0)])==(0,10,0,0,10)
    assert receipts(0,0,[(0,0,0,0,0),(0,0,0,0,0)])==(0,0,0,0,0)
    for args in [(5,1,[(3,1,2,0,3),(0,0,0,0,0)]),(3,1,[(3,3,0,0,0),(0,0,0,0,0)]),(5,0,[(3,1,1,0,0),(1,1,0,0,0)])]:
        try:receipts(*args)
        except AssertionError:pass
        else:raise AssertionError(args)
    assert reserves(12,[(5,2,1),(4,1,0)])==(9,2,3,4)
    assert reserves(4,[(4,0,4),(0,0,0)])==(4,0,0,4)
    assert reserves(2,[(1,1,0),(1,1,0)])==(0,0,0,0)
    for args in [(3,[(2,1,0),(2,0,0)]),(4,[(1,1,1),(0,0,0)])]:
        try:reserves(*args)
        except AssertionError:pass
        else:raise AssertionError(args)
    assert lineage(['A','B','C'],[('B','C'),('A','B')],'C')
    assert not lineage(['A','B','C'],[('A','B'),('B','A')],'C')
    assert not lineage(['A','B','C'],[('A','B'),('A','C')],'C')
    assert not lineage(['A','B','C'],[('A','B'),('B','C')],'B')
    assert wait_minutes(100,(10,60),(40,80))==(30,20,20,30,70)
    assert wait_minutes(10,(1,5),(5,9))==(4,4,0,2,8)
    assert wait_minutes(10,(1,1),(0,10))==(0,10,0,0,10)
    assert wait_minutes(6,(2,5),(2,5))==(0,0,3,3,3)
    assert wait_minutes(6,(3,3),(5,5))==(0,0,0,6,0)
    print('Six independent synthetic repair record mechanisms: 26 exact cases passed')
if __name__=='__main__':verify()
