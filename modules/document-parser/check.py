from pathlib import Path
import json, hashlib, stat
d='runs/japan-2026-001/10-deterministic-document-parsing'
p='runs/japan-2026-001/09-evidence-validation-i001'
root=Path.cwd().resolve()
def check(x):
 if not x: raise ValueError('failed check')
def safe(s):
 check(not Path(s).anchor and '\\' not in s and ':' not in s)
 f=root
 for part in s.split('/'):
  check(part not in ('','.','..'))
  f=f/part
  check(not f.lstat().st_file_attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT)
 check(f.resolve(strict=True)==f)
 return f
def read(s): return json.loads(safe(s).read_bytes())
results=[]
def verify(s,h):
 f=safe(s)
 actual=hashlib.sha256(f.read_bytes()).hexdigest()
 results.append(dict(path=s,expected=h,actual=actual))
 if actual!=h: print('MISMATCH',s,actual)
a=read(d+'/approval.json')
for n,k in [('execution-prompt.md','executionPrompt'),('input-bindings.json','inputBindings'),('parsing-policy.yaml','policy')]:
 verify(d+'/'+n,a[k+'Sha256'])
check(all(i['actual']==i['expected'] for i in results))
def group(s,base,n):
 m=read(s)
 check(m['pathBase']==base and len(m['files'])==n)
 seen=set()
 for i in m['files']:
  path=('' if base=='repository_root' else base+'/')+i['path']
  check(i['storageType']=='reference')
  verify(path,i['sha256'])
  seen.add(path)
 check(len(seen)==n)
 return seen
bound=group(d+'/input-bindings.json','repository_root',30)
prior=group(p+'/output-manifest.json',p,28)
check(bound==prior|{p+'/output-manifest.json',d+'/parsing-policy.yaml'})
m=read(p+'/sources/manifest.json')
check(m['pathBase']=='repository_root' and len(m['files'])==3 and {i['artifactId'] for i in m['files']}=={'L1','L2','L3'})
for i in m['files']:
 s=i['path']
 check(s==p+'/sources/'+i['artifactId']+'.bin' and s in prior and safe(s).stat().st_size==i['bytes']<=20000000)
 verify(s,i['responseSha256'])
check(all(i['actual']==i['expected'] for i in results))
if Path('modules').exists(): safe('modules')
if Path(__file__).resolve().parent != safe("modules/document-parser"):
 raise ValueError("unexpected module location")
print(len(results), "digest comparisons passed")
