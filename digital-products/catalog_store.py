"""Read legacy full catalogs or v2 compact metadata with integrity-checked batch shards."""
from pathlib import Path
import hashlib
import json
import re
from collections import Counter

ROOT = Path(__file__).resolve().parent
FIELDS = ('templates', 'automation_commands', 'automation_files', 'product_kits', 'shared_product_files', 'sales_packages')
MARKERS = {'schema_version','record_fields','index_sha256','source'}
def digest(raw): return hashlib.sha256(raw).hexdigest()

def read_verified_index(root=ROOT):
    """Read index using root hash when v2 metadata is available."""
    root=Path(root)
    meta=json.loads((root/'catalog.json').read_bytes())
    rawidx=(root/'catalog-index.json').read_bytes()
    if meta.get('schema_version')==2 and digest(rawidx)!=meta.get('index_sha256'):
        raise ValueError('Catalog index hash mismatch')
    index=json.loads(rawidx)
    for k in ('category_targets','category_progress','template_filesets'):
        if meta.get(k)!=index.get(k):
            raise ValueError(f'Catalog index metadata mismatch: {k}')
    if meta.get('unique_workflow_families')!=index.get('unique_template_families'):
        raise ValueError('Template family count mismatch')
    return index

def load_catalog(root=ROOT):
    root = Path(root)
    meta = json.loads((root/'catalog.json').read_bytes())
    if meta.get('schema_version',1)==1:
        if not all(isinstance(meta.get(k),list) for k in FIELDS):
            raise ValueError('Invalid legacy catalog record fields')
        return meta
    if meta.get('schema_version')!=2 or meta.get('record_fields')!=list(FIELDS):
        raise ValueError('Unsupported catalog metadata format')
    if any(k in meta for k in FIELDS):
        raise ValueError('v2 metadata must not duplicate shard records')
    index=read_verified_index(root)
    records={k:[] for k in FIELDS}
    seen=set()
    for item in index['shards']:
        batch=item['batch']
        if not re.fullmatch(r'[0-9]{2,}',batch) or batch in seen or item['file']!=f'manifests/batch-{batch}.json':
            raise ValueError('Invalid or repeated batch shard path')
        seen.add(batch)
        p=(root/item['file'])
        if root.resolve() not in p.resolve().parents:
            raise ValueError('Shard escapes catalog root')
        raw=p.read_bytes()
        if digest(raw)!=item['sha256']:
            raise ValueError(f'Shard hash mismatch: {item["file"]}')
        shard=json.loads(raw)
        if shard.get('batch')!=batch or not all(isinstance(shard.get(k),list) for k in FIELDS):
            raise ValueError(f'Invalid batch record fields: {batch}')
        counts=Counter(x['platform'] for x in shard['templates'])
        counts.update(x['category'] for x in shard['product_kits'])
        if shard['automation_commands']: counts['python']+=len(shard['automation_commands'])
        if {k:v for k,v in item['category_counts'].items() if v}!=dict(counts):
            raise ValueError(f'Shard category count mismatch: {batch}')
        if sorted({x['workflow_family'] for x in shard['templates']})!=item['template_workflow_families']:
            raise ValueError(f'Shard template family mismatch: {batch}')
        for k in FIELDS: records[k].extend(shard[k])
    if meta['batch'] not in seen or max(seen, key=int)!=meta['batch']:
        raise ValueError('Latest batch does not match index')
    counts=Counter(x['platform'] for x in records['templates'])
    counts.update(x['category'] for x in records['product_kits'])
    counts['python']+=len(records['automation_commands'])
    if dict(counts)!=meta['category_progress'] or len(records['templates'])!=meta['template_filesets'] or len({x['workflow_family'] for x in records['templates']})!=meta['unique_workflow_families']:
        raise ValueError('Aggregated catalog counts differ from metadata')
    return {**{k:v for k,v in meta.items() if k not in MARKERS},**records}
