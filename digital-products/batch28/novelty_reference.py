"""Independent synthetic metadata counterexamples, not production tests."""
from collections import Counter
def verify():
    paths=["Docs/Guide.pdf","docs/guide.pdf"]
    assert len(set(paths))==2 and len({s.lower() for s in paths})==1
    assert "readme/child.pdf".startswith("readme"+"/") and not "readme2/child.pdf".startswith("readme"+"/")
    packed=[12,6];raw=[15,8]
    assert sum(packed)<=20 and max(packed)>10 and packed[0]-raw[0]==-3
    required={(i,f) for i in ("A","B") for f in ("PDF","XLSX")}
    got=Counter([("A","PDF"),("A","PDF"),("A","XLSX"),("B","PDF")])
    assert sum(got.values())==len(required)==4
    assert len({key[0] for key in got})==2 and sum(got[k]==1 for k in required)==2
    assert got[("B","XLSX")]==0 and got[("A","PDF")]==2
    # Exact presence count cannot substitute for role-specific field requirements.
    roles={"input":"INPUT_SAMPLE","formula":"FORMULA"}
    good_blank={"input":("EMPTY",None),"formula":("FORMULA","U1")}
    good_demo={"input":("SAMPLE",None),"formula":("FORMULA","U1")}
    wrong_blank={"input":("SAMPLE",None),"formula":("EMPTY",None)}
    assert sum(x[0]!="EMPTY" for x in good_blank.values())==sum(x[0]!="EMPTY" for x in wrong_blank.values())
    assert good_blank["input"][0]=="EMPTY" and wrong_blank["input"][0]!="EMPTY" and good_demo["formula"][1]=="U1"
    nodes={"A","B","C","D"};edges=[("A","B"),("C","D"),("D","C")]
    assert all(a in nodes and b in nodes for a,b in edges)
    def reachable(edges):
        found={"A"}
        for _ in range(len(nodes)-1):
            found|={b for a,b in edges if a in found}
        return found
    assert reachable(edges)=={"A","B"} and reachable(edges+[("B","C")])==nodes
    # Ordinary BFS can reach target B but does not require passing guide C.
    direct=[("A","B"),("A","C")]
    def reach_from(seed,edges):
        found={seed}
        for _ in range(len(nodes)-1):found|={b for a,b in edges if a in found}
        return found
    assert "B" in reach_from("A",direct) and "C" in reach_from("A",direct)
    assert "B" not in reach_from("C",direct)
    assert "B" in reach_from("C",direct+[("C","B")]) and "B" in reach_from("A",[("A","B")])
    required={"OPEN","EDIT","FREE"};options=[{"OPEN","FREE"},{"OPEN","EDIT"}]
    assert set.union(*options)==required and not any(required<=o for o in options)
    return "six independent distinct metadata mechanisms"
if __name__=="__main__":print(verify())
