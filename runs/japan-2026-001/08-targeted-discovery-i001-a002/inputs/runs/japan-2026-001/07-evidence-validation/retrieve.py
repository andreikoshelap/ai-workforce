import http.client,json,hashlib,datetime
from urllib.parse import urlsplit
from pathlib import Path
d=Path(__file__).parent
u=d/'../06-source-discovery'
def read(p):return json.loads(p.read_bytes())
for r in read(d/'inputs/manifest.json')['files']:
 assert hashlib.sha256((d/r['snapshotPath']).read_bytes()).hexdigest()==r['sha256']
c={r['sourceId']:r for r in read(u/'discovered-sources.json')['sources']}
tasks={'S17':'Q3 age by class metadata','S12':'worker frequency tables','S13':'date and worker base','S39':'frequency instrument','S32':'section 4 frequency by age','S24':'quarterly employed ages','S2':'October age detail only','S15':'weekly by age and weighting','S11':'wave 5 work frequency','S16':'wave 4 work frequency'}
(d/'sources').mkdir()
log=(d/'tool-log.jsonl').open('x',encoding='utf8')
files=[]
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
def record(**kw):
 print(json.dumps(dict(**base,**kw,timestamp=now())),file=log,flush=True)
for n,(i,q) in enumerate(tasks.items(),1):
 assert n<=60
 url=c[i]['url']
 a=urlsplit(url)
 assert a.scheme=='https'
 target=a.path+('?'+a.query if a.query else '')
 base=dict(round=2,operationId='R'+str(n),counter=n,sourceId=i,request=url,method='GET',target=target,question=q)
 con=http.client.HTTPSConnection(a.hostname,timeout=12)
 record(outcome='started',artifact=None,error=None)
 try:
  con.request('GET',target)
  res=con.getresponse()
  b=res.read()
 except Exception as e:
  record(outcome='failed',artifact=None,error=repr(e))
  print(i,repr(e),flush=True)
  continue
 finally:con.close()
 path='sources/'+i+'.bin'
 with (d/path).open('xb') as f:f.write(b)
 files.append(dict(sourceId=i,path=path,url=url,finalUrl=url.split('#')[0],locator='entire response body',timestamp=now(),sha256=hashlib.sha256(b).hexdigest(),artifactKind='original_document' if res.status==200 else 'http_error',httpStatus=res.status,contentType=res.getheader('Content-Type'),location=res.getheader('Location')))
 record(outcome='received',artifact=path,error=None if res.status==200 else str(res.status),status=res.status)
 print(i,res.status,len(b),b[:20],flush=True)
with (d/'sources/manifest.json').open('x') as f:json.dump(dict(files=files),f,indent=2)
