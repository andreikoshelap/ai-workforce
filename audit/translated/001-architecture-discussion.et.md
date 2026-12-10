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
