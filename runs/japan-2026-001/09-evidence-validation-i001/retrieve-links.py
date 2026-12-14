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
import ssl,http.client,socket,ipaddress,datetime
from bs4 import BeautifulSoup
from urllib.parse import urljoin
src={x['sourceId']:x for x in j(d/'merged-candidate-register.json')['sources']}
bound={x['path']:x['sha256'] for x in j(d/'input-bindings.json')['files']}
host='www.e-stat.go.jp'
ledger=[];bodies=[];used=0
with (d/'tool-log.jsonl').open('x',encoding='utf8') as log:
 def event(**kw):
  log.write(json.dumps(dict(time=datetime.datetime.now(datetime.timezone.utc).isoformat(),**kw))+'\n');log.flush()
 event(round=1,action='Retrospective local review: BeautifulSoup R1/R2 and S17, Windows.Data.Pdf R3 p60 R4-R6 p1, pdftotext attempted (annotation warnings, decoding issue). No HTTP.',outputs='See assessments and ledger')
 for idx,(root,f,line,target) in enumerate([('S46',p/'sources/R1.bin',1454,'/stat-search/file-download?statInfId=000040521673&fileKind=0'),('S47',p/'sources/R2.bin',1511,'/stat-search/file-download?statInfId=000040533437&fileKind=0'),('S17',v/'sources/S17.bin',1191,'/en/stat-search/file-download?statInfId=000040525537&fileKind=4')],1):
  assert h(f)==bound[f.as_posix()]
  page=BeautifulSoup(f.read_bytes().decode(),'html.parser')
  link,=[z for z in page.select('a[href]') if z.sourceline==line and z['href']==target]
  parent=src[root]['url'];url=urljoin(parent,target)
  assert url=='https://'+host+target and '00200531' in parent
  rec=dict(rootSourceId=root,parentArtifactId=f.stem,parentPath=f.as_posix(),parentSha256=h(f),parentUrl=parent,locator='HTML line '+str(line),href=target,resolvedTargetUrl=url,publisherVerification='Official e-Stat LFS 00200531 survey catalogue, internal export control within the same MIC survey table row, no third-party handoff',title=page.title.text,row=' '.join(link.find_parent('ul').stripped_strings),depth=1,round=2,artifactId='L'+str(idx),authorization='pending',httpOutcome=None,responseSha256=None)
  ledger.append(rec)
  conn=None
  try:
   ips=sorted(set(x[4][0] for x in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)))
   rec['dns']=ips
   for raw in ips:
    ip=ipaddress.ip_address(raw)
    if not ip.is_global or ip.is_multicast or ip.is_reserved or ip.is_link_local or ip.is_unspecified or (ip.version==6 and (ip not in ipaddress.ip_network('2000::/3') or ip.sixtofour or ip.teredo or raw.startswith(('2001:','3fff:')))) or raw.startswith(('192.0.0.','192.88.99.')):raise ValueError('unsafe DNS')
   addr=next(x for x in ips if ':' not in x)
   assert used<40
   rec['authorization']='approved';used+=1;event(round=2,reserved=used,url=url,ip=addr)
   conn=http.client.HTTPSConnection(host,timeout=12,context=ssl.create_default_context())
   sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM);sock.settimeout(12);sock.connect((addr,443))
   assert sock.getpeername()==(addr,443)
   conn.sock=conn._context.wrap_socket(sock,server_hostname=host)
   conn.request('GET',target,headers={'Accept-Encoding':'identity'})
   res=conn.getresponse();rec.update(httpOutcome=res.status,location=res.getheader('Location'),contentType=res.getheader('Content-Type'))
   data=res.read();file=d/'sources'/(rec['artifactId']+'.bin')
   with file.open('xb') as out:out.write(data)
   rec.update(responseSha256=h(file),path=file.as_posix(),bytes=len(data));bodies.append(rec)
  except Exception as err:
   rec['error']=repr(err)
   if rec['authorization']=='pending':rec['authorization']='denied'
  finally:
   if conn:conn.close()
  event(**rec);print(str(rec)[-360:])
dump('linked-artifact-ledger.json',dict(attempts=used,links=[x for x in ledger if x['authorization']=='approved'],denied=[x for x in ledger if x['authorization']=='denied']))
dump('sources/manifest.json',dict(pathBase='repository_root',files=bodies))

