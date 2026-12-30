from bridge import render,parse
from csv import DictReader
from io import StringIO
import unittest
HEAD='id,title,category,status,checks\n'
class TestBridge(unittest.TestCase):
 def test_known_zero_and_unknown(self):
  got=render(HEAD+'A-01,Alpha,Obsidian,browser-pending,0\nA-02,Beta,Sheets,held,\n')
  self.assertIn('| A-01 | Alpha | Obsidian | browser-pending | 0 |',got)
  self.assertIn('| A-02 | Beta | Sheets | held | UNKNOWN |',got)
  self.assertIn('Unknown check counts: 1',got)
 def test_notion_csv_roundtrip(self):
  rows=HEAD+'A-01,Alpha & Beta,Notion,qa-ready,3\nA-02,Beta,Sheets,held,\n'
  self.assertEqual(parse(render(rows,'notion')),parse(rows))
  self.assertIn('Alpha &amp; Beta',render(rows))
 def test_rejected(self):
  for body in ['A-01,Alpha,Sheets,qa-ready,\n','A-01,Alpha,Notion,held,-1\n','A-01,Alpha,Sheets,qa-ready,1\nA-01,Beta,Sheets,held,2\n','../bad,Alpha,Sheets,held,1\n','A-01,=X,Sheets,qa-ready,1\n','A-01,Alpha,Unknown,held,1\n','A-01,Alpha,Sheets,published,1\n','A-01,Alpha,Sheets,qa-ready,1,extra\n','A-01,Alpha,Notion,held\n','A-01,"Alpha|Bogus",Notion,held,1\n','A-01,"<script>",Sheets,held,1\n','A-01,Alpha,Sheets,held,000\n','A-01,Alpha,Sheets,held,1000000\n','A-01,"Unclosed,Notion,held,1\n']:
   with self.subTest(body=body),self.assertRaises(ValueError):render(HEAD+body)
 def test_bounded(self):
  with self.assertRaises(ValueError):parse(HEAD+''.join(f'A-{i},Alpha,Sheets,held,1\n' for i in range(501)))
  with self.assertRaises(ValueError):parse(HEAD+'x'*256001)
  with self.assertRaises(ValueError):parse(HEAD)
 def test_unicode_bom(self):
  self.assertIn('Café',render('\ufeff'+HEAD+'A-01,Café,Obsidian,qa-ready,0\n'))
if __name__=='__main__':unittest.main()
