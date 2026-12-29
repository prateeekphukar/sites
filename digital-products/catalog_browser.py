"""Generate an accessible Markdown catalog from local, verified catalog metadata.

No network, account operations, payment or external data. This is an index helper,
not an additional commercial product. Run after verify_catalog.py and shard checks.
"""
from pathlib import Path
import argparse, json, collections, urllib.parse
from catalog_store import read_verified_index, digest
ROOT=Path(__file__).resolve().parent
LABELS={'code':'Code utilities','notion':'Notion import kits','sheets':'Sheets workbooks',
        'obsidian':'Obsidian vaults/notes','python':'Python tools','n8n':'n8n starters',
        'agent':'Portable AI-agent specifications','prompt':'Prompt kits'}
def target(item,platform):
    ident=item['id']
    p=ROOT/ident
    if p.is_file(): return ident
    if platform in ('notion','obsidian','code','n8n','prompt','agent'):
        for entry in ('README.md','SYSTEM.md','Home.md'):
            if (p/entry).is_file(): return f'{ident}/{entry}'
    return ident
def build(batch):
    path=ROOT/'manifests'/f'batch-{batch:02d}.json'
    index=read_verified_index(ROOT)
    matches=[s for s in index['shards'] if s['file']==str(path.relative_to(ROOT))]
    if len(matches)!=1: raise ValueError('Batch not present in checked index')
    raw=path.read_bytes()
    if digest(raw)!=matches[0]['sha256']: raise ValueError('Batch shard checksum mismatch')
    data=json.loads(raw)
    buckets=collections.defaultdict(list)
    for item in data['templates']: buckets[item['platform']].append(item)
    for item in data['product_kits']: buckets[item['category']].append(item)
    for a in data['automation_commands']:
        buckets['python'].append({'id':a['entrypoint'], 'workflow_family':a['name'], 'qa':a['qa']})
    lines=[f'# Batch {batch:02d}: source catalog','',
           f'{sum(map(len,buckets.values()))} category-specific task types in this batch. Categories are counted separately; cross-format families share a workflow ID where relevant. No marketplace sales are implied.','',
           'All source examples are fictional. See each guide for scope and verification; live runtime/import or model performance is not implied by a specification.','']
    for k,title in LABELS.items():
        items=sorted(buckets[k],key=lambda x:x['workflow_family'])
        if not items: continue
        lines += [f'## {title} ({len(items)})','','| Workflow family | Source |','|---|---|']
        for x in items:
            url=urllib.parse.quote('../'+target(x,k),safe='/')
            lines.append(f"| {x['workflow_family']} | [Open source kit]({url}) |")
        lines.append('')
    return '\n'.join(lines)+'\n'
def main():
    arg=argparse.ArgumentParser();arg.add_argument('batch',type=int);arg.add_argument('--write',action='store_true');a=arg.parse_args()
    content=build(a.batch)
    if a.write:
        p=ROOT/f'batch{a.batch:02d}'/'CATALOG.md'
        p.parent.mkdir(exist_ok=True)
        p.write_text(content,encoding='utf-8')
    else: print(content,end='')
if __name__=='__main__':main()
