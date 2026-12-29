"""Original, independent arithmetic examples; no pattern files or physical actions."""
from fractions import Fraction
from math import ceil

def fit(w,h,count,over,l,r,t,b,piece_w,piece_h):
    exact_w=Fraction(w*over*254,count*10);exact_h=Fraction(h*over*254,count*10)
    required_w=ceil(exact_w)+l+r;required_h=ceil(exact_h)+t+b
    return required_w,required_h,piece_w>=required_w,piece_h>=required_h

def deficits(colors):
    totals=[max(a+b-stock,0) for a,b,stock,cap in colors]
    packs=[ceil(Fraction(d,c[3])) for d,c in zip(totals,colors)]
    pooled=ceil(Fraction(sum(totals),colors[0][3])) if len({x[3] for x in colors})==1 else None
    return totals,packs,sum(packs),pooled

def remnants(lengths,segment,bundle):
    divs=[divmod(x,segment) for x in lengths]
    return [x[0] for x in divs],[x[1] for x in divs],sum(x[0] for x in divs)//bundle,sum(lengths)//(segment*bundle)

def area_union(w,h,rect_a,rect_b):
    # A set-based oracle independent of the production rectangle cross-product.
    def cells(rect):
        x1,y1,x2,y2=rect
        return {(x,y) for x in range(x1,x2+1) for y in range(y1,y2+1)}
    a,b=cells(rect_a),cells(rect_b)
    return len(a),len(b),len(a&b),len(a|b),w*h-len(a|b)

def center(w,h,x2,y2):
    return w,h,("midcell" if w%2 else "boundary"),("midcell" if h%2 else "boundary"),x2-w,y2-h

def lot(a,b,need,same):
    return max(a,b),a+b,sum(x>=need for x in (a,b)),(max(a,b) if same else a+b)>=need

def verify():
    assert fit(100,60,28,2,20,30,10,30,231,150)==(232,149,False,True)
    assert fit(100,60,28,2,20,30,10,30,232,149)==(232,149,True,True)
    assert deficits([(60,60,100,100),(70,30,80,100)])==([20,20],[1,1],2,1)
    assert deficits([(60,60,100,100),(70,30,80,10)])==([20,20],[1,2],3,None)
    assert remnants([40,40,40],60,2)==([0,0,0],[40,40,40],0,1)
    assert remnants([120,0,0],60,2)==([2,0,0],[0,0,0],1,1)
    assert area_union(10,4,(1,1,6,4),(5,1,10,4))==(24,24,8,40,0)
    assert area_union(10,4,(1,1,6,4),(5,2,10,4))==(24,18,6,36,4)
    assert center(5,4,4,4)==(5,4,"midcell","boundary",-1,0)
    assert center(5,4,5,4)==(5,4,"midcell","boundary",0,0)
    assert lot(60,40,80,True)==(60,100,0,False) and lot(60,40,80,False)==(60,100,0,True)
    assert lot(80,40,80,True)==(80,120,1,True)
    print("six independently demonstrated counted embroidery arithmetic distinctions")
if __name__=="__main__":verify()
