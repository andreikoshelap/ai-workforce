from pathlib import Path
import json,hashlib,re
d=Path(__file__).parent
def read(p):return json.loads((d/p).read_bytes())
def sha(p):return hashlib.sha256((d/p).read_bytes()).hexdigest()
def ids(rows,key,pattern):
 a=[r[key] for r in rows]
 assert len(set(a))==len(a) and all(re.fullmatch(pattern,i) for i in a)
 return set(a)
def refs(a,b):assert isinstance(a,list) and set(a)<=b and len(set(a))==len(a)
assert __debug__
u=Path('../06-source-discovery')
p=read(u/'inputs/research-plan.json')
ages=p['dimensions']['ageGroups']
v=read('validated-evidence.json')
assert v['researchId']==p['researchId'] and v['status']=='partial'
s=ids(v['sourceAssessments'],'sourceId','S[0-9]+')
assert len(s)==24 and s==ids(read(u/'discovered-sources.json')['sources'],'sourceId','S[0-9]+')
for a in v['sourceAssessments']:assert a['decision'] in ('restricted','unverifiable','rejected','accepted') and a['reasons']
o=ids(v['observations'],'observationId','O[0-9]+')
ds={r['id'] for r in p['requiredDatasets']}
lin=read('evidence-lineage.json')
assert set(lin)==o
for a in v['observations']:
 assert a['sourceId'] in s and a['datasetId'] in ds and a['classification'] in ('proxy','incompatible','direct','unverifiable')
 assert lin[a['observationId']]
 for b in lin[a['observationId']]:
  assert b['sha256']==sha(b['path']) and b['artifactKind'] in ('original_document','publisher_excerpt')
  assert all(b[k]==a[k] for k in ('url','sourceId','locator'))
  if b['artifactKind']=='publisher_excerpt':assert b['url'] in read(b['path'])
  else:assert any(r['path']==b['path'] and r['url']==b['url'] and r['httpStatus']==200 for r in read('sources/manifest.json')['files'])
rows=read('coverage-report.json')['cells']
assert len(rows)==18 and {(a['datasetId'],a['ageGroup']) for a in rows}=={(k,l) for k in ds for l in ages}
for a in rows:
 refs(a['observationIds'],o)
 assert a['required']==(a['datasetId']!='D3') and a['reason'] and a['status'] in ('restricted','missing','unresolved')
g=v['coverageGaps']
q=v['rediscoveryRequests']
gs=ids(g,'gapId','G[0-9]{3}')
ids(q,'requestId','Q[0-9]{3}')
assert g and q
for a in g:
 assert a['datasetId'] in ds and a['resolutionStatus']=='open' and a['priority'] in ('high','medium','low')
 assert a['gapType'] in 'missing_data incompatible_population incompatible_age incompatible_metric missing_methodology missing_uncertainty unresolved_overlap access_failure temporal_mismatch other'.split()
 assert isinstance(a['reason'],str) and a['reason'].strip()
 for k in ('population','frequency','usageContext','description'):assert isinstance(a['requiredEvidence'][k],(str,type(None)))
 refs(a['affectedAgeGroups'],set(ages))
 refs(a['sourceIds'],s)
 refs(a['observationIds'],o)
for a in q:
 refs(a['gapIds'],gs)
 assert a['gapIds'] and isinstance(a['requestedEvidence'],str) and a['requestedEvidence'].strip() and isinstance(a['suggestedSearchQueries'],list)
 for b in a['suggestedSearchQueries']:assert b['language'] in ('ja','en') and isinstance(b['query'],str) and b['query'].strip()
report=dict(contractVersion='1.0',researchId=v['researchId'],runId='japan-2026-001',experimentId='006',validationStatus=v['status'],validatedEvidenceSha256=sha('validated-evidence.json'),coverageGaps=g,rediscoveryRequests=q,rediscoveryAuthorized=False)
out=d/'evidence-gap-report.json'
data=(json.dumps(report,ensure_ascii=False,indent=2)+chr(10)).encode()
if out.exists():assert out.read_bytes()==data
else:
 with out.open('xb') as f:f.write(data)
print('Contract checks passed')
