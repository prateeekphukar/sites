"""Test metadata migration and tamper rejection using a temporary copy of catalogs only."""
import json, hashlib, shutil, tempfile, unittest
from pathlib import Path
from catalog_store import FIELDS, ROOT, load_catalog
from catalog_shards import write_catalog

def norm(c):
    return {**{k:v for k,v in c.items() if k not in FIELDS},
            **{k:sorted(json.dumps(r,ensure_ascii=False,sort_keys=True) for r in c[k]) for k in FIELDS}}

class CatalogStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.r=Path(self.tmp.name)
        shutil.copy(ROOT/'catalog.json',self.r)
        shutil.copy(ROOT/'catalog-index.json',self.r)
        shutil.copytree(ROOT/'manifests',self.r/'manifests')
    def tearDown(self): self.tmp.cleanup()
    def test_lossless_migration_and_unchanged_shards(self):
        before=load_catalog(self.r)
        # Always exercise the legacy-reader route even after the live collection migrates.
        (self.r/'catalog.json').write_text(json.dumps(before,ensure_ascii=False))
        self.assertEqual(norm(load_catalog(self.r)), norm(before))
        hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.r/'manifests').glob('*.json')}
        write_catalog(before,self.r)
        self.assertEqual(norm(before), norm(load_catalog(self.r)))
        self.assertEqual(hashes,{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (self.r/'manifests').glob('*.json')})
        root=json.loads((self.r/'catalog.json').read_bytes())
        self.assertEqual(root['schema_version'],2)
        self.assertTrue(all(k not in root for k in FIELDS))
    def test_tampered_shard_rejected(self):
        write_catalog(load_catalog(self.r),self.r)
        p=next((self.r/'manifests').glob('*.json'))
        p.write_bytes(p.read_bytes()+b' ')
        with self.assertRaisesRegex(ValueError,'Shard hash mismatch'):load_catalog(self.r)
    def test_tampered_index_rejected(self):
        write_catalog(load_catalog(self.r),self.r)
        p=self.r/'catalog-index.json'
        p.write_bytes(p.read_bytes()+b' ')
        with self.assertRaisesRegex(ValueError,'index hash mismatch'):load_catalog(self.r)
    def test_historical_shard_mutation_requires_scope(self):
        cat=load_catalog(self.r)
        old=(self.r/'manifests/batch-01.json').read_bytes()
        cat['templates'][0]['qa']='changed historical proof without scope'
        with self.assertRaisesRegex(ValueError,'Historical shard change'):write_catalog(cat,self.r)
        self.assertEqual((self.r/'manifests/batch-01.json').read_bytes(),old)
    def test_new_shard_without_historic_mutation(self):
        cat=load_catalog(self.r)
        write_catalog(cat,self.r)
        previous={p.name:p.read_bytes() for p in (self.r/'manifests').glob('*.json')}
        # Fixture only: never enters production catalog or product totals.
        batch=str(int(cat['batch'])+1).zfill(2)
        cat['batch']=batch
        cat['product_kits'].append({'id':f'batch{batch}/code/synthetic_test_only','category':'code','workflow_family':'synthetic-test-only','files':[],'qa':'test fixture only'})
        cat['category_progress']['code']+=1
        write_catalog(cat,self.r)
        self.assertEqual(norm(cat),norm(load_catalog(self.r)))
        self.assertTrue((self.r/f'manifests/batch-{batch}.json').is_file())
        for name,raw in previous.items():self.assertEqual(raw,(self.r/'manifests'/name).read_bytes())
    def test_wrong_aggregate_metadata_rejected(self):
        write_catalog(load_catalog(self.r),self.r)
        p=self.r/'catalog.json'
        m=json.loads(p.read_bytes())
        m['category_progress']['code']+=1
        p.write_text(json.dumps(m))
        with self.assertRaisesRegex(ValueError,'metadata mismatch'):load_catalog(self.r)
if __name__=='__main__': unittest.main()
