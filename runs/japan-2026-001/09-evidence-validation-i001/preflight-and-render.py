from pathlib import Path
import json,hashlib,sys
run='runs/japan-2026-001/'
p=Path(run+'08-targeted-discovery-i001-a002')
d=Path(run+'09-evidence-validation-i001')
j=lambda f:json.loads(f.read_bytes())
h=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
i=p/'inputs'; v=i/run/'07-evidence-validation'; a=i/p
q=i/run/'06-source-discovery'
def dump(name,obj):
 with (d/name).open('x',encoding='utf8',newline='\n') as f:json.dump(obj,f,ensure_ascii=False,indent=2)
import os,stat,ssl,http.client,socket,ipaddress,bs4,openpyxl
errors=[]
def check(ok,*why):
 if not ok: errors.append(str(why))
def safe(f):
 assert not f.drive and not f.root and '..' not in f.parts and ':' not in str(f)
 for z in [*reversed(f.parents),f]:
  assert not z.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT,z
 assert f.resolve(strict=True)==Path.cwd()/f
def verify(f,x):
 safe(f);check(h(f)==x,str(f),x,h(f))
safe(d);safe(p)
c=j(d/'approval.json')
check(c['status']=='approved' and c['scope']=='Experiment 008 validation only; no subsequent stages' and h(d/'approval.json')=='78ed815fb15a06f0848a3f7f4a87474e33ed65d98afc2b35cd36f9cfb7f00eb8','reviewed approval')
for k,f in dict(bindings=d/'input-bindings.json',policy=d/'validation-policy.yaml',executionPrompt=d/'execution-prompt.md',contract=d/'iterative-gap-contract.md',priorOutputManifest=p/'output-manifest.json').items():verify(f,c[k+'Sha256'])
b=j(d/'input-bindings.json')['files']
for x in b:
 check(x['storageType']=='reference' and x['pathBase']=='repository_root',x);verify(Path(x['path']),x['sha256'])
B={x['path'] for x in b}
check(len(B)==len(b)==143,'bindings')
for root,dirs,files in os.walk(p):
 for n in dirs+files:safe(Path(root)/n)
o=j(p/'output-manifest.json');O={x['path'] for x in o['files']}
check(o['pathBase']=='attempt_002_stage' and len(o['files'])==len(O)==139 and O=={f.relative_to(p).as_posix() for f in p.rglob('*') if f.is_file() and f!=p/'output-manifest.json'},'outputs')
for x in o['files']:
 verify(p/x['path'],x['sha256']);check((p/x['path']).as_posix() in B,x)
s=j(i/'manifest.json')['files'];S={x['originalPath']:x['sha256'] for x in s}
check(len(S)==len(s)==101 and {x['snapshotPath'] for x in s}=={z for z in O if z.startswith('inputs/') and z!='inputs/manifest.json'},'snapshots')
for x in s:
 check(x['storageType']=='snapshot' and x['originalPathBase']=='repository_root' and x['snapshotPathBase']=='attempt_002_stage' and x['snapshotPath']=='inputs/'+x['originalPath'],x);verify(p/x['snapshotPath'],x['sha256'])
t=j(a/'targeted-discovery-approval.json');u=j(a/'prior-approval.json')
for y in [t,u]:
 check(y['status']=='approved',y['approvalId'])
 for k in ['bindings','executionPrompt']:check(S.get(y[k+'Path'])==y[k+'Sha256'],k,y['approvalId'])
check(t['supersedesApprovalId']==u['approvalId'],'approval chain')
for k,f in dict(policy=i/run/'targeted-discovery-policy.yaml',priorApproval=a/'prior-approval.json',reconciliationReport=a/'artifact-reconciliation-report.json').items():verify(f,t[k+'Sha256'])
T=j(a/'input-bindings.json')['inputs'];U=j(i/u['bindingsPath'])['inputs']
check(len(T)==98 and T.items()<=S.items(),'98 prior',T.items()-S.items())
r=j(a/'artifact-reconciliation-report.json')
verify(a/'prior-preflight-blocked.json',r['archiveHashes']['preflight-blocked.json'])
M=j(a/'path-reconciliation.json')['mappings'];F=j(v/'inputs/manifest.json')['files']
check(len(M)==len(F)==65 and len(r['changes'])==5,'reconciliation')
for x in M:check(U.get(x['oldPath'])==x['sha256']==S.get(x['newPath']),x)
for x in F:check(os.path.normpath(run+'07-evidence-validation/'+x['snapshotPath']).replace(chr(92),'/')==x['originalPath'] and S.get(x['originalPath'])==x['sha256'],x)
for x in r['changes']:
 key=run+'07-evidence-validation/'+x['path'];check(U.get(key)==x['oldSha256'] and S.get(key)==x['newSha256'],key)
print(len(errors),errors[:3])
assert not errors and len(list(d.iterdir()))==5
assert (p/'output-manifest.json').as_posix() in B
for l in j(v/'evidence-lineage.json').values():
 for x in l:
  f=Path(os.path.normpath(v/x['path']))
  assert f.as_posix() in B
  verify(f,x['sha256'])
e=j(v/'validated-evidence.json')
assert len(e['sourceAssessments'])==24 and len(e['observations'])==41 and not errors
old=j(q/'discovered-sources.json');new=j(p/'targeted-discovered-sources.json')
assert [x['sourceId'] for x in new['sources']]==c['authorization']['candidate_ids']
assert len(set(x['sourceId'] for x in old['sources']+new['sources']))==len(old["sources"])+len(new["sources"])
(d/'inputs').mkdir();(d/'sources').mkdir()
dump('inputs/manifest.json',dict(files=b+[dict(path=f.as_posix(),storageType='reference',pathBase='repository_root',sha256=h(f)) for f in [d/'approval.json',d/'execution-prompt.md',d/'input-bindings.json']]))
dump('preflight.json',dict(status='passed',verifiedBindings=143,outputs=139,snapshots=101,priorBindings=98,mappings=65,changes=5,lineage=41,approvalScopeReviewed=True,tools=['PowerShell','Python '+sys.version,'Windows.Data.Pdf','BeautifulSoup','openpyxl','socket/ssl/http.client'],networkCalls=0))
dump('merged-candidate-register.json',dict(researchId=old['researchId'],sources=old['sources']+new['sources'],provenance=[dict(base=f.parent.as_posix(),register=f.as_posix(),sha256=h(f),ids=[x['sourceId'] for x in j(f)['sources']]) for f in [q/'discovered-sources.json',p/'targeted-discovered-sources.json']]))
s=(i/'prompts/03-evidence-validation.md').read_bytes()
for k,f in zip(['research_config','research_plan','discovered_sources'],[q/'inputs/research-config.yaml',q/'inputs/research-plan.json',d/'merged-candidate-register.json']):
 token=('{{'+k+'}}').encode();assert s.count(token)==1;s=s.replace(token,f.read_bytes())
with (d/'rendered-prompt.md').open('xb') as f:f.write(s)

