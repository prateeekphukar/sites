"""Actual CLI subprocess tests with fictional metadata only."""
import csv,json,subprocess,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parent
NOW="2027-01-01T12:00:00+00:00"
SPECS={'signage-periodic-slot-complete-play-window-audit': ('signage_periodic_slot_complete_play_window_audit', ['signage-periodic-slot-complete-play-window-audit.authorities.csv', 'signage-periodic-slot-complete-play-window-audit.records.csv']), 'signage-unequal-slot-airtime-denominator-audit': ('signage_unequal_slot_airtime_denominator_audit', ['signage-unequal-slot-airtime-denominator-audit.authorities.csv', 'signage-unequal-slot-airtime-denominator-audit.records.csv']), 'signage-nested-playlist-multiplicity-duration-audit': ('signage_nested_playlist_multiplicity_duration_audit', ['signage-nested-playlist-multiplicity-duration-audit.authorities.csv', 'signage-nested-playlist-multiplicity-duration-audit.records.csv']), 'signage-daypart-priority-partition-audit': ('signage_daypart_priority_partition_audit', ['signage-daypart-priority-partition-audit.authorities.csv', 'signage-daypart-priority-partition-audit.records.csv']), 'signage-cycle-phase-circular-distance-audit': ('signage_cycle_phase_circular_distance_audit', ['signage-cycle-phase-circular-distance-audit.authorities.csv', 'signage-cycle-phase-circular-distance-audit.records.csv']), 'signage-counter-generation-reset-delta-audit': ('signage_counter_generation_reset_delta_audit', ['signage-counter-generation-reset-delta-audit.authorities.csv', 'signage-counter-generation-reset-delta-audit.records.csv'])}
def invoke(slug,paths=None,cutoff=NOW):
    stem,files=SPECS[slug]
    return subprocess.run([sys.executable,str(ROOT/(stem+".py")),*map(str,paths or [ROOT/"samples"/f for f in files]),"--as-of",cutoff],capture_output=True,text=True)
def changed(slug,index,fn):
    _,files=SPECS[slug]
    with tempfile.TemporaryDirectory() as td:
        paths=[ROOT/"samples"/f for f in files];src=paths[index]
        with src.open(newline="") as f:
            reader=csv.DictReader(f);headers=reader.fieldnames;data=list(reader)
        fn(data);dest=Path(td)/src.name
        with dest.open("w",newline="") as f:
            w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(data)
        paths[index]=dest;r=invoke(slug,paths)
        assert r.returncode==0,r.stderr
        return json.loads(r.stdout)
class TestUtilities(unittest.TestCase):
    def test_all_exact_cli(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                r=invoke(slug);self.assertEqual(r.returncode,0,r.stderr)
                self.assertEqual(json.loads(r.stdout),json.loads((ROOT/"samples"/(slug+".expected.json")).read_text()))
    def test_cutoff_and_schema(self):
        for slug in SPECS:
            with self.subTest(slug=slug):
                self.assertEqual(invoke(slug,cutoff="2027-01-01T12:00:00").returncode,2)
                with tempfile.TemporaryDirectory() as td:
                    bad=Path(td)/"bad.csv";bad.write_text("wrong,wrong\n1,2\n")
                    paths=[ROOT/"samples"/f for f in SPECS[slug][1]];paths[0]=bad
                    self.assertEqual(invoke(slug,paths).returncode,2)
    def test_window(self):
        s="signage-periodic-slot-complete-play-window-audit"
        r=changed(s,1,lambda d:d[0].update(window_end="138",claimed_count="2",claimed_last="130"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["complete_count"]),("aligned",2))
        r=changed(s,1,lambda d:d[0].update(claimed_count="2",claimed_last="130"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        r=changed(s,1,lambda d:d[0].update(window_start="0",window_end="10",claimed_count="0",claimed_first="",claimed_last=""))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["first_start"]),("aligned",None))
        r=changed(s,1,lambda d:d[0].update(window_start="10",window_end="18",claimed_count="1",claimed_first="10",claimed_last="10"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(loop="0"),lambda d:d[0].update(duration="0"),lambda d:d[0].update(offset="53"),lambda d:d[0].update(window_end="17"),lambda d:d[0].update(claimed_count="")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_airtime(self):
        s="signage-unequal-slot-airtime-denominator-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_bps="4000"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["airtime_bps"]),("held",4444))
        r=changed(s,1,lambda d:d[0].update(count="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["target_airtime"],r["result"]["airtime_bps"]),("held",0,0))
        r=changed(s,0,lambda d:d[0].update(claimed_full="40"))["scopes"][0]
        self.assertEqual(r["status"],"held")
        for mutation in [lambda d:d[1].update(role="TARGET"),lambda d:d[1].update(duration="0"),lambda d:d[1].update(count=""),lambda d:[x.update(count="0") for x in d],lambda d:d[1].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_nested(self):
        s="signage-nested-playlist-multiplicity-duration-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_root_count="3",claimed_root_duration="22"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["root_count"]),("held",10))
        r=changed(s,0,lambda d:d[0].update(child_repeat="0",claimed_root_count="2",claimed_root_duration="20"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,1,lambda d:d[1].update(repeat="0"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["root_duration"],r["result"]["child_count"]),("held",34,1))
        for mutation in [lambda d:d[1].update(alias="A"),lambda d:d[1].update(container="ROOT"),lambda d:d[1].update(duration="0"),lambda d:d[1].update(repeat=""),lambda d:d[1].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_daypart(self):
        s="signage-daypart-priority-partition-audit"
        r=changed(s,1,lambda d:d[1].update(priority="2"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["base"],r["result"]["b"],r["result"]["c"],r["result"]["conflict"]),("held",40,30,20,30))
        with tempfile.TemporaryDirectory() as td:
            paths=[]
            for index,name in enumerate(SPECS[s][1]):
                with (ROOT/"samples"/name).open(newline="") as f:
                    rd=csv.DictReader(f);data=list(rd);fields=rd.fieldnames
                if index==0:data[0].update(claimed_b="30",claimed_conflict="30")
                else:data[1].update(priority="2")
                path=Path(td)/name
                with path.open("w",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
                paths.append(path)
            rr=invoke(s,paths);self.assertEqual(rr.returncode,0,rr.stderr)
            r=json.loads(rr.stdout)["scopes"][0]
            self.assertEqual((r["status"],r["result"]["conflict"],r["result"]["claimed_conflict"]),("held",30,30))
        r=changed(s,1,lambda d:d[1].update(start="80"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["conflict"]),("aligned",0))
        for mutation in [lambda d:d[1].update(alias="B"),lambda d:d[1].update(start="100"),lambda d:d[1].update(end="121"),lambda d:d[1].update(priority=""),lambda d:d[1].update(unit="ms")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_phase(self):
        s="signage-cycle-phase-circular-distance-audit"
        r=changed(s,0,lambda d:d[0].update(tolerance="999",claimed_within="no"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["within_tolerance"]),("held",False))
        r=changed(s,0,lambda d:d[0].update(claimed_circular="59000"))["scopes"][0]
        self.assertIsNone(r["result"])
        r=changed(s,1,lambda d:(d[0].update(event_ms="119500"),d[1].update(event_ms="60500")))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        r=changed(s,0,lambda d:d[0].update(tolerance="30000"))["scopes"][0]
        self.assertEqual(r["status"],"aligned")
        for mutation in [lambda d:d[0].update(loop="0"),lambda d:d[0].update(tolerance="30001"),lambda d:d[0].update(claimed_within=""),lambda d:d[0].update(screen_b="A"),lambda d:d[0].update(screen_b="")]:
            self.assertIsNone(changed(s,0,mutation)["scopes"][0]["result"])
        for mutation in [lambda d:d[0].update(event_ms="-1"),lambda d:d[0].update(unit="s"),lambda d:d[0].update(screen_alias=""),lambda d:d[1].update(screen_alias="A"),lambda d:d[1].update(screen_alias="X"),lambda d:d[1].update(evidence="receipt-R1"),lambda d:d[1].update(evidence="")]:
            r=changed(s,1,mutation)["scopes"][0]
            self.assertEqual((r["status"],r["known_expected"],r["result"]),("held",2,None))
    def test_counter(self):
        s="signage-counter-generation-reset-delta-audit"
        r=changed(s,0,lambda d:d[0].update(claimed_pre="20",claimed_post="30"))["scopes"][0]
        self.assertEqual((r["status"],r["result"]["total"]),("held",50))
        with tempfile.TemporaryDirectory() as td:
            paths=[]
            for index,name in enumerate(SPECS[s][1]):
                with (ROOT/"samples"/name).open(newline="") as f:
                    rd=csv.DictReader(f);data=list(rd);fields=rd.fieldnames
                if index==0:data[0].update(expected="2",claimed_pre="20",claimed_post="0",claimed_total="20")
                else:
                    data.pop(1);data[1].update(generation="G1",count="120")
                path=Path(td)/name
                with path.open("w",newline="") as f:
                    w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
                paths.append(path)
            rr=invoke(s,paths);self.assertEqual(rr.returncode,0,rr.stderr)
            r=json.loads(rr.stdout)["scopes"][0]
            self.assertEqual((r["status"],r["result"]["pre"],r["result"]["post"]),("aligned",20,0))
        for mutation in [lambda d:d[1].update(old_terminal=""),lambda d:d[1].update(old_terminal="99"),lambda d:d[1].update(new_opening="21"),lambda d:d[1].update(from_generation="G2"),lambda d:d[1].update(sequence="3"),lambda d:d[0].update(logical_counter="K2"),lambda d:d[2].update(generation="G1"),lambda d:d.pop(1),lambda d:d[2].update(count="-1")]:
            self.assertIsNone(changed(s,1,mutation)["scopes"][0]["result"])
    def test_inventory(self):
        for s in SPECS:
            for mutation in [lambda d:d[0].update(admin=""),lambda d:d[0].update(complete="no"),lambda d:d[0].update(expected="0")]:
                self.assertEqual(changed(s,0,mutation)["scopes"][0]["status"],"held")
            r=changed(s,1,lambda d:d[0].update(scope=""))
            self.assertFalse(r["summary"]["all_aligned"])
            self.assertTrue(any(x["scope"]=="" and x["status"]=="held" for x in r["scopes"]))
            self.assertEqual(changed(s,1,lambda d:d.append({k:"" for k in d[0]})),json.loads((ROOT/"samples"/(s+".expected.json")).read_text()))
if __name__=="__main__":unittest.main()
