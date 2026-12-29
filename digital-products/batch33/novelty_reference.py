"""Independent exact fictional bookkeeping arithmetic; no payment or accounting actions."""
from fractions import Fraction

def apport(gross,discount,priority):
    exact=[Fraction(discount*g,sum(gross)) for g in gross]
    floor=[x.numerator//x.denominator for x in exact]
    residual=discount-sum(floor)
    ordered=sorted(range(3),key=lambda i:(-(exact[i]-floor[i]),priority[i]))
    result=[q+int(i in ordered[:residual]) for i,q in enumerate(floor)]
    return floor,result,[g-v for g,v in zip(gross,result)]
def cumulative(n,q,first,second):
    a=n*first//q;b=n*(first+second)//q
    return a,b-a,n-b
def tender(captured,prior,later):
    before=[c-p for c,p in zip(captured,prior)]
    excess=[max(0,l-b) for l,b in zip(later,before)]
    return before,excess,sum(before),sum(later),all(e==0 for e in excess)
def comp(original,link,amount):
    return {k:v-(amount if k==link else 0) for k,v in original.items()}
def cohort(records,start,end,cutoff):
    denom=num=outside=late=0
    for sale,qty,day,returned in records:
        if not start<=sale<end:outside+=returned
        else:
            denom+=qty
            if day<=cutoff:num+=returned
            else:late+=returned
    return denom,num,None if denom==0 else (10000*num)//denom,outside,late
def costs(refund,freight,processing,credit,noncash):
    cash=refund+freight+processing-credit
    return cash,cash-noncash

def verify():
    assert apport([100,100,100],2,[1,2,3])==([0,0,0],[1,1,0],[99,99,100])
    assert apport([100,100,100],2,[3,2,1])[1]==[0,1,1]
    assert apport([100,200,300],7,[1,2,3])[1]==[1,2,4]
    assert cumulative(100,3,1,2)==(33,67,0)
    assert cumulative(100,3,1,1)==(33,33,34)
    assert tender([60,40],[50,0],[20,10])==([10,40],[10,0],50,30,False)
    assert tender([60,40],[50,0],[10,20])==([10,40],[0,0],50,30,True)
    assert comp({'S1':100,'S2':60},'S2',40)=={'S1':100,'S2':20}
    assert sum(comp({'S1':100,'S2':60},'S1',40).values())==120
    a=[(5,5,25,2),(12,7,20,3),(8,3,40,1)]
    assert cohort(a,0,10,30)==(8,2,2500,3,1) and cohort(a,0,10,40)==(8,3,3750,3,0)
    assert costs(1000,200,100,50,400)==(1250,850)
    assert costs(0,0,0,50,25)==(-50,-75)
    print('six independently demonstrated fictional return arithmetic distinctions')
if __name__=='__main__':verify()
