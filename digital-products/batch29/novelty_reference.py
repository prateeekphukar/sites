"""Independent arithmetic examples for fictional practice-score records only."""
from fractions import Fraction
def verify():
    a,b=(3,5),(40,100)
    assert a[0]<b[0] and Fraction(*a)>Fraction(*b)
    assert Fraction(a[0]+b[0],a[1]+b[1])==Fraction(43,105) and Fraction(*a)==Fraction(3,5)
    threshold=(8000*120+9999)//10000
    assert threshold-73==23 and threshold-73>20
    exact=(7750*120+9999)//10000-73
    assert exact==20
    older,latest=Fraction(80,100),Fraction(7,10)
    cap=7500
    assert min(cap,older.numerator*10000//older.denominator)==7500
    assert min(cap,latest.numerator*10000//latest.denominator)==7000
    # Pending and excused contribute differently to the possible interval.
    earned=8;current=10+10;pending=10
    assert Fraction(earned,current)==Fraction(2,5)
    assert (Fraction(earned,current+pending),Fraction(earned+pending,current+pending))==(Fraction(4,15),Fraction(3,5))
    assert Fraction(earned,current-10)==Fraction(4,5)
    # An explicitly supplied floor cannot increase an original score.
    def penalty(delay,original):
        steps=(max(delay-10,0)+59)//60
        return min(original,max(5,original-2*steps))
    assert (penalty(11,8),penalty(10,8),penalty(11,3))==(6,8,3)
    # Included quality points and earned credits are independent.
    credits=[3,3];quality=[2,4]
    assert sum(credits)==6 and sum(c*q for c,q in zip(credits,quality))==18
    assert sum(credits)-3==3
    assert sum([3,0])==3 and sum(credits)==6
    return "six independent synthetic arithmetic distinctions"
if __name__=="__main__":print(verify())
