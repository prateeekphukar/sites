import unittest,subprocess,json,sys
from pathlib import Path
BASE=Path(__file__).resolve().parent
NOW='2026-12-29T00:00Z'
class TestCLI(unittest.TestCase):
    def test_appointment_attendance_audit(self):
        args=[sys.executable,'-B',str(BASE/'appointment_attendance_audit.py'),str(BASE/'samples/attendance.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['attendance_denominator'],json.loads("2"))
        self.assertEqual(json.loads(result.stdout)['no_show_rate_pct'],50.0)
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
    def test_cancelled_slot_waitlist_match(self):
        args=[sys.executable,'-B',str(BASE/'cancelled_slot_waitlist_match.py'),str(BASE/'samples/slots.csv'),str(BASE/'samples/waitlist.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['candidates'],json.loads("{\"S1\":[\"W1\"]}"))
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
    def test_appointment_buffer_conflict(self):
        args=[sys.executable,'-B',str(BASE/'appointment_buffer_conflict.py'),str(BASE/'samples/buffers.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['conflicts'],json.loads("[{\"ids\":[\"B1\",\"B2\"],\"shared\":[\"provider\"],\"overlap_minutes\":15}]"))
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
    def test_appointment_reschedule_reconcile(self):
        args=[sys.executable,'-B',str(BASE/'appointment_reschedule_reconcile.py'),str(BASE/'samples/reschedule.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['ready'],json.loads("{\"R1\":{\"version\":2,\"slot_id\":\"S2\"}}"))
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
    def test_service_session_credit_reconcile(self):
        args=[sys.executable,'-B',str(BASE/'service_session_credit_reconcile.py'),str(BASE/'samples/allowances.csv'),str(BASE/'samples/usage.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['plans'],json.loads("{\"P1\":{\"allowance\":5,\"completed\":2,\"pending\":1,\"voided\":1,\"remaining\":3,\"state\":\"review\"},\"P2\":{\"allowance\":1,\"completed\":2,\"pending\":0,\"voided\":0,\"remaining\":null,\"state\":\"hold\"}}"))
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)
    def test_appointment_confirmation_evidence(self):
        args=[sys.executable,'-B',str(BASE/'appointment_confirmation_evidence.py'),str(BASE/'samples/confirm-appointments.csv'),str(BASE/'samples/confirm-evidence.csv'),'--as-of',NOW]
        result=subprocess.run(args,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['evidence_ready'],json.loads("[\"C1\"]"))
        result=subprocess.run(args[:-1]+['2026-12-29'],capture_output=True,text=True)
        self.assertEqual(result.returncode,2)

    def test_duplicate_ids_held(self):
        import appointment_attendance_audit as m
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'x.csv'
            f.write_text('appointment_id,start,end,outcome\nA,2026-01-01T09:00Z,2026-01-01T10:00Z,completed\nA,2026-01-01T09:00Z,2026-01-01T10:00Z,no_show\n')
            out=m.run(f,m.stamp(NOW))
            self.assertEqual(out['attendance_denominator'],0)
            self.assertIsNone(out['no_show_rate_pct'])
            self.assertIsNone(out['completion_rate_pct'])
            self.assertEqual(out['duplicate_hold'],['A'])
    def test_timezone_normalization(self):
        import appointment_buffer_conflict as m
        self.assertEqual(m.stamp('2026-12-29T05:30+05:30'),m.stamp(NOW))
    def test_nonpositive_duration_hold(self):
        import appointment_buffer_conflict as m
        import tempfile
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'x.csv'
            f.write_text('appointment_id,provider,resource,start,end,setup_minutes,cleanup_minutes,state\nB,P,R,2027-01-01T10:00Z,2027-01-01T10:00Z,0,0,confirmed\n')
            out=m.run(f,m.stamp(NOW))
            self.assertEqual(out['invalid_hold'],['B'])
