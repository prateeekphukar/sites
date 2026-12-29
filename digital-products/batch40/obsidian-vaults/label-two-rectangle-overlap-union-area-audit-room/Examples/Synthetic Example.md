# Worked examples
## Two rectangle overlap union
Input fields: `{"W":100,"H":100,"ax0":10,"ay0":20,"ax1":50,"ay1":60,"bx0":30,"by0":40,"bx1":70,"by1":80}`

Expected recorded calculation: `{"iw":20,"ih":20,"overlap":400,"union":2800,"uncovered":7200}`

Counterexample: `{"W":100,"H":100,"ax0":10,"ay0":20,"ax1":50,"ay1":60,"bx0":50,"by0":40,"bx1":90,"by1":80}` → `{"iw":0,"ih":20,"overlap":0,"union":3200,"uncovered":6800}`.

Two distinct evidenced rectangles must satisfy 0<=x0<x1<=W, 0<=y0<y1<=H. Half-open boundaries: iw=max(0,min(ax1,bx1)-max(ax0,bx0)), similarly ih. overlap=iw*ih; union=(ax1-ax0)*(ay1-ay0)+(bx1-bx0)*(by1-by0)-overlap; uncovered=W*H-union. Compare five claims separately. Touching is zero overlap, not a collision. No shape/image extraction.

## Clockwise rectangle coordinate audit
Input fields: `{"W":100,"H":80,"x":10,"y":20,"w":30,"h":15}`

Expected recorded calculation: `{"newW":80,"newH":100,"rx":45,"ry":10,"rw":15,"rh":30}`

Counterexample: `{"W":100,"H":80,"x":0,"y":50,"w":20,"h":30}` → `{"newW":80,"newH":100,"rx":0,"ry":0,"rw":30,"rh":20}`.

Require explicit CW90 top-left frame, x-right/y-down, distinct source/observed record identities/evidence, x+w<=W and y+h<=H. Derive newW=H,newH=W,rx=H-(y+h),ry=x,rw=h,rh=w. Confirm rotated rectangle lies inside new frame. This is rectangle extent geometry (not pixel center or -1 transform); compare all six claims. No actual rotation or print instruction.

[[Home]]
