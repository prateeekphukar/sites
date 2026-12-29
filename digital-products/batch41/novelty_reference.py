"""Independent review record arithmetic; no actual schedule or learning advice."""
from itertools import combinations, groupby
from collections import deque
def drift(D0,i1,i2,C):
    assert C>=D0
    first=D0+i1; fixed=first+i2
    shift=C-first
    return first,fixed,fixed+shift,shift

def backward(E,S,b,g1,g2):
    anchor=E-(b+g2+g1)
    late=anchor+g1
    last=late+g2
    slack=anchor-S
    return anchor,late,last,slack,slack>=0

def mask(minutes,priorities,cap):
    choices=[]
    for count in range(4):
        for subset in combinations(range(3),count):
            t=sum(minutes[i] for i in subset)
            if t<=cap:
                p=sum(priorities[i] for i in subset)
                mask=sum(2**i for i in subset)
                choices.append((-p,-count,t,mask))
    p,c,t,m=min(choices)
    return m,-p,-c,t

def fifo(B,A1,A2,C1,C2):
    queue=deque([(0,B)])
    def consume(cap):
        while queue and cap>0:
            idx,n=queue.popleft()
            serviced=min(n,cap);cap-=serviced
            if n>serviced:queue.appendleft((idx,n-serviced))
        return cap
    queue.append((1,A1));unused1=consume(C1);end1=sum(n for _,n in queue)
    queue.append((2,A2));unused2=consume(C2);end2=sum(n for _,n in queue)
    rem=dict(queue)
    return rem.get(0,0),rem.get(1,0),rem.get(2,0),end1,end2,unused1,unused2

def week(D,flags,K):
    m=sum(flags);assert m>0
    time=D;count=0
    while count<K:
        time+=1
        count+=flags[time%7]
    q,r=divmod(K-1,m)
    return m,q,r+1,time-D,time

def sequence(roles,bound):
    assert len(roles)==6 and all(x in ('A','B') for x in roles)
    runs=[len(tuple(xs)) for _,xs in groupby(roles)]
    maximum=max(runs)
    return roles.count('A'),roles.count('B'),len(runs)-1,maximum,maximum<=bound

def verify():
    assert drift(10,3,7,15)==(13,20,22,2)
    assert drift(10,3,7,12)==(13,20,19,-1)
    assert drift(0,1,1,0)==(1,2,1,-1)
    assert backward(40,26,2,7,3)==(28,35,38,2,True)
    assert backward(40,29,2,7,3)==(28,35,38,-1,False)
    assert backward(0,0,2,7,3)==(-12,-5,-2,-12,False)
    assert backward(20,8,2,7,3)==(8,15,18,0,True)
    assert mask([20,15,10],[8,6,6],25)==(6,12,2,25)
    assert mask([5,5,5],[1,1,1],5)==(1,1,1,5)
    assert mask([5,4,3],[0,0,0],9)==(6,0,2,7)
    assert mask([1,1,1],[1,1,1],0)==(0,0,0,0)
    assert fifo(6,5,4,8,5)==(0,0,2,3,2,0,0)
    assert fifo(1,1,6,5,2)==(0,0,4,0,4,3,0)
    assert fifo(5,4,3,2,1)==(2,4,3,7,9,0,0)
    assert fifo(0,0,0,5,10)==(0,0,0,0,0,5,10)
    assert week(4,[1,1,1,1,1,0,0],3)==(5,0,3,5,9)
    assert week(0,[1,0,0,0,0,0,0],1)==(1,0,1,7,7)
    assert week(4,[1,1,1,1,1,0,0],6)==(5,1,1,10,14)
    assert week(99999,[1,1,1,1,1,1,1],1000)==(7,142,6,1000,100999)
    assert sequence(list('AABABB'),2)==(3,3,3,2,True)
    assert sequence(list('AABABB'),1)==(3,3,3,2,False)
    assert sequence(list('AAAAAA'),6)==(6,0,0,6,True)
    assert sequence(list('ABABAB'),1)==(3,3,5,1,True)
    print('Six independent fictional review record mechanisms, 23 exact examples passed')
if __name__=='__main__':verify()
