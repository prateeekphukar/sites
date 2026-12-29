"""Six small independent mathematical counterexamples to closest earlier rules.
Not implementation tests by themselves; category-specific test suites must exercise
analogous actual code and formula fixtures. Synthetic data only."""
from collections import Counter

def verify():
    # A count of interval lengths can be exactly N despite overlap and a gap.
    required=range(1,6)
    intervals=[(1,3),(3,4)]
    assert sum(end-start+1 for start,end in intervals)==len(required)
    covers={n:sum(a<=n<=b for a,b in intervals) for n in required}
    assert covers=={1:1,2:1,3:2,4:1,5:0}

    # Two items aren't two ordinal slots.
    ordinals=Counter([1,1]); assert sum(ordinals.values())==2
    assert [x for x in (1,2) if not ordinals[x]]==[2] and ordinals[1]==2
    # Uniqueness is across parent objects, not just quantity per parent.
    parts=[("A",1,"P1"),("B",1,"P1")]; assert len({r[:2] for r in parts})==2
    assert len({r[2] for r in parts})==1

    # Correct new location is not proof of the transition from the declared prior one.
    declared_old=("V1","S1","B1",1); declared_new=("V2","S1","B2",1)
    current=declared_new; recorded_old=("V1","S1","B9",1)
    assert current==declared_new and recorded_old!=declared_old

    # Two separate citation IDs reference one documented root.
    cites=[("C1","ROOT1"),("C2","ROOT1")]
    assert len({c for c,_ in cites})==2 and len({r for _,r in cites})==1

    # Completed window union vs unavailable record; overlap cannot inflate coverage.
    attempts=[(1800,1802,"FOUND"),(1802,1803,"NO_RESULT"),(1804,1804,"INACCESSIBLE")]
    done={y for a,b,status in attempts if status!="INACCESSIBLE" for y in range(a,b+1)}
    inaccessible={y for a,b,status in attempts if status=="INACCESSIBLE" for y in range(a,b+1)}
    assert len(done)==4 and inaccessible-done=={1804}

    # Every assertion review may be recorded, without eliminating a discrepancy.
    assertions=[("A1","BLUE","R1"),("A2","BLUE","R2"),("A3","GREEN","R3")]
    reviews={a:(v,r,"REVIEWED") for a,v,r in assertions}
    assert all(reviews[a]==(v,r,"REVIEWED") for a,v,r in assertions)
    assert len({v for _,v,_ in assertions})==2
    return covers, len(done), len({v for _,v,_ in assertions})
if __name__=="__main__":
    print("Six independent novelty counterexamples:",verify())
