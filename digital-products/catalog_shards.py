"""Create or verify per-batch catalog shards; no network or external actions.

Usage: python catalog_shards.py --write  (rebuild local index/shards from catalog.json)
       python catalog_shards.py          (verify shard hashes/content against catalog)
The root manifest remains the compatibility mirror for current early batches.
When that mirror grows beyond connector limits, migrate in a reviewed change to
these compact shards as canonical storage instead of reading one oversized file.
"""
from __future__ import annotations
import argparse, collections, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FIELDS = ('templates', 'automation_commands', 'automation_files', 'product_kits', 'shared_product_files', 'sales_packages')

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

def generate(catalog):
    groups=collections.defaultdict(lambda:{k:[] for k in FIELDS})
    for field in FIELDS:
        for o in catalog.get(field, []):
            groups[batch_for(item_path(field,o))][field].append(o)
    shards={}
    summary=[]
    for batch, records in sorted(groups.items()):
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
    index={'schema_version':1,'source':'catalog.json compatibility mirror',
           'category_targets':catalog['category_targets'],'category_progress':catalog['category_progress'],
           'template_filesets':catalog['template_filesets'],'unique_template_families':len(unique),
           'shards':summary,'note':'Per-category counts; cross-format families deduplicated globally for template metrics. No guarantee of marketplace publication, sales, native imports, or runtime; see each kit.'}
    shards['catalog-index.json']=encode(index)
    return shards

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    cat=json.loads((ROOT/'catalog.json').read_text())
    shards=generate(cat)
    if args.write:
        for name,data in shards.items():
            p=ROOT/name;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(data)
    for name,data in shards.items():
        p=ROOT/name
        assert p.read_bytes()==data, f'stale shard {name}; run --write after validating catalog'
    print(f'PASS {len(shards)-1} per-batch shards and index, {sum(cat["category_progress"].values())} category-specific types.')
if __name__=='__main__': main()
