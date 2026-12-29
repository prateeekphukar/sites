"""Run real CLI fixtures and adversarial CSV mutations; no network, no real data."""
import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parent
S=ROOT/'samples'
CUTOFF='2027-01-01T12:00Z'
CASE={
 'report_source_freshness_cutoff_gate': ['freshness-sources.csv','freshness-refreshes.csv'],
 'report_required_partition_coverage': ['partitions-required.csv','partitions-received.csv'],
 'controlled_document_distribution_acknowledgement': ['document-current.csv','document-recipients.csv','document-ack.csv'],
 'superseded_document_copy_retrieval_audit':['retrieval-current.csv','retrieval-copies.csv','retrieval-events.csv'],
 'membership_dues_evidence_allocation':['dues-obligations.csv','dues-receipts.csv','dues-allocations.csv'],
 'membership_roster_effective_status_reconcile':['roster-snapshot.csv','roster-events.csv'],
}
def cli(name,paths=None,cutoff=CUTOFF):
    return subprocess.run([sys.executable,'-B',str(ROOT/(name+'.py')),*map(str,paths or [S/p for p in CASE[name]]),'--as-of',cutoff],capture_output=True,text=True)
class EvidenceReviewTests(unittest.TestCase):
    def result(self,name,paths=None):
        r=cli(name,paths); self.assertEqual(r.returncode,0,r.stderr);return json.loads(r.stdout)
    def mutate(self,name,index,func):
        paths=[S/f for f in CASE[name]]
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'modified.csv'
            with paths[index].open(newline='') as f: data=list(csv.reader(f))
            func(data)
            with p.open('w',newline='') as f: csv.writer(f).writerows(data)
            paths[index]=p
            return self.result(name,paths)
    def test_fixtures(self):
        for name in CASE:
            with self.subTest(name=name):
                self.assertEqual(self.result(name),json.loads((S/(name+'.expected.json')).read_text()))
    def test_naive_cutoff_fails(self):
        for name in CASE:
            with self.subTest(name=name): self.assertEqual(cli(name,cutoff='2027-01-01T12:00').returncode,2)
    def test_malformed_header_fails(self):
        with tempfile.TemporaryDirectory() as d:
            bad=Path(d)/'bad.csv';bad.write_text('bad,bad\n1,2\n')
            for name in CASE:
                with self.subTest(name=name): self.assertEqual(cli(name,[bad,*[S/f for f in CASE[name][1:]]]).returncode,2)
    def test_freshness_duplicate_id_holds_source(self):
        n='report_source_freshness_cutoff_gate'
        d=self.mutate(n,1,lambda x: x.append(x[1][:]));self.assertEqual(d['sources']['S1']['status'],'hold_invalid');self.assertFalse(d['required_gate_pass'])
    def test_freshness_exact_threshold_and_one_second_stale(self):
        n='report_source_freshness_cutoff_gate';d=self.result(n);self.assertEqual(d['sources']['S1']['status'],'fresh')
        d=self.mutate(n,1,lambda x: x[1].__setitem__(2,'2027-01-01T10:59:59Z')); self.assertEqual(d['sources']['S1']['status'],'stale')
    def test_partition_zero_denominator_blank(self):
        d=self.mutate('report_required_partition_coverage',0,lambda x:x.__delitem__(slice(1,None)));self.assertIsNone(d['coverage_fraction']);self.assertFalse(d['all_aligned'])
    def test_partition_bad_checksum_holds(self):
        d=self.mutate('report_required_partition_coverage',1,lambda x:x[1].__setitem__(7,'not-a-checksum'));self.assertEqual(d['partitions'][0]['status'],'hold_invalid')
    def test_ack_duplicate_evidence_holds(self):
        d=self.mutate('controlled_document_distribution_acknowledgement',2,lambda x:x[2].__setitem__(6,x[1][6]));self.assertEqual(d['assignments'][0]['status'],'hold_duplicate_ack_evidence')
    def test_retrieval_wrong_evidence_time_holds(self):
        d=self.mutate('superseded_document_copy_retrieval_audit',2,lambda x:x[1].__setitem__(4,'2027-01-01T08:59Z'));self.assertEqual(d['copies']['C1'],'hold_invalid')
    def test_dues_duplicate_allocation_and_period_hold(self):
        d=self.mutate('membership_dues_evidence_allocation',2,lambda x:x.append(x[1][:]));self.assertEqual(d['obligations']['O1']['status'],'hold_receipt_conflict');self.assertIsNone(d['obligations']['O1']['verified_allocated_minor'])
        d=self.mutate('membership_dues_evidence_allocation',1,lambda x:x[1].__setitem__(2,'2027-02'));self.assertEqual(d['obligations']['O1']['status'],'hold_receipt_conflict')
    def test_roster_equal_cutoff_and_duplicate(self):
        d=self.mutate('membership_roster_effective_status_reconcile',1,lambda x:x[2].__setitem__(2,CUTOFF));self.assertEqual(d['members']['M1']['effective_status'],'left');self.assertEqual(d['members']['M1']['future_events_excluded'],0)
        d=self.mutate('membership_roster_effective_status_reconcile',1,lambda x:x.append(x[1][:]));self.assertEqual(d['members']['M1']['status'],'hold_invalid')
if __name__=='__main__': unittest.main()
