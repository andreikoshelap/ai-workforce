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
import io,openpyxl,os
assert __debug__
for x in j(d/'inputs/manifest.json')['files']:assert h(Path(x['path']))==x['sha256']
e=j(v/'validated-evidence.json');lin=j(v/'evidence-lineage.json');cov=j(v/'coverage-report.json')
prior=j(v/'evidence-gap-report.json')
assert prior['validatedEvidenceSha256']==h(v/'validated-evidence.json')
src={x['sourceId']:x for x in j(d/'merged-candidate-register.json')['sources']}
links=j(d/'linked-artifact-ledger.json')['links']
def ref(s,f,url,loc):
 return dict(sourceId=s,path=f.as_posix(),sha256=h(f),url=url,locator=loc,artifactKind='original_document')
def root(n,loc):
 s='S'+str(n)
 return ref(s,p/src[s]['retrievedArtifactRef'],src[s]['url'],loc)
methods=[
('HTML L1454, L1 sheet 1 rows 10–15,37–39','Basic national row of regional Q3 series. The catalogue metadata corrects the discovery description. Ages 15–19 and 65+ cross boundaries. Self-employed, family and employee rows exist. S24 is a narrower Q3 population.'),
('HTML L1511, L2 sheet 1 rows 12–16,23–33','October national basic I-2. Total 6900 万人 repeats O1/S44 and S2. Age components include 18–19 and 70+. Status rows include self-employed, family workers and employees. No independent replication.'),
('PDF pp60,72,80 (printed 501,513,521), Q105','Single answer. Count one sequence for a purpose as one use. GenAI only, previous December, no separate once-weekly option or age cross-tab in the marginal. Eligibility routing and item weighting not verified.'),
('PDF pp1–2 Tables 1–3','March 31 erratum corrects March 3 basic sampling errors. For 2025 annual employed persons 6828 万人, corrected SE 7 万人, relative SE 0.1%, matching S50 Table 3. No transfer to 2026 cells.'),
('PDF pp1–2,4 Tables 3–5','Stratified two-stage census districts and dwellings, roughly 2900 districts monthly and 40000 households, rotating sample with overlap. Ratio estimation. Detailed tabulation exclusions differ. Tables concern 2025. Exact file revision date unverified.'),
('PDF pp1–2,10–11','Nationwide ages 15+, INTAGE internet panel. LFS-based quotas by sex, age, work, region and education with underallocation in selected groups. Continuing 41955 (78.2%), new 8954 (53.3%), returning 4985 (14.3%). 55894 valid, 18 overseas exclusions noted. Weight-back patterns vary by work status and age. Appendix Q1 N=55912 differs from valid total. Do not equate weighted bases to raw returns or assume independent waves.')]
for n,(loc,reason) in enumerate(methods,46):
 s='S'+str(n);x=src[s];jp=n in (48,51)
 e['sourceAssessments'].append(dict(sourceId=s,decision='restricted',reasons=[reason],surveyDesign=dict(publisher=x['publisher'],artifact=root(n,loc),publicationOrUpdateDate={46:'2026-10-30',47:'2026-12-01',49:'2026-03-31'}.get(n),cutoffEligibility='verified' if n in (46,47,49) else 'unknown, context only',referencePeriod=['2026-Q3','2026-10','2025-12','2025','2025','2025'][n-46],fieldworkPeriod='2026-01-05/2026-01-30' if jp else None,designSourceIds=['S51'] if jp else ['S49','S50'],limitations='No verified target cell variance, effective n or complete residency and remote-work criteria. Response rates unknown unless specified.'),independenceGroup='JPSED-2026' if jp else 'LFS-Oct' if n==47 else 'LFS-Q3-S17-S24' if n==46 else 'LFS-method'))
g1,g2,g3=e['coverageGaps']
g1['sourceIds']+=['S46','S47','S49','S50'];g2['sourceIds']+=['S48','S51']
g1['reason']='October I-2 supplies separate 18–19 and 70+ and intervening components. No aggregation authorized. Resident and remote scope, qualifying family definition, revision status and 2026 cell precision remain unverified.'
g2['reason']='Q105 measures December 2025 work GenAI, with nonusers but no target age split or explicit once-weekly category. S32 Q6 is also GenAI. No verified 2026 all-model recurring work item with aligned age bases and precision.'
e['issues']=[x['reason'] for x in e['coverageGaps']]+['S17 linked I-3 (L3) is legacy binary XLS. No reliable cell decoder verified. No values used.']
e['status']='partial'
cov['scope']='D1 IDs identify published components only. No summation. D2 marginals remain unallocated. D3 unchanged.'
for cell in cov['cells']:
 if cell['required']:cell['reason']=(g1 if cell['datasetId']=='D1' else g2)['reason']
def add(g,s,refs,**kw):
 oid='O'+str(len(lin)+1)
 obs=dict.fromkeys(e['observations'][0])
 obs.update(observationId=oid,sourceId=s,datasetId=g['datasetId'],url=refs[0]['url'],locator=refs[0]['locator'],permittedUses=['Restricted contextual comparison only'],**kw)
 e['observations'].append(obs);lin[oid]=refs;g['observationIds'].append(oid)
 return oid
for idx,rows,cols in [(0,[15],[15,17,31]),(1,[16,24,29,31],[15,20,21,25,26,28,29,31,32,34,35,37,38])]:
 l=links[idx];f=Path(l['path']);assert h(f)==l['responseSha256']
 w=openpyxl.load_workbook(io.BytesIO(f.read_bytes()),read_only=True,data_only=True,keep_links=False)
 sh=w['1'];s=l['rootSourceId']
 cells=list(sh.rows)
 for r in rows:
  for col in cols:
   c=cells[r-1][col-1];age=cells[9+2*idx][col-1].value;label=cells[r-1][12].value
   unit=cells[10+2*idx][col-1].value
   assert unit=='万人' and type(c.value)==int
   en={15:'Employed',16:'Employed',24:'Self-employed',29:'Family workers',31:'Employees'}[r]
   loc=f"Sheet 1!{c.coordinate}, label M{r}, age row {10+2*idx}, unit row {11+2*idx}"
   refs=[ref(s,f,l['resolvedTargetUrl'],loc),root(46+idx,l['locator']),root(50,'pp1–2 survey design')]
   oid=add(g1,s,refs,population='Japan national LFS, both sexes',denominatorDefinition='Population in published age stratum',numeratorDefinition=en,dimensions=dict(age=age,originalLabel=label,translatedLabel=en),referencePeriod=['2026-Q3','2026-10'][idx],value=c.value,unit=unit,weighted=True,classification='direct' if idx and r==16 and col==38 else 'proxy',limitations=['Survey estimate in ten thousands, not a sample count. Overlapping totals and classes. '+g1['reason']])
   if idx and r==16 and col!=15:
    band=next(k for k,lim in enumerate([25,28,31,34,37,38]) if col<=lim)
    cell=next(x for x in cov['cells'] if x['datasetId']=='D1' and x['ageGroup']==g1['affectedAgeGroups'][band])
    cell['status']='restricted';cell['observationIds'].append(oid)
 w.close()
for k,(ja,en,val) in enumerate(zip(['１日に３回以上利用していた','１日に１,２回程度利用していた','週に数回利用していた','月に数回利用していた','ほとんど利用していなかった','まったく利用していなかった'],['At least three times daily','About once or twice daily','Several times a week','Several times a month','Hardly ever','Never'],[4.9,4.0,7.9,6.9,11.6,64.7]),1):
 add(g2,'S48',[root(48,f'PDF p80 left Q105 option {k}, p72 unit, p60 wording'),root(51,'pp1–2,10 fieldwork and design')],originalQuestion='あなたは、昨年12月についていた仕事において、生成AIをどのくらいの頻度で利用していましたか。',translatedQuestion='How frequently did you use generative AI in your job last December?',population='Japan JPSED 2026, survey ages 15+',denominatorDefinition='Q105 published base N=35,044 including never users, raw subgroup count unverified',numeratorDefinition=en,dimensions=dict(age=None,originalLabel=ja,translatedLabel=en),referencePeriod='2025-12',fieldworkPeriod='2026-01-05/2026-01-30',frequency=en,aiScope='GenAI',value=val,unit='%',classification='proxy',limitations=[g2['reason'],'Publication cutoff, routing, item weights and variance unverified. No conversion.'])
dump('validated-evidence.json',e);dump('coverage-report.json',cov);dump('evidence-lineage.json',lin)
ages=['18-29','30-39','40-49','50-59','60-69','70+']
orig=j(v/'validated-evidence.json')
assert orig['sourceAssessments']==e['sourceAssessments'][:24] and orig['observations']==e['observations'][:41]
assert j(v/'evidence-lineage.json').items()<=lin.items() and g3==orig['coverageGaps'][2]
assert len(src)==len(e['sourceAssessments'])==30 and {x['sourceId'] for x in e['sourceAssessments']}==set(src)
assert len(lin)==len(e['observations'])==102 and set(lin)=={x['observationId'] for x in e['observations']}
for oid,refs in lin.items():
 for x in refs:
  f=Path(os.path.normpath(v/x['path'])) if int(oid[1:])<=41 else Path(x['path'])
  assert h(f)==x['sha256'] and x['sourceId'] in src and x['url'] and x['locator']
assert len(cov['cells'])==18 and {(x['datasetId'],x['ageGroup']) for x in cov['cells']}=={(ds,age) for ds in ['D1','D2','D3'] for age in ages}
for x in cov['cells']:assert x['required']==(x['datasetId']!='D3') and set(x['observationIds'])<=lin.keys()
assert [x['gapId'] for x in e['coverageGaps']]==['G001','G002','G003']
for g in e['coverageGaps']:
 assert set(g)==set(g3) and g['affectedAgeGroups']==ages and g['datasetId'] in ['D1','D2','D3']
 assert g['gapType'] in ['missing_data','incompatible_age','incompatible_metric'] and g['priority'] in ['high','low'] and g['resolutionStatus']=='open' and g['reason']
 assert set(g['sourceIds'])<=src.keys() and set(g['observationIds'])<=lin.keys()
 assert set(g['requiredEvidence'])=={'population','frequency','usageContext','description'}
assert len({r['requestId'] for r in e['rediscoveryRequests']})==len(e['rediscoveryRequests'])==3
for r in e['rediscoveryRequests']:
 assert r['requestedEvidence'] and r['gapIds'] and set(r['gapIds'])<={'G001','G002','G003'}
 for t in r['suggestedSearchQueries']:assert t['query'] and t['language'] in ['ja','en']
report=dict(contractVersion='1.1',researchId=e['researchId'],runId='japan-2026-001',experimentId='008',iteration='001',validationStatus=e['status'],status=e['status'],validatedEvidenceSha256=h(d/'validated-evidence.json'),priorGapReportSha256=h(v/'evidence-gap-report.json'),rediscoveryAuthorized=False,coverageGaps=e['coverageGaps'],rediscoveryRequests=e['rediscoveryRequests'])
dump('evidence-gap-report.json',report)
facets=[dict(age='L2 T16, U16 and Y16 isolate published components for younger adults. AL16 directly reports 70+. No harmonization.',status='L2 rows 24,29,31 include self-employed, family and employees. Qualifying unpaid and remote scope uncertain.',period='October monthly and Q3 quarterly differ. O1 duplicates O45. O2 excludes executives. L3 unreadable.',precision='S49 and S50 describe 2025 errors only. 2026 cell precision and final revisions unverified.'),dict(context='S48 Q105 explicitly combines work and frequency including never users.',metric='GenAI only. Several times weekly does not isolate a once-weekly threshold. Daily categories remain separate.',period='2025-12 recall fails 2026 target. Publication cutoff unknown.',design='S51 panel returners prevent independence assumptions. No age cross-tab, effective bases, item weights or precision verified. O21–O23 do not resolve all-model coverage.')]
dump('gap-transition-report.json',dict(deferred=['G003'],transitions=[dict(gapId=g['gapId'],previous='open',current='open',observationIds=g['observationIds'],sourceIds=g['sourceIds'],facets=t) for g,t in zip([g1,g2],facets)]))
assert all(j(d/'evidence-gap-report.json')[k]==j(d/'validated-evidence.json')[k] for k in ['coverageGaps','rediscoveryRequests'])
dump('validation-results.json',dict(localChecks='passed',formalSchemaValidation=False,preservedAssessments=24,preservedObservations=41,verifiedLineage=102,coverageCells=18,exactGapProjection=True,unchangedDeferredGap=True))

