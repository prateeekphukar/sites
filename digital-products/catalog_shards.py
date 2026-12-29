"""Create or verify per-batch catalog shards; no network or external actions.

Usage: python catalog_shards.py           (check shard/index bytes)
       python catalog_shards.py --write   (write verified reconstruction)
       python catalog_shards.py --migrate (convert legacy full catalog to v2)
Product records live in immutable-by-default batch shards. Root metadata records
counts and the index SHA-256; use catalog_store.load_catalog to recover all records.
"""
from __future__ import annotations
import argparse, collections, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
from catalog_store import FIELDS, MARKERS, load_catalog, digest

def batch_for(path: str) -> str:
    m = re.match(r'batch([0-9]+)(?:/|$)', path)
    if m:
        return m.group(1).zfill(2)
    if path.startswith('ready-to-sell/'):
        return '03'  # original packaged artifact batch, not a new workflow
    return '01'

def item_path(field, obj):
    if field == 'templates' or field == 'product_kits':
        return obj['id']
    if field == 'automation_commands':
        return obj['entrypoint']
    if field == 'sales_packages':
        return obj['files'][0]['path']
    return obj['path']

def encode(obj) -> bytes:
    return (json.dumps(obj, ensure_ascii=False, indent=2, sort_keys=True) + '\n').encode('utf-8')

def generate(catalog, *, canonical=False):
    groups=collections.defaultdict(lambda:{k:[] for k in FIELDS})
    for field in FIELDS:
        for o in catalog.get(field, []):
            groups[batch_for(item_path(field,o))][field].append(o)
    shards={}
    summary=[]
    for batch, records in sorted(groups.items(),key=lambda kv:int(kv[0])):
        item={'batch':batch,**records}
        path=f'manifests/batch-{batch}.json'
        data=encode(item)
        shards[path]=data
        counts=collections.Counter()
        for t in records['templates']: counts[t['platform']]+=1
        for t in records['product_kits']: counts[t['category']]+=1
        counts['python']+=len(records['automation_commands'])
        summary.append({'batch':batch,'file':path,'sha256':hashlib.sha256(data).hexdigest(),
                        'category_counts':dict(sorted(counts.items())),
                        'template_workflow_families':sorted({i['workflow_family'] for i in records['templates']})})
    aggregate=collections.Counter()
    for s in summary: aggregate.update(s['category_counts'])
    assert {k:aggregate[k] for k in catalog['category_targets']}==catalog['category_progress']
    unique={family for s in summary for family in s['template_workflow_families']}
    assert len(unique)==catalog['unique_workflow_families']
    index={'schema_version':1,'source':'canonical batch shards' if canonical else 'catalog.json compatibility mirror',
           'category_targets':catalog['category_targets'],'category_progress':catalog['category_progress'],
           'template_filesets':catalog['template_filesets'],'unique_template_families':len(unique),
           'shards':summary,'note':'Per-category counts; cross-format families deduplicated globally for template metrics. No guarantee of marketplace publication, sales, native imports, or runtime; see each kit.'}
    shards['catalog-index.json']=encode(index)
    return shards

def write_catalog(catalog, root=ROOT, *, canonical=True, permit_changed_shards=()):
    """Stage an exact reconstruction; by default reject mutation of historical shards."""
    root=Path(root)
    shards=generate(catalog, canonical=canonical)
    for name,data in shards.items():
        p=root/name
        if name.startswith('manifests/') and p.exists() and p.read_bytes()!=data and name not in permit_changed_shards:
            raise ValueError(f'Historical shard change requires explicit scope: {name}')
    if canonical:
        meta={k:v for k,v in catalog.items() if k not in FIELDS and k not in MARKERS}
        meta.update(schema_version=2,record_fields=list(FIELDS),source='catalog-index.json and per-batch manifests',index_sha256=digest(shards['catalog-index.json']))
        rootdata=encode(meta)
    else:
        rootdata=encode(catalog)
    for name,data in shards.items():
        p=root/name;p.parent.mkdir(exist_ok=True,parents=True)
        if not p.exists() or p.read_bytes()!=data:
            p.write_bytes(data)
    (root/'catalog.json').write_bytes(rootdata)
    return shards

def main():
    ap=argparse.ArgumentParser()
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument('--write',action='store_true')
    mode.add_argument('--migrate',action='store_true')
    args=ap.parse_args()
    meta=json.loads((ROOT/'catalog.json').read_text())
    cat=load_catalog(ROOT)
    canonical=meta.get('schema_version')==2 or args.migrate
    if args.write or args.migrate:
        write_catalog(cat,canonical=canonical)
    shards=generate(cat,canonical=canonical)
    for name,data in shards.items():
        p=ROOT/name
        assert p.read_bytes()==data, f'stale shard {name}'
    print(f'PASS {len(shards)-1} per-batch shards and index, {sum(cat["category_progress"].values())} category-specific types.')
if __name__=='__main__': main()
