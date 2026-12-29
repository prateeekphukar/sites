"""Synthetic offline tests for each report and invalid-input behavior."""
from datetime import date
import unittest
import mini_automations as a
TODAY=date(2027,1,15)
class TestReports(unittest.TestCase):
    def test_invoices(self):
        base=dict(client="Sample",due="2027-01-10",total="90.00",paid="30",currency="USD")
        rows=[dict(base,invoice_id="A"),dict(base,invoice_id="B",currency="INR"),dict(base,invoice_id="C",due="2027-01-15"),dict(base,invoice_id="D",paid="90")]
        result=a.invoices(rows,TODAY)
        self.assertEqual(result["balance_by_currency"],{"INR":"60.00","USD":"60.00"})
        self.assertEqual([i["invoice_id"] for i in result["overdue"]],["A","B"])
        self.assertEqual(result["overdue"][0]["days_overdue"],5)
    def test_duplicate_invoice(self):
        r=dict(invoice_id="A",client="Sample",due="2027-01-10",total="90",paid="0",currency="USD")
        with self.assertRaises(ValueError): a.invoices([r,r],TODAY)
    def test_renewals(self):
        rows=[dict(subscription="Annual",amount="120",currency="USD",frequency="annual",next_due="2027-02-14"),
              dict(subscription="Weekly",amount="6",currency="USD",frequency="weekly",next_due="2027-01-14"),
              dict(subscription="Monthly",amount="5",currency="INR",frequency="monthly",next_due="2027-02-15")]
        out=a.renewals(rows,TODAY)
        self.assertEqual(out["estimated_monthly_cost"],{"INR":"5.00","USD":"36.00"})
        self.assertEqual([r["subscription"] for r in out["renewals"]],["Weekly","Annual"])
        self.assertEqual(out["renewals"][0]["status"],"overdue_check_date")
    def test_habits(self):
        dates=["2027-01-01","2027-01-02","2027-01-03","2027-01-14","2027-01-15","2027-01-15","2027-01-16"]
        rows=[dict(habit="Walk",date=d,completed="yes") for d in dates]
        self.assertEqual(a.habits(rows,TODAY)["habits"],[dict(habit="Walk",last_7_days=2,current_streak=2,longest_streak=3)])
    def test_tasks(self):
        base=dict(task="Example",priority="medium",status="open")
        rows=[dict(base,task_id="L",due="2027-01-14",priority="low"),dict(base,task_id="H",due="2027-01-20",priority="high"),dict(base,task_id="D",due="2027-01-14",status="done"),dict(base,task_id="M",due="2027-01-16"),dict(base,task_id="F",due="2027-01-23")]
        self.assertEqual([r["task_id"] for r in a.tasks(rows,TODAY)["action_queue"]],["L","H","M"])
    def test_expenses(self):
        base=dict(date="2027-01-10",merchant="Shop",category="Food",amount="12.30",currency="USD")
        rows=[base,dict(base,merchant=" shop "),dict(base,currency="INR"),dict(base,date="2026-12-10"),dict(base,date="2027-01-16")]
        out=a.expenses(rows,TODAY)
        self.assertEqual(out["totals"],{"INR":"12.30","USD":"24.60"})
        self.assertEqual(out["possible_duplicate_records"],[{"records":[2,3]}])
    def test_bad_amounts(self):
        for x in ("NaN","Infinity","-5","0.001","bad"):
            with self.subTest(x=x),self.assertRaises(ValueError): a.amount(x)
    def test_invalid_dates(self):
        for x in ("2027-02-30","20270115","2027-1-15"):
            with self.subTest(x=x),self.assertRaises(ValueError): a.day(x)
if __name__=="__main__":
    unittest.main(verbosity=2)
