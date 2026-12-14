"""Compare the two historical records to sparse, typed POI output without text cleanup."""
from pathlib import Path
import json,re,sys,hashlib
from collections import Counter

prior=Path('runs/japan-2026-001/09-evidence-validation-i001')
dest=Path(sys.argv[1])
def read(path):
    return json.loads(path.read_bytes())
def write(name,data):
    with (dest/name).open('x',encoding='utf-8',newline='\n') as out:
        json.dump(data,out,ensure_ascii=False,indent=2)

cells=read(dest/'extracted-cells.json')
sources={f['rootSourceId']:f for f in read(prior/'sources/manifest.json')['files']}
lineage=read(prior/'evidence-lineage.json')
observations=read(prior/'validated-evidence.json')['observations']
checks=[]
for i in range(42,97):
    key='O'+str(i)
    o,=[o for o in observations if o['observationId']==key]
    f=sources[o['sourceId']]
    book=f['artifactId']
    path=f['path']
    if book not in ('L1','L2') or hashlib.sha256(Path(path).read_bytes()).hexdigest()!=f['responseSha256']:
        raise ValueError(path)
    links=[x for x in lineage[key] if x['path']==path]
    valid=len(links)==1 and links[0]['sha256']==f['responseSha256'] and all(
        links[0][k]==o[k] for k in ('locator','sourceId','url')) and o['url']==f['resolvedTargetUrl']
    loc=re.fullmatch(r'Sheet (.+)!(([A-Z]+)\d+), label ([A-Z]+\d+), age row (\d+), unit row (\d+)',o['locator'])
    if not loc:
        raise ValueError(o['locator'])
    sheet,value,col,label,age,unit=loc.groups()
    index={c['address']:c for c in cells[book].get(sheet,[])}
    fields={}
    for name,address,expected in [('value',value,o['value']),('originalLabel',label,o['dimensions']['originalLabel']),
                                  ('age',col+age,o['dimensions']['age']),('unit',col+unit,o['unit'])]:
        c=index.get(address,{})
        actual=c.get('raw')
        kind=c.get('type','MISSING')
        if not valid:
            status,reason='unverifiable','Workbook lineage or locator disagreement'
        elif actual is None:
            status,reason='unverifiable',kind
        elif actual==expected and kind==('NUMERIC' if name=='value' else 'STRING'):
            status,reason='match','Equal typed raw value'
        else:
            status,reason='mismatch','Different raw value or cell type'
        fields[name]=dict(address=address,expected=expected,actual=actual,type=kind,status=status,reason=reason)
    statuses={r['status'] for r in fields.values()}
    status=next(k for k in ('mismatch','unverifiable','match') if k in statuses)
    checks.append(dict(observationId=key,artifact=book,path=path,sha256=f['responseSha256'],sheet=sheet,
                       locator=o['locator'],lineageMatch=valid,fields=fields,status=status))
counts=Counter(r['status'] for r in checks)
print(counts,Counter((k,v['status']) for r in checks for k,v in r['fields'].items()))
write('observation-verification.json',checks)
write('discrepancy-report.json',dict(counts=counts,discrepancies=[r for r in checks if r['status']!='match']))
