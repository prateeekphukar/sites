"""Independent deterministic counterexamples on original miniature puzzles; not a solver."""
from collections import Counter
from itertools import product
def ranks(starts):
    distinct=sorted(set((r,c) for r,c,_ in starts))
    assert len(set(starts))==len(starts)
    return [distinct.index((r,c))+1 for r,c,_ in starts]
def intersection(across,down):
    ar,ac,aw=across; dr,dc,dw=down
    assert 1<=ar<=10 and 1<=ac<=10 and ac+len(aw)-1<=10
    assert 1<=dc<=10 and 1<=dr<=10 and dr+len(dw)-1<=10
    pos=(dc-ac,ar-dr)
    return (pos,aw[pos[0]],dw[pos[1]]) if 0<=pos[0]<len(aw) and 0<=pos[1]<len(dw) else None
def occurrences(grid,word):
    # Endpoint filtering avoids wraparound, then derive each path independently.
    out=[]
    npaths=0
    for r,c,dr,dc in product(range(4),range(4),(-1,0,1),(-1,0,1)):
        if not (dr or dc) or not (0<=r+2*dr<4 and 0<=c+2*dc<4):continue
        npaths+=1
        if ''.join(grid[r+i*dr][c+i*dc] for i in range(3))==word:
            out.append((r+1,c+1,dr,dc))
    assert npaths==48
    return out
def sudoku_groups(sol):
    rows=[list(row) for row in sol]
    cols=list(zip(*rows))
    boxes=[[sol[r+i][c+j] for i,j in product(range(2),repeat=2)] for r,c in product((0,2),repeat=2)]
    valid=lambda groups:sum(set(g)==set('1234') for g in groups)
    return valid(rows),valid(cols),valid(boxes)
def verify():
    assert ranks([(1,1,'A'),(1,1,'D'),(2,1,'A')])==[1,1,2]
    assert ranks([(2,1,'A'),(1,1,'D'),(1,1,'A')])==[2,1,1]
    assert intersection((2,1,'CAT'),(1,2,'ART'))==((1,1),'A','R')
    assert intersection((2,1,'CAT'),(1,2,'BAT'))==((1,1),'A','A')
    assert intersection((2,1,'CAT'),(1,4,'BAT')) is None
    assert occurrences(['CATX','XXXX','CATX','XXXX'],'CAT')==[(1,1,0,1),(3,1,0,1)]
    assert occurrences(['CATX','XXXX','XXXX','XXXX'],'CAT')==[(1,1,0,1)]
    assert occurrences(['TACX','XXXX','XXXX','XXXX'],'CAT')==[(1,3,0,-1)]
    assert set('AABC')==set('ABBC') and len('AABC')==len('ABBC')
    assert Counter('AABC')!=Counter('ABBC') and Counter('AABC')==Counter('BACA')
    assert len(set('ABCDEFGH'))==len(set('ABCDEFIJ'))==8
    overlap=len(set('ABCDEFGH') & set('ABCDEFIJ'));assert overlap==6 and overlap>5 and overlap<=6
    assert sudoku_groups(['1234','2341','3412','4123'])==(4,4,0)
    assert sudoku_groups(['1234','3412','2143','4321'])==(4,4,4)
    return 'six independently demonstrated puzzle QA distinctions'
if __name__=='__main__':print(verify())
