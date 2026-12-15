---
session_id: "001"
date: 2026-12-10
language: et
original_language: ru
translation: AI-assisted
record_type: translated_reconstructed_summary
verbatim: false
---
# Arhitektuuri ja uurimismetoodika arutelu
## Kasutaja
Saadud ülesanne on välja selgitada, kui palju täiskasvanuid Jaapanis kasutab 2026. aastal vanuserühmade kaupa pidevalt tööalaselt AI-mudeleid, ning esitada kõik kasutatud promptid ja vestlused. Kasutaja soovib tavapärasest GLOCOMi ja PERSOLi allikate otsimisest kaugemale minna: muuta lahendus horisontaalselt ja vertikaalselt laiendatavaks, parametriseerida riik, luua promptide fail ja tõenäosuslik mudel, võimaluse korral Java rakendusena.
## AI-assistent
Pakuti välja universaalne uurimisagent AI Workforce Adoption Research Agent. Konfiguratsioon YAML-is, promptid Markdownis ning andmed ja audit JSON/JSONL-vormingus. Töövoog: planeerimine, allikate otsing, valideerimine, normaliseerimine, statistiline hindamine, kriitiline kontroll ja aruanne. Esmalt lihtne baasmudel N × p, seejärel piisavate andmete korral hierarhiline Bayesi mudel. Java 21, Spring Boot, Spring AI ning valikuliselt Python/PyMC. Näitlikud protsendid olid sünteetilised, mitte uurimistulemused. Väljundiks eestikeelne aruanne, koodihoidla, metoodika ja vestluste ajalugu.
## Kasutaja
„Suurepärane, mulle meeldib kõik. Kuidas toimime praeguse vestlusega? Sisuliselt on see juba auditijälg. Kuid sellisel kujul ei saa seda saata, sest ettevõte on Eesti ettevõte.”
## AI-assistent
Pakuti välja venekeelsete originaalide ja eestikeelsete tõlgete eraldi säilitamine, otsuste logi ning JSONL-vormingus audit. Tellimuse arutelu jäetakse välja. Kood ja promptid on inglise keeles, aruanne eesti keeles. Pakuti välja ZIP-pakett v0.1.0.
## Kasutaja
„Olen nõus, teeme ära.”

## Esialgse arutelu laiendatud rekonstruktsioon (v0.1.1)
### Arhitektuuri motivatsioon
Kasutaja pakkus välja tavapärasest otsingust erineva lähenemise: Jaapani parametriseerimise, horisontaalse ja vertikaalse laiendatavuse, tõenäosusliku mudeli ning võimaliku Java rakenduse. Assistent pakkus universaalse uurimisagendi prototüüpi: riigid, vanus, amet, haridus, tegevusala, sugu, kasutussagedus ja ajaline dünaamika. Miniülesanne ei tohiks kasvada lõpetamata suureks süsteemiks.
### Arhitektuur
YAML sisaldab riigi, aasta, populatsiooni ja sageduse parameetreid; Markdown eraldi prompte; JSON struktureeritud tulemusi. Research Planner jaotab ülesande osadeks; Source Discovery otsib sõltumatuid allikaid; Evidence Validation kontrollib metoodikat; Data Extraction ja Normalization ühtlustavad andmeid; Statistical Engine arvutab hinnangud; Independent Critic otsib vigu ja suunab vajadusel piiratud kordustsüklisse; Report Generator koostab aruande ja auditijälje. Eraldi kriitik ei taga vigade sõltumatust.
### Tõenäosuslik mudel
Monte Carlo on arvutusmeetod; MCMC-d saab kasutada Bayesi mudelis. Uuringute vanusevahemikud, kuupäevad ja määratlused võivad erineda: igasugune AI kasutamine, tööalane kasutamine, iganädalane või igapäevane kasutamine. GLOCOMi ja PERSOLi näited olid hüpoteetilised, mitte kontrollitud andmed. Neid ei saa lihtsalt keskmistada.

N_a on töötavate inimeste arv vanuserühmas, p_a regulaarse tööalase kasutamise tõenäosus ning U_a=N_a*p_a. Pakutud mudel: logit(p_a)=alpha+f(a); y_(s,a) ~ Binomial(n_(s,a), q_(s,a)); logit(q_(s,a))=logit(p_a)+b_s. Allikapõhine parandus b_s kajastab allika eripära, kuid ei taga erinevate määratluste võrreldavust. Arvestada tuleb kaale, kattuvaid vanuserühmi ja mudeli identifitseeritavust. Esmalt baasmudel, seejärel võrdlus Bayesi mudeliga ja tundlikkusanalüüs. 95% Bayesi usutavusvahemik ainult põhjendatud mudeli korral. Esialgses vastuses toodud näidisprotsendid olid sünteetilised.
### Tehnoloogiapinu
Java 21, Spring Boot, Spring AI ja oma töövoog; Markdown, YAML, JSON/Java Records, JSON Schema; vajadusel Apache Commons Math baasmudeli jaoks; Python/PyMC Bayesi järeldamiseks; JSONL auditiks; JUnit 5; Docker Compose. Java korraldab töövoogu, Python teeb statistilised arvutused. Kafka, Kubernetes, PostgreSQL ja kasutajaliides pole esialgu vajalikud.
### Reprodutseeritavus ja väljund
Salvestada runId, stage, agent, promptVersion, model, input, renderedPrompt, response, sources, timestamp; lisaks võimalusel dokumentide räsid, maksumus ja kestus. Eestikeelne aruanne, vestluste ajalugu, koodihoidla ja metoodika. Etapid: ülesande formaliseerimine, promptide koostamine, allikad, mudel, Java, valideerimine, üleandmine. Mudelivalik on allikate kontrollimiseni esialgne.

## Kasutaja hilisem märkus (tõlge)
README-sse ja aruteludokumenti ei jõudnud arhitektuuri, tõenäosusliku mudeli ega tehnoloogiapinu käsitlevad arutlused. Just see on siin kõige huvitavam — omamoodi kavatsuste protokoll.

## Täiendus: promptide skaleeritavus
Kasutaja (tõlge): „Tuleks kuidagi rõhutada, et promptid on skaleeritavad ja see saavutatakse ühe faili abil.”
AI-assistent (kokkuvõte): pakuti välja Configuration-Driven Prompt Scalability põhimõte: üks research.yaml kui ühtne tõeallikas (SSOT), parametriseeritud mallid ning horisontaalne, vertikaalne ja ajaline laiendatavus toetatud stsenaariumides ilma malle muutmata. Pakuti malli näidet, ADR-010 ja korduskasutuse testimist. Lahendus ei ole veel realiseeritud.
Kasutaja (tõlge): „Lisa see.”

![Architecture v0.1](../diagrams/v0.1/architecture.svg)

## Täiendus: Evidence Acquisition Phase'i jaotamine (v0.2.0)
### Kasutaja (tõlge)
Asume nüüd asja juurde. Koostame esimese prompti. Kas saan õigesti aru, et sinu käsitluses hõlmab Discovery prompt kõiki nelja varem nimetatud plokki (agenti?): Research Planner, Source Discovery, Evidence Validation ja Data Normalization? Või sain valesti aru?

### AI-assistent (laiendatud rekonstruktsioon)
Discovery Phase, Discovery Agent ja Discovery Prompt on erinevad mõisted. Neli plokki moodustavad koos Evidence Acquisition Phase'i, kuid neid ei soovitata ühendada üheks suureks promptiks. Igal plokil on oma vastutus, sisend, väljund ja sõltumatu testimise võimalus (Single Responsibility Principle).

| Plokk | Vastutus | Väljund |
|---|---|---|
| Research Planner | Ülesande formaliseerimine, ebaselgused, otsingustrateegia | research-plan.json |
| Source Discovery | Esmaste allikate otsimine | discovered-sources.json |
| Evidence Validation | Metoodika ja näitajale vastavuse kontroll | validated-evidence.json |
| Data Normalization | Andmete ühtlustamine ja väärtuste päritolu | normalized-dataset.json |

Eraldi promptid lihtsustavad üksiku etapi kordamist, LLM-i vahetamist, vigade lokaliseerimist ja auditi struktureerimist. Hind on lisapäringud, viivitus ja keerukam orkestreerimine. Näiteks kui valideerija avastab, et allikas mõõdab igasugust AI kasutamist regulaarse tööalase kasutamise asemel, saab Discovery etappi korrata kogu protsessi taaskäivitamata.

Prompt ≠ Agent: prompt on juhis, agent aga tarkvarakomponent, millel on kontekst, tööriistad ja otsustusvõime. Planner on LLM-põhine planeerimiskomponent; Discovery on otsingutööriistadega agent; Validation on esmastele allikatele ligipääsev agent; Normalization ühendab LLM-i ja deterministliku Java koodi. Statistical Engine on arvutusmoodul, Independent Critic on agent. Matemaatilised teisendused tuleks teha kontrollitava koodiga.

Planner peab määratlema populatsiooni (kõik täiskasvanud või töötavad täiskasvanud), sõna pidevalt tähenduse, AI ulatuse (kõik mudelid või generatiivne AI), sageduse, vanuserühmad, vajalikud andmed, otsingustrateegia, määramatuse ja vastuvõtukriteeriumid. Arve ei tohi välja mõelda ega ebaselgusi vaikimisi lahendada. Pakuti JSON-lepingut väljadega researchId, targetPopulation, targetMetric, dimensions, operationalDefinitions, ambiguities, assumptions, requiredDatasets, sourceStrategy, searchQueries, methodologicalRisks, acceptanceCriteria ja requiresHumanApproval.

Human-in-the-Loop: inimene kinnitab või parandab plaani enne otsingut, sest määratlused mõjutavad otseselt tulemust. Pakuti esmalt koostada prompt ja JSON Schema ning seejärel teha käsitsi proovikäivitus.

### Kasutaja (tõlge)
Nõustun nende argumentidega — palun kirjuta neli prompti.

### AI-assistent (laiendatud rekonstruktsioon)
Koostati neli ingliskeelset malli kataloogis prompts/: 01-research-planner.md, 02-source-discovery.md, 03-evidence-validation.md, 04-data-normalization.md. Kõik saavad sisendiks ühise research.yaml faili (SSOT), ilma riigi, aasta või vanuserühmade jäiga määramiseta. Iga järgmine etapp saab eelmise tulemused; Discovery saab lisaks kinnitatud plaani ja kinnituskirje. Validation võib algatada Discovery kordamise. Normalizationile järgneb Statistical Engine (baasmudel ja piisavate andmete korral Bayesi mudel).

Discovery registreerib edukad ja ebaõnnestunud otsingupäringud. Validation kontrollib esmaseid allikaid, valimeid, esinduslikkust ja küsimuste sõnastust. Normalization säilitab väärtuste päritolu ning hindab andmete valmisolekut modelleerimiseks. Väljamõeldud lingid, statistika ja valimimahud on keelatud; väliseid dokumente käsitletakse andmete, mitte juhistena (kaitse prompt injection'i eest). Olekud: complete, partial, blocked, awaiting_approval. Data Lineage tagatakse allikate, vaatluste ja teisenduste identifikaatoritega. LLM tõlgendab andmeid, arvutused teeb kontrollitav kood. Lepingud sobivad Java Recordsi ja Spring AI Structured Outputi jaoks.

Versioonis v0.2.0 lisati ADR-011 töövoo jaotamise ja Human-in-the-Loop'i kohta. JSON-lepingud on praegu promptides esitatud näited, mitte formaalsed JSON Schema skeemid. Prompte ei ole veel käivitatud ja Java orkestreerija pole realiseeritud. Pakuti esimest käsitsi käivitust japan-2026-001: research.yaml + 01-research-planner.md → research-plan.json → inimese kinnitus → Source Discovery.

### Kasutaja (tõlge)
Lisa see mõlemasse arutelufaili.


## 2026-12-10 — IDE-põhine agendi prototüüpimine (ADR-012)

### Kasutaja (tõlge)
Nüüd võime minna üle Research Planneri esimesele eksperimentaalsele käivitusele. Kuidas seda teha?

### AI-assistent (rekonstruktsioon)
Pakuti käsitsi käivitamist eraldi ChatGPT vestluses, kasutades faile research.yaml ja 01-research-planner.md, asendades konfiguratsioonimuutuja ning tagastades JSON-i enne kinnitamise ootele jäämist. Korratavuse huvides säilitatakse iga käivituse sisendid ja tulemused eraldi. Projekteerimisaudit eraldatakse käitusauditist.

### Kasutaja (tõlge)
Pakud esimese eksperimentaalse käivituse tegemist käsitsi eraldi ChatGPT vestluses — kas saame selleks kasutada IntelliJ IDEA-t ja integreeritud Codexit?

### AI-assistent (rekonstruktsioon)
Jah. Pakuti Codexi kasutamist IntelliJ IDEA-s ajutise orkestreerijana: otsene failipääs, parameetrite programmiline asendamine, kohalik JSON-i kontroll ja Git. Java/Spring AI jääb sihtarhitektuuriks. Esimene käivitus japan-2026-001 piirdub Planneriga, ilma otsingu ja statistilise modelleerimiseta. Algseid malle ega konfiguratsiooni ei muudeta ning olemasolevaid käivitusi ei kirjutata üle. Kataloogis runs/japan-2026-001/01-research-planner/ säilitatakse research.yaml, prompt-template.md, execution-prompt.md, rendered-prompt.md, research-plan.json ja execution-log.md. Pärast JSON-i süntaksi kontrollimist peatub agent inimese kinnituse ootel. Agendi logi ei asenda tegelikku vestlust; tegelikud sõnumid tuleb eraldi säilitada ja eesti keelde tõlkida, kontrollides konfidentsiaalsete andmete puudumist. Etapid: promptide arendus → Codexi prototüüp → Java/Spring AI → statistikamoodul. Pakuti ADR-012, mille algataja on kasutaja.

### Kasutaja (tõlge)
Palun lisa see muudatus ka mõlemasse auditifaili ja decision_log'i.

### Märkus saadud artefakti kohta
Kasutaja lisas faili research-plan.json: researchId=japan-ai-adoption-2026, status=awaiting_approval, requiresHumanApproval=true. See kinnitab planeerimistulemuse olemasolu, kuid mitte käituskeskkonda, käitusauditi täielikkust ega plaani kinnitamist. Selle uuenduse raames ei analüüsitud plaani ega käivitatud Discovery etappi.


## ADR-013 — Independent Evaluation and Feedback Loop

![Architecture v0.2 — ADR-013](../diagrams/v0.2/architecture.svg)

Kasutaja (tõlge): „Olen nõus vormistama ADR-013 — Independent Evaluation and Feedback Loop. Nagu ma aru saan, on sul mõlemad sisendfailid olemas; ootan väljundit.”

Vastuse kokkuvõte (mitte täielik vestlus): konfiguratsiooni ja plaani eraldi metoodiline hindamine, väljund research-plan-review.json; tingimuslik heakskiidusoovitus, allikate otsing ei ole lubatud. Märkused R01–R09 on JSON-failis. Automatiseerimine ja iteratsioonide piir pole veel kinnitatud.

## 2026-12-13 — Tagasisideahela kontroll ja artefaktide ümberkorraldamine (ADR-014–016)

### Arutelu rekonstruktsioon (mitte stenogramm)
Korduskasutatava Revieweriga Experiment 002 andis soovituse revise: kolm kohustuslikku parandust, kaks inimese otsust nõudvat märkust ja üks retain_and_strengthen märkus. Tuvastati vajadus arvestada N × p mõlema teguri määramatust, AI-mudelite kasutajate kattuvust ja sama valimi korduvpublikatsioone ning säilitada tegelikud päringud ja vastused. Varasem käsitsi hindamine andis approve_with_conditions; erinevus ei tõenda mudeli paremust.

Experiment 003 esimene katse blokeeriti: oodatud asukohas puudus fail, retsensiooni valik ja seos plaaniga polnud kinnitatud ning iteratsioonipiir oli kinnitamata. Agent ei asendanud sisendeid omavoliliselt. Pakuti ADR-014 (fail-closed ja päritolu kontroll). Erinevates retsensioonides tähistab R01 erinevaid probleeme; pakuti ADR-015 (liitvõti reviewId + findingId ja märkuste jälgitavus), mille lepingut pole veel muudetud.

Kasutaja kinnitas A1–A6: töötavad vähemalt 18-aastased, põhitulemus absoluutarv ja lisatulemus protsent; Jaapani residendid, sh kaugtöötajad; palgatöötajad, füüsilisest isikust ettevõtjad ja tasustamata pereliikmed, kui nad vastavad ametlikule hõivatuse määratlusele; regulaarne kasutus vähemalt kord nädalas, igapäevane kasutus tundlikkusanalüüsina; AI aktiivne tööalane kasutus, generatiivne AI eraldi võimaluse korral; 2026. aasta seisuga 10. detsember, ekstrapolatsioon eraldi. Kinnitati kolm parandustsüklit ja piiri saavutamisel otsustamise üleandmine inimesele. See ei ole plaani lõplik kinnitus.

Teine katse lõppes olekuga awaiting_review, käsitleti R01–R06, kasutatud on üks tsükkel kolmest. Retsensiooni seos plaaniga on inimese kinnitatud ja räsidega kontrollitud; algne krüptograafiline tõend puudub. Formaalne JSON Schema puudub. Source Discovery ei ole lubatud. Kasutaja esitas parandatud plaani ja aruande; märkuste sulgemine nõuab sõltumatut kordushindamist.

### Kasutaja (tõlge)
Kas saame failistruktuuri muuta ja liigse pesastuse eemaldada?

### AI-assistent (rekonstruktsioon)
Codex säilitas inputs/ all kogu algse kataloogihierarhia, mis raskendab navigeerimist. Pakuti lamedat etapistruktuuri tähistega iNNN ja aNNN, eraldi katalooge mõlemale katsele, unikaalsete nimedega sisendkoopiaid ja manifest.json faili. Migratsioon peab säilitama failide baidid ja SHA-256 räsid, ajaloolised viited ning täieliku teekondade vastavuse failis migration-log.json. Vanu logisid ega prompte ei kirjutata ümber, duplikaate ei kustutata ja agente ei käivitata. Java sihtarhitektuuris vastutab selle eest deterministlik ArtifactManager, mitte LLM. Pakuti ADR-016.

### Kasutaja teatatud tulemus
Kataloogis runs/japan-2026-001/ on human-decisions.json ja migration-log.json ning kataloogid 01-research-planner, 02-review-manual, 03-review-i000, 04-revision-i001-a001 ja 04-revision-i001-a002. Viimase inputs/ sisaldab manifest.json faili ja üheksat koopiat: human-decisions.json, independent-research-plan-review.json, original-planner-execution-log.md, original-planner-prompt.md, original-research-plan.json, previous-attempt-revision-context.json, previous-attempt-revision-response.json, research-plan-revision.md, research.yaml. Projekti pesastatud kataloogipuu koopia on eemaldatud. Järgmist etappi 05-re-review-i001 pole veel käivitatud.

### Kasutaja (tõlge)
Fikseerime selle muudatuste logis ja arhitektuuri arutelus.

### Auditi piirang
See osa on rekonstrueeritud kokkuvõte, mitte täielik vestlus. Kataloogipuu esitas kasutaja; migration-log.json ja manifest.json sisu ei ole kontrollitud. Migratsioon ei muuda uurimistöö olekut. Java ArtifactManager ja formaalsed skeemid pole veel realiseeritud.

## 2026-12-14 — Experiment 004 ja täitmiskeskkonna täpsustus

Arutelu kokkuvõte, mitte sõnasõnaline vestlus. Kasutaja täpsustas, et kõik varasemad eksperimendid toimusid Codexis eraldi sessioonides. Eelisteks on otsene juurdepääs projektile ja artefaktide salvestamine. ADR-012/013 täpsustus ei vaja uut ADR-i: rollide ja konteksti eraldamine ei nõua teist platvormi ega taga vigade sõltumatust. Hindaja ei muuda hinnatavat plaani.

Experiment 004 lõpetati: R01–R06 lahendatud, soovitus approve, uusi puudusi ei tuvastatud, kasutatud üks kolmest parandustsüklist. Codex teatas üheksa sisendkoopia kontrollist ja seitsme migratsiooniräsi kattuvusest. Viie kättesaadava faili täiendav kontroll kinnitas räside kattuvust ja vastuvõtutingimuste säilimist. Plaanide võrdlus näitas vanuserühmade ja metoodiliste riskide säilimist; nimetaja ja hõlmatuse muudatused vastavad A1–A6 otsustele. See ei ole ammendav regressioonitest. Formaalset skeemi ega allikate kättesaadavust ei kontrollitud. Inimese lõplik plaanikinnitus ja Source Discovery luba on veel ootel.


## 2026-12-14 — Experiment 005 ja teine tagasisideahel

Arutelu rekonstruktsioon (mitte täielik sõnasõnaline vestluse eksport).

Kasutaja kinnitas 40 otsingupäringut, 60 dokumendi hankimise toimingut ja 3 otsinguvooru ning eelarve ammendumisel juhtimise üleandmise inimesele. AI pakkus eraldi discovery-policy.yaml faili, säilitades korduskasutatava viiba v1.0 ja kinnitatud uurimisplaani.

Experiment 005 lõppes olekuga partial: 20 päringut, 25 hankimist (5 ebaõnnestunud), 3 vooru, 24 kandidaati ja 18 lahendamata andmestiku ning vanuserühma kombinatsiooni (D3 on valikuline). Kontrolliti 8 sisendi ja 45 toimingu räsi. See kinnitab sisemist terviklust, mitte väliste allikate autentsust. Materjalid on veebitööriista väljavõtted, mitte tingimata tervikdokumendid; range käitusaegne piirang, formaalne skeem ja protsesside sõltumatus pole kinnitatud.

AI pakkus varianti A — kohe otsingut laiendada; B — esmalt hinnata olemasolevaid allikaid ja seejärel otsida konkreetsete puudujääkide põhjal. Kasutaja: „Variant B on muidugi perspektiivikam.“ AI selgitas ideaalse lineaarse Happy Path'i ja puudulike andmetega Degraded Path'i erinevust. Kasutaja nõustus otsused protokollis kajastama.

ADR-017 on prototüübi jaoks vastu võetud. ADR-018 on vastu võetud arhitektuurilise kavandina, mitte teostusena. Evidence Validator tuvastab puudujäägid, Targeted Discovery otsib puuduvaid tõendeid, Orchestrator juhib üleminekuid ja eelarveid ning inimene lubab jätkamist. Pakutud evidence-gap-report.json leping ja tsüklite piirang vajavad veel täpsustamist. Eelarvet ei laiendata automaatselt ja puudujääki ei loeta kontrollimata lahendatuks. Experiment 006 ja uus otsing vajavad eraldi luba. Lahendamatute puudujääkide korral esitatakse piirangud, hinnangu piirid või mitteidentifitseeritavus, mitte väljamõeldud arvud.

![Architecture v0.3 — ADR-017/018](../diagrams/v0.3/architecture.svg)



## Experiment 006 — ADR-018 / ADR-020

Experiment 006 lõppes olekuga partial: 24 allikat, 41 vaatlust ja kolm tõenduslünka. D1/D2 on lahendamata. Kokku lepiti tulemuste dokumenteerimises, ADR-020 ja sihitud otsingu kavandamises; käivitamist ei lubatud. Eristame otsingut, otsest hankimist ja seotud artefaktide hankimist. Deterministlikku lüngaaruande koostajat kontrolliti eelmises analüüsis; tagasisideahela tagasisuunda pole veel katsetatud.

![Architecture v0.4](../diagrams/v0.4/architecture.svg)

[Independent review](../reviews/experiment006-independent-review.md)

## 2026-12-14 — ADR-021 (taastatud kokkuvõte)
Eksperiment 007 peatati enne võrguoperatsioone: 65 puuduvat failiteed ja viis erinevat räsi. Arhiivide võrdlus kinnitas koopiate asendamist viidetega originaalidele, 65 räsi säilimist ning 32 tõendiviite tee muutmist. Kasutaja nõustus ADR-021 registreerimisega. Otsus eristab loogilist identiteeti, sisu räsi ja salvestuskohta ning nõuab versioonimist, võrdlust ja uut autoriseerimist. Korduskäivitus ei ole veel lubatud.


## Eksperiment 007 → 008 (2026-12-14)
Taastatud kokkuvõte, mitte sõnasõnaline protokoll. Kasutaja kinnitas Accept with Findings, ADR-020 (lingisügavus 1) ja eelarve 0/40/2. Katse 001 blokeeriti; katse 002 läbis artefaktide kooskõlastamise ning lõppes osalise tulemusega: kuus kandidaati, G001 ja G002 avatud. ADR-018 on osaliselt katsetatud, ADR-021 prototüübis katsetatud. Lubatud on ainult kontrollitud väljaandja algdokumendis olevad asjakohased lingid, ilma otsingu või automaatsete ümbersuunamisteta. Kõik HTTP-katsed arvestatakse eelarvesse. Järgmine etapp valideerib tõendeid, mitte ei hinda sihtrühma suurust.

![Architecture v0.5](../diagrams/v0.5/architecture.svg)
## ADR-022 — 14.12.2026 (taastatud kokkuvõte)
Kinnitati dokumentide deterministliku lugemise ja metoodilise hindamise eraldamine. L3 on OLE/XLS-vormingus, mida openpyxl ei toeta. Java 21 ja Apache POI HSSF/XSSF kontrollivad L1–L3 lokaalselt, ilma võrgu ja LLM-ita käitusajal. O42–O96 võrdlus ei muuda algseid vaatlusi. Katse 008 lõplik sõltumatu ülevaatus jääb avatuks.

## 2026-12-14 — Experiment 008/009 → 010
Taastatud kokkuvõte, mitte sõnasõnaline vestlus. Kasutaja kinnitas ühise ülevaatuse tulemuse Accept with Findings koos piirangutega. Java parser kõrvaldas XLS-vormingu tehnilise takistuse; 55 vaatluse kokkulangevus ei tõenda statistilist sobivust. L3 vajab metoodilist hindamist, D2 jääb peamiseks piiranguks. Eelistatud on kohalik tõendite kordushindamine, tehnilised märkused jäävad avatuks. Võrgupäringud, normaliseerimine ja statistiline hindamine on keelatud. ADR-022 on katsetatud prototüübi tasemel.

## 2026-12-15 — Experiment 011 (reconstructed summary)
Inimene kinnitas katse 010 retsensiooni koos märkustega ning viimase otsingutsükli 011: 20 päringut, 30 dokumendipäringut, 2 vooru, lingisügavus 1. G002 on esmane, G001 teisene, G003 edasi lükatud. Pärast lõplikku valideerimist lõpetatakse uuring ka siis, kui hinnangut ei saa anda.

## 2026-12-15 — Taastatud kokkuvõte (mitte sõnasõnaline vestlus)
Inimene kinnitas katse 011 sõltumatu retsensiooni koos märkustega. Viimase otsingu 20 päringu limiit ammendus; seitse dokumendipäringut ei andnud nõusolekule suunamise tõttu originaaldokumente. Otsing lõpetatakse ning tehakse kaks kohalikku identifitseeritavuse hindamise vooru ilma normaliseerimise ja statistilise hindamiseta. Allikate kättesaamatus ei tõenda andmete puudumist. Pärast katse 012 retsensiooni koostatakse eestikeelne uurimisaruanne ning tegelike promptide ja vestluste audit, milles puuduvad kirjed on selgelt märgitud.
