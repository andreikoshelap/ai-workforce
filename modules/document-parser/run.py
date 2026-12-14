import os,sys,subprocess,hashlib,json,time
from pathlib import Path
import xml.etree.ElementTree as ET

module=Path(__file__).resolve().parent
subprocess.run([sys.executable,str(module/'check.py')],check=True)
suite=ET.parse(module/'target/surefire-reports/TEST-ParserTest.xml').getroot()
cp=suite.find(".//property[@name='java.class.path']").get('value')
java=Path(os.environ['JAVA_HOME'])/'bin/java.exe'
runs=[]
for name in sys.argv[1:]:
    cmd=[str(java),'-Xmx512m','-cp',cp,'Parser',name]
    start=time.monotonic()
    subprocess.run(cmd,timeout=120,check=True)
    elapsed=time.monotonic()-start
    hashes={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in Path(name).iterdir()}
    runs.append(dict(command=cmd,seconds=elapsed,exitCode=0,sha256=hashes))
    print(elapsed,hashes)
if len(runs)!=2 or runs[0]['sha256']!=runs[1]['sha256']:
    raise RuntimeError('reproducibility failed')
Path(sys.argv[1]).joinpath('reproducibility-report.json').write_text(json.dumps(dict(match=True,runs=runs),indent=2))

