"""Validate every claimed template file against its manifest; no network or writes."""
from pathlib import Path
import csv, hashlib, json, re, xml.etree.ElementTree as ET, zipfile

ROOT = Path(__file__).resolve().parent
from catalog_store import load_catalog
catalog = load_catalog(ROOT)
items = catalog['templates']
assert len({i['id'] for i in items}) == len(items) == catalog['template_filesets']
assert len({i['workflow_family'] for i in items}) == catalog['unique_workflow_families']
for item in items:
    for file in item['files']:
        p = ROOT / file['path']
        assert p.is_file() and ROOT in p.resolve().parents
        assert hashlib.sha256(p.read_bytes()).hexdigest() == file['sha256'], p
        if p.suffix == '.csv':
            with p.open(encoding='utf-8', newline='') as f:
                rows = list(csv.reader(f))
            assert len(rows) >= 2 and all(len(r) == len(rows[0]) for r in rows)
            assert len(set(rows[0])) == len(rows[0])
        elif p.suffix == '.svg': ET.parse(p)
        elif p.suffix == '.xlsx':
            with zipfile.ZipFile(p) as z: assert z.testzip() is None
        elif p.suffix == '.md': assert p.read_text().strip()
for f in catalog.get('automation_files', []):
    p = ROOT / f['path']
    assert ROOT in p.resolve().parents and p.is_file()
    assert hashlib.sha256(p.read_bytes()).hexdigest() == f['sha256']
for package in catalog.get('sales_packages', []):
    for f in package['files']:
        p = ROOT / f['path']
        assert ROOT in p.resolve().parents and p.is_file()
        assert hashlib.sha256(p.read_bytes()).hexdigest() == f['sha256']
        if p.suffix == '.zip':
            with zipfile.ZipFile(p) as z: assert z.testzip() is None
for kit in catalog.get('product_kits', []):
    for f in kit['files']:
        p=ROOT/f['path']
        assert ROOT in p.resolve().parents and p.is_file()
        assert hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
        if p.suffix=='.json': json.loads(p.read_text())
        elif p.suffix=='.svg': ET.parse(p)
for f in catalog.get('shared_product_files', []):
    p=ROOT/f['path']
    assert ROOT in p.resolve().parents and hashlib.sha256(p.read_bytes()).hexdigest()==f['sha256']
if 'category_progress' in catalog:
    progress={k:0 for k in catalog['category_targets']}
    assert len({x['id'] for x in catalog['product_kits']})==len(catalog['product_kits'])
    # Prevent count inflation when naming a category-local workflow twice.
    def normalized(value):
        return re.sub(r"[^a-z0-9]+", "-", value.casefold()).strip("-")
    records=[(i["platform"], i["id"], i["workflow_family"]) for i in items]
    records += [(i["category"], i["id"], i["workflow_family"]) for i in catalog["product_kits"]]
    ids=[normalized(i[1]) for i in records]
    pairs=[(i[0], normalized(i[2])) for i in records]
    assert len(set(ids))==len(ids), "duplicate normalized product ID"
    assert len(set(pairs))==len(pairs), "duplicate normalized category workflow family"
    assert all(i[0] in progress and i[1] and i[2] for i in records)
    for i in items: progress[i['platform']]+=1
    for i in catalog['product_kits']: progress[i['category']]+=1
    progress['python']+=len(catalog['automation_commands'])
    assert progress==catalog['category_progress']
    print(f"{sum(progress.values())} category-specific task products/types checked; {progress}")
assert len({c['name'] for c in catalog.get('automation_commands', [])}) == len(catalog.get('automation_commands', []))
print(f"{len(catalog.get('automation_commands', []))} automation commands in manifest; run unit tests separately.")
print(f"{len(items)} template filesets, {catalog['unique_workflow_families']} distinct workflow families verified.")
