from pathlib import Path
import json, re, xml.etree.ElementTree as ET
from jsonschema import Draft202012Validator
base=Path(__file__).resolve().parent
def calc(x,i):
    if len({x['evidence'],x['source_evidence'],x['observed_evidence']})!=3 or x['source_id']==x['observed_id']: return None
    if any(x[a+'_'+k]!=x[k] for a in ('source','observed') for k in ('scope_alias','revision','unit')):return None
    items={2:('horizontal_reference','vertical_reference'),3:('rectangle_a','rectangle_b'),4:('anchor_a','anchor_b')}
    if i in items:
        a,b=items[i]
        if len({x['source_id'],x['observed_id'],x[a+'_id'],x[b+'_id']})!=4 or len({x['evidence'],x['source_evidence'],x['observed_evidence'],x[a+'_evidence'],x[b+'_evidence']})!=5:return None
    W=x.get('W'); H=x.get('H')
    if i==0:
        a,b,g=x['a'],x['b'],x['g']; cn=(W+g)//(a+g); cr=(W+g)//(b+g)
        ni=min(6,(H+g)//(b+g)); nr=min(6,(H+g)//(a+g))
        best=max((j*cr+k*cn,-k,j) for k in range((ni if cn else 0)+1) for j in range((min(6,(H+g-k*(b+g))//(a+g)) if cr else 0)+1))
        total,neg,j=best
        # Choose maximal permitted j even when cr=0 (j already zero).
        return dict(YN=cn*ni,YR=cr*nr,i=-neg,j=j,total=total)
    if i==1:
        d,g,p,v,o=[x[k] for k in ('d','g','p','v','o')]
        if not (0<=o<p and p>=d+g and min(o,p-o)**2+v*v>=(d+g)**2 and 2*v>=d+g): return None
        A=len(range(d,W+1,p)); B=len(range(d+o,W+1,p)); R=len(range(d,H+1,v))
        return dict(A=A,B=B,R=R,total=sum(A if r%2==0 else B for r in range(R)))
    if i==2:
        tx,ty,mx,my,t=[x[k] for k in ('tx','ty','mx','my','t')]
        cross=abs(mx*ty-my*tx); denom=tx*ty
        return dict(xb=10000*mx//tx,yb=10000*my//ty,cross=cross,denom=denom,within=cross*10000<=t*denom)
    if i==3:
        ax,ay,ar,ab,bx,by,br,bb=[x[k] for k in ('ax0','ay0','ax1','ay1','bx0','by0','bx1','by1')]
        if not (0<=ax<ar<=W and 0<=ay<ab<=H and 0<=bx<br<=W and 0<=by<bb<=H):return None
        iw=len(set(range(ax,ar))&set(range(bx,br))); ih=len(set(range(ay,ab))&set(range(by,bb))); o=iw*ih; u=(ar-ax)*(ab-ay)+(br-bx)*(bb-by)-o
        return dict(iw=iw,ih=ih,overlap=o,union=u,uncovered=W*H-u)
    if i==4:
        ax,ay,aox,aoy,bx,by,box,boy=[x[k] for k in ('ax','ay','aox','aoy','bx','by','box','boy')]
        if not all(0<=a<=W for a in (ax,aox,bx,box)) or not all(0<=a<=H for a in (ay,aoy,by,boy)) or (ax,ay)==(bx,by) or (aox,aoy)==(box,boy):return None
        a,b,c,d=aox-ax,aoy-ay,box-bx,boy-by; m=max(abs(a-c),abs(b-d))
        return dict(dxA=a,dyA=b,dxB=c,dyB=d,maxDifference=m,within=m<=x['t'])
    X,Y,w,h=[x[k] for k in ('x','y','w','h')]
    if X+w>W or Y+h>H:return None
    return dict(newW=H,newH=W,rx=H-Y-h,ry=X,rw=h,rh=w)
slugs=["label-mixed-orientation-row-strip-bound-audit","label-staggered-circle-pitch-clearance-count-audit","label-two-axis-reference-scale-anisotropy-audit","label-two-rectangle-overlap-union-area-audit","label-two-anchor-translation-consistency-audit","label-clockwise-quarter-turn-rectangle-coordinate-audit"]
n=0
for i,s in enumerate(slugs):
    d=base/s
    fx=json.loads((d/'fixtures.json').read_text())
    inp=Draft202012Validator(json.loads((d/'input.schema.json').read_text())); out=Draft202012Validator(json.loads((d/'output.schema.json').read_text()))
    for c in [fx['valid_example']]+fx['additional_valid_examples']:
        x,y=c['input'],c['expected_output']; inp.validate(x); out.validate(y); z=calc(x,i)
        if z is None:
            assert all(y[k] is None for k in x['claims']) and y['status']=='blocked' and not y['claims_match']
        else:
            assert all(y[k]==v for k,v in z.items()),(s,z,y)
            match=z==x['claims']; assert y['claims_match']==match
            assert y['status']==('ready' if match and z.get('within',True) else 'needs_information')
        n+=1
    for c in fx['invalid_input_examples']: assert not inp.is_valid(c['input'])
    for c in fx['invalid_output_examples']: assert not out.is_valid(c['output'])
for s in base.parent.rglob('*.svg'):ET.parse(s)
for room in (base.parent/'obsidian-vaults').glob('*-room'):
    for note in room.rglob('*.md'):
        for link in re.findall(r'\[\[([^\]|]+)',note.read_text()):
            p=room/link
            assert (p if p.suffix else p.with_suffix('.md')).exists(),(note,link)
print(f'{n} fixtures, schemas, graphics and links validated; no native/model execution')
