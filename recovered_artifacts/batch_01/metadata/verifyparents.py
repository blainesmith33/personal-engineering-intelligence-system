"""Recheck Batch 1 from the repository root. No historical code is executed."""
import hashlib
import html
import json
import re
import subprocess
from pathlib import Path
from collections import Counter

if not __debug__:
    raise RuntimeError("Run without -O so verification assertions are active")

root = Path('recovered_artifacts/batch_01')
meta = root / 'metadata'
base = '2a08f763a7e962983ed9700f7da94fc9fcdf67ce'
checkpoint = '3fb9f8445692bdc97a2060b4fbf494abc055f72a'

def git(*args):
    return subprocess.check_output(['git', *args])

def sha(b):
    return hashlib.sha256(b).hexdigest()

def rows(path):
    return [json.loads(line) for line in path.read_bytes().splitlines()]

records = [r for r in rows(root.parent / 'recovery_register.jsonl') if r['batch'] == 1]
reg = {r['id']: r for r in records}
assert len(reg) == len(records)
archives = {}
graphs = {}
active = {}
for r in records:
    p = r['provenance']
    name = p['raw_archive']
    if name not in archives:
        raw = git('show',base+':'+name)
        assert raw == Path(name).read_bytes() == git('show','HEAD:'+name)
        archives[name] = raw
        graphs[name] = json.loads(raw)
        active[name] = set()
        cur = graphs[name]['current_node']
        while cur:
            active[name].add(cur)
            cur = graphs[name]['mapping'][cur]['parent']
assert len(archives) == 3

def message(p):
    return graphs[p['raw_archive']]['mapping'][p['node']]['message']

def payload(p):
    return message(p)['content']['parts'][int(p['source_location'].split('/')[-1])].encode('utf-8')

parents = [r for r in records if r['category']=='tool payload']
assert len(parents) == 9
for r in parents:
    p = r['provenance']
    b = payload(p)
    path = r['destination']
    assert sha(b) == p['payload_sha256'] == r['destination_sha256']
    assert b == git('show',checkpoint+':'+path) == git('show','HEAD:'+path) == Path(path).read_bytes()
    print(r['id'], len(b), sha(b))
print('9/9 parent payloads match the baseline part, checkpoint, HEAD and working file')
spans = fences = 0
destinations = {}
for r in records:
    assert not set(r['related']).difference(reg)
    p = r['provenance']
    name = p['raw_archive']
    z = message(p)
    assert sha(archives[name]) == p['raw_archive_sha256']
    assert z['id'] == p['message'] and z['create_time'] == p['timestamp']
    assert (p['node'] in active[name]) == (p['branch']=='active')
    a,b = p['raw_node_bytes']
    raw_node = archives[name][a:b]
    assert sha(raw_node) == p['raw_node_sha256']
    assert json.loads(raw_node) == graphs[name]['mapping'][p['node']]
    if not p['payload_sha256']:
        assert z['metadata']['attachments']
        continue
    whole = payload(p)
    lo,hi = p['payload_bytes']
    assert 0 <= lo < hi <= len(whole)
    part = whole[lo:hi]
    assert sha(whole)==p['payload_sha256'] and sha(part)==p['span_sha256']
    spans += 1
    if re.fullmatch(r'[IAB]\d{3}-F\d+', r['id']):
        assert whole[:lo].splitlines()[-1].strip().startswith(b'```')
        assert (hi==len(whole) and r['source'] in ('A003','A017')) or whole[hi:].lstrip(b'\n').split(b'\n')[0].strip()==b'```'
        fences += 1
    path = r['destination']
    if not path:
        continue
    saved = Path(path).read_bytes()
    assert sha(saved)==r['destination_sha256']
    if path.startswith(str(root)+'/'):
        if path not in destinations:
            assert saved == git('show',r['preservation_commit']+':'+path) == git('show','HEAD:'+path)
            destinations[path] = set()
        destinations[path].add(r['id'])
        if r['category'] in ('embedded lock','embedded context'):
            assert saved==whole and saved[lo:hi]==part
        else:
            assert saved==part,r['id']
    elif r['category'] in ('Python file','plan file','shell script'):
        assert saved == part
assert fences==288
print(len(records),'resolved register entries,',spans,'hashed spans,',fences,'fences')
ledger = rows(meta/'payload_coverage.jsonl')
assert {x['source'] for x in ledger} == {r['source'] for r in records if r['provenance']['payload_sha256']}
for item in ledger:
    b = payload(reg[item['source']]['provenance'])
    assert sha(b)==item['sha256'] and len(b)==item['payload_size']
    pos = 0
    for s in item['partition']:
        a,end = s['bytes']
        assert a==pos and end>a and sha(b[a:end])==s['sha256']
        pos=end
    assert pos==len(b)
for parent,ids in [('IF1T',['UD10','IF1-bridge','IMP10']),('IF3T',['IF3T-preamble','VAL8','IF3T-followup']),('IF4T',['IF4T-preamble','BIND9'])]:
    b=payload(reg[parent]['provenance'])
    pos=0
    for i in ids:
        a,end=reg[i]['provenance']['payload_bytes']
        assert a==pos
        pos=end
    assert pos==len(b)
expected = list(re.finditer(rb'^\d+\. [A-Z].*\(LOCK (\d)\)$',payload(reg['IF1T']['provenance']),re.M))
assert len(expected)==7
for m in expected:
    p=reg['LOCK0'+m[1].decode()]['provenance']
    lo,hi=p['payload_bytes']
    assert lo==m.start() and re.match(rb'^\d+\. ',payload(p)[hi:])
nodes=rows(meta/'nodes.jsonl')
assert len(nodes)==598 and {n['node'] for n in nodes}=={n for j in graphs.values() for n in j['mapping']}
for n in nodes:
    a,b=n['raw_node_bytes']
    assert sha(archives[n['archive']][a:b])==n['sha256']
print(len(ledger),'contiguous payload partitions, 7 embedded lock sections,',len(nodes),'nodes')
for i in ('I003','I024','A093','A095'):
    path=meta/'discrepancies'/(i+'.json')
    doc=json.loads(path.read_bytes())
    p=doc['source']
    a,b=p['payload_bytes']
    v=payload(p)[a:b]
    w=git('show',base+':'+doc['prior_path'])
    assert v==Path(doc['extraction']).read_bytes() and w==Path(doc['prior_path']).read_bytes()
    assert sha(v)==doc['source_sha256'] and sha(w)==doc['prior_sha256']
    cells=re.findall('<td><pre><span></span>(.*?)</pre></td>',path.with_suffix('.html').read_bytes().decode(),re.S)
    for col,(key,value) in enumerate([('source',v),('previous',w)]):
        assert ''.join(row[key] for row in doc['comparison']).encode()==value
        assert ''.join(map(html.unescape,cells[col::2])).encode()==value
print('4/4 side-by-side comparisons reproduce both complete texts')
images=set()
for f in (meta/'screenshots').glob('*.json'):
    x=json.loads(f.read_bytes())
    a=x['attachment']
    z=message(x['provenance'])
    assert x['recovery_status']==reg[x['id']]['recovery_status']=='MISSING_SOURCE_NOT_LOCATED'
    assert x['destination'] is None and reg[x['id']]['destination'] is None
    assert a==reg[x['id']]['attachment'] and all(a[k]==v for k,v in z['metadata']['attachments'][0].items())
    assert a['pointers']==[v['asset_pointer'] for v in z['content']['parts'] if isinstance(v,dict)]
    assert x['context'] and x['archive_lead'] and z['id']==x['provenance']['message']
    images.add(a['id'])
assert len(images)==9
print('9/9 screenshot metadata records, 0 image files')
originals={p for p in git('ls-tree','-r','--name-only','0ab1c17','--',str(root)).decode().splitlines()}
assert originals==set(destinations)
assert all(r['destination'] in destinations for r in records if r['recovery_status']=='RECOVERED_AND_VERIFIED')
print(len(originals),'unique preserved files, all registered')
print(Counter(r['recovery_status'] for r in records))
