#!/usr/bin/env python3
"""Find previously released kits by category or workflow family from checked shards."""
import argparse
import hashlib
import json
from pathlib import Path
from catalog_store import read_verified_index

ROOT = Path(__file__).resolve().parent
CATS = ('code', 'notion', 'sheets', 'obsidian', 'python', 'n8n', 'agent', 'prompt')

def load_records(root=ROOT):
    index = read_verified_index(root)
    for shard in index['shards']:
        p = root/shard['file']
        if root.resolve() not in p.resolve().parents:
            raise ValueError('Shard path must remain inside collection')
        data = p.read_bytes()
        if hashlib.sha256(data).hexdigest() != shard['sha256']:
            raise ValueError(f'Shard hash mismatch: {shard["file"]}')
        chunk = json.loads(data)
        for key, classifier in [('templates','platform'),('product_kits','category')]:
            for item in chunk[key]:
                yield {'category': item[classifier], 'batch': chunk['batch'],
                       'workflow': item['workflow_family'], 'path': item['id'],
                       'qa': item.get('qa','No QA level recorded')}
        for item in chunk['automation_commands']:
            yield {'category':'python', 'batch':chunk['batch'],
                   'workflow': item.get('workflow_family') or item['name'],
                   'path': item['entrypoint'], 'qa':'Shared CLI command; see entrypoint and guide.'}

def match(records, query='', category=None, batch=None):
    terms = query.casefold().replace('-', ' ').split()
    for r in records:
        hay = ' '.join((r['workflow'],r['path'])).casefold().replace('-', ' ').replace('_', ' ')
        if (category is None or r['category'] == category) and (batch is None or r['batch']==batch) and all(t in hay for t in terms):
            yield r

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('query', nargs='?', default='', help='Words in workflow/path, e.g. "condition evidence"')
    parser.add_argument('--category',choices=CATS)
    parser.add_argument('--batch',type=int)
    parser.add_argument('--limit',type=int,default=30,help='Maximum displayed hits (default 30)')
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    if args.limit<1 or args.limit>10000 or (args.batch is not None and args.batch<1):
        parser.error('limit must be 1–10000 and batch positive')
    rows=list(match(load_records(),args.query,args.category,f'{args.batch:02d}' if args.batch is not None else None))
    rows.sort(key=lambda r:(r['batch'],r['category'],r['workflow'],r['path']))
    output=rows[:args.limit]
    if args.json:
        print(json.dumps({'matches':len(rows),'shown':len(output),'records':output},indent=2,ensure_ascii=False))
    else:
        print(f'{len(rows)} matches; showing {len(output)}')
        for r in output:
            print(f"{r['category']:8} {r['batch']}  {r['workflow']}  {r['path']}")
            print(f"   QA: {r['qa']}")
if __name__=='__main__':
    main()
