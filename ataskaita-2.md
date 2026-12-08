# „Schedule“ kodo kokybės gerinimas

**Studentas:** Lukas Jarutis
**Grupė:** PRif-23/1

## Repozitorija ir analizuotos versijos

- [Darbo repozitorija, šaka „namu-darbai“](https://github.com/lukasjarutis/schedule/tree/namu-darbai).
- [Pradinė antro darbo versija](https://github.com/lukasjarutis/schedule/commit/5944bc7c56f6e48b4599464cf2bddfde1a314fe5).
- [Galutinė vertinta versija](https://github.com/lukasjarutis/schedule/commit/6e4aa105447106186ed95b44125207af464623fa).
- [Pakeitimų tarp šių versijų palyginimas](https://github.com/lukasjarutis/schedule/compare/5944bc7c56f6e48b4599464cf2bddfde1a314fe5...6e4aa105447106186ed95b44125207af464623fa).

Galutinė vertinta versija apima pertvarkytą kodą ir galutinį testų rinkinį. Vėlesni ataskaitos papildymai nekeičia šios kodo palyginimo ribos.

## Pradinė versija

Repozitorijos pradinis komitas:
5944bc7c56f6e48b4599464cf2bddfde1a314fe5

Ši versija apima pirmame darbe atliktą minutinio laiko
formato tikrinimo sąlygų sujungimą. Antro darbo rezultatai
bus lyginami su šia būsena.

## Naudoti įrankiai ir matavimo metodika

Darbas atliktas „Windows“ aplinkoje, naudojant Python 3.12.10.

| Įrankis | Versija | Paskirtis |
|---|---|---|
| Radon | 6.0.1 | Ciklomatinis sudėtingumas, MI ir WMC skaičiavimo duomenys |
| cognitive-complexity | 1.3.0 | Metodų kognityvinis sudėtingumas |
| Pylint | 4.1.3 | Statinė kodo analizė |
| Ruff | 0.17.3 | Antras statinės analizės įrankis |
| pytest | 9.1.1 | Vienetų testų vykdymas |
| coverage | 7.17.0 | Eilučių ir šakų aprėptis |

Prieš ir po pertvarkymo naudotos tos pačios įrankių versijos ir tie patys atitinkamų matavimų nustatymai. Analizuotas bibliotekos aplankas `schedule`; mūsų testai ir pagalbiniai skriptai į bibliotekos metrikas neįtraukti.

„Ruff“ naudotas su taisyklių rinkiniu `E,F,B,SIM,C4,PLR`, „Pylint“ — su numatytosiomis taisyklėmis ir `--persistent=n`.

MI skaičiuotas numatytuoju „Radon“ režimu, kelių eilučių tekstus įskaičiuojant kaip komentarus. WMC apibrėžtas kaip tiesiogiai klasėje aprašytų metodų ciklomatinių sudėtingumų suma.

„cognitive-complexity“ nėra tikslus originalaus „SonarSource“ algoritmo atitikmuo. Kognityvinės reikšmės interpretuojamos pagal pasirinktos bibliotekos taisykles.

Testų sėkmė ir aukšta aprėptis patvirtina tik tikrintus atvejus. Jos neįrodo visų galimų įvesčių teisingumo ar visos bibliotekos elgesio tapatumo.

## Pradiniai rodikliai

| Rodiklis | Prieš | Po |
|---|---:|---:|
| Job.at() ciklomatinis sudėtingumas | 25 | — |
| Job.at() kognityvinis sudėtingumas | 28 | — |
| Job.__repr__() ciklomatinis sudėtingumas | 10 | — |
| Scheduler.get_jobs() ciklomatinis sudėtingumas | 4 | — |
| Modulio Maintainability Index | 28,09 | — |
| Ruff radinių skaičius | 11 | — |

Prieš naujus pakeitimus visi 9 mūsų testavimo atvejai praėjo.

Tikimasi sumažinti atskirų metodų sudėtingumą ir statinės
analizės radinių skaičių. Išskyrus pagalbinius metodus bus
vertinamas ir jų sudėtingumas, kad logikos perkėlimas nebūtų
klaidingai laikomas bendro sudėtingumo pašalinimu.
MI pagerėjimas negarantuojamas.

## 1. Scheduler.get_jobs() pertvarkymas

Problema: Pylint R1705 pažymėjo nereikalingą else po return.

Prieš pakeitimą parašyti 5 testai: tuščiam sąrašui, visų
užduočių gavimui, filtravimui pagal žymą, nežinomai žymai
ir grąžinamo sąrašo nepriklausomumui. Visi praėjo.

Pašalintas else ir sumažinta paskutinio return įtrauka.
Taikytas KISS principas: pašalinta nereikalinga struktūra,
išlaikant tą pačią atranką ir sąrašo kopijavimą.

Po pakeitimo visi 14 mūsų testų praėjo.
Pylint R1705 radinys šiame metode išnyko.
Ciklomatinis sudėtingumas liko 4, nes sąlygos nepasikeitė.

## 2. Užduoties funkcijos pavadinimo nustatymo išskyrimas

Job.__str__() ir Job.__repr__() kartojosi funkcijos pavadinimo
nustatymo logika. Ji išskirta į Job._job_func_name().

Taikytas DRY principas: bendra logika saugoma vienoje vietoje.

Prieš pertvarkymą praėjo 4 tekstinės išvesties testai.
Po pertvarkymo visi 18 mūsų testavimo atvejų praėjo.

| Metodas | CC prieš | CC po |
|---|---:|---:|
| Job.__str__() | 4 | 3 |
| Job.__repr__() | 10 | 9 |
| Job._job_func_name() | — | 2 |
| Suma | 14 | 14 |

Pagrindiniai metodai supaprastėjo, tačiau įskaičiavus naują
pagalbinį metodą bendra CC suma nepasikeitė.
Pašalintas dubliavimas palengvina tolesnę priežiūrą.

## 3. Job.at() laiko juostos apdorojimo išskyrimas

Problema: laiko juostos apdorojimas buvo įdėtas į didelį
Job.at() metodą kartu su laiko formato tikrinimu.

Logika išskirta į Job._set_at_timezone().
Taikytas separation of concerns principas.

Išsaugota tikrinimų tvarka, palaikomi laiko juostos tipai
ir ankstesnės laiko juostos išlaikymas nepateikus tz.
Išsaugotas ir anksčiau užfiksuotas dalinis būsenos
pasikeitimas po netinkamos laiko įvesties.

Prieš pertvarkymą praėjo 6 laiko juostos testavimo atvejai.
Po pertvarkymo visi 24 mūsų testavimo atvejai praėjo.

| Rodiklis | Prieš | Po |
|---|---:|---:|
| Job.at() CC | 25 | 22 |
| Job.at() kognityvinis sudėtingumas | 28 | 23 |
| Job._set_at_timezone() CC | — | 4 |
| Bendra šių metodų CC suma | 25 | 26 |

Bendra CC suma padidėjo dėl naujo metodo pradinės reikšmės.
Pagrindinis metodas tapo paprastesnis, o laiko juostos
apdorojimas atskirtas į aiškios paskirties metodą.

## 4. Laiko teksto analizės išskyrimas

Prieš pertvarkymą pridėta 15 testavimo atvejų,
apimančių palaikomus formatus, ribines reikšmes,
savaitės dieną ir netinkamą įvestį.

Laiko teksto tikrinimas ir analizė iškelti iš Job.at()
į Job._parse_at_time(). Taikytas separation of concerns
principas. Išsaugota tikrinimų tvarka ir esamas elgesys.

Po pertvarkymo visi 39 mūsų testavimo atvejai praėjo.

| Rodiklis | Prieš išskyrimą | Po |
|---|---:|---:|
| Job.at() CC | 22 | 3 |
| Job._parse_at_time() CC | — | 20 |
| Šių metodų CC suma | 22 | 23 |
| Job.at() kognityvinis sudėtingumas | 23 | 2 |
| Job._parse_at_time() kognityvinis sudėtingumas | — | 21 |
| Kognityvinių reikšmių suma | 23 | 23 |

Pagrindinis metodas supaprastėjo, tačiau analizės sudėtingumas
persikėlė į pagalbinį metodą. Bendro sudėtingumo sumažėjimo
netvirtiname. CC suma padidėjo dėl naujo metodo pradinės reikšmės.

## Bendras rezultatų palyginimas

| Rodiklis | Prieš pertvarkymą | Po pertvarkymo |
|---|---:|---:|
| Job.at() CC | 25 | 3 |
| Job.at() kognityvinis sudėtingumas | 28 | 2 |
| Job.__repr__() CC | 10 | 9 |
| Scheduler.get_jobs() CC | 4 | 4 |
| Modulio Maintainability Index | 28,09 | 27,69 |
| Ruff radinių skaičius | 11 | 11 |
| Job metodų skaičius | 33 | 36 |
| Job WMC | 115 | 117 |
| Scheduler WMC | 26 | 26 |

Naujo Job._parse_at_time() CC yra 20, kognityvinis
sudėtingumas — 21. Job._set_at_timezone() CC yra 4,
o Job._job_func_name() CC — 2.

Pagrindiniai metodai supaprastėjo, tačiau dalis sudėtingumo
perkelta į pagalbinius metodus. Job WMC padidėjo dviem,
o MI sumažėjo 0,40. Todėl bendro metrikų pagerėjimo
netvirtiname.

Ruff radinių liko 11. Šakų skaičiaus pastaba persikėlė
iš Job.at() į Job._parse_at_time(): jame liko 14 šakų,
kai įrankio riba yra 12. Pylint taip pat pažymėjo šią vietą.
Galutinis Pylint įvertinimas — 8,95/10.

## Galutinis testavimas ir aprėptis

Darbo pradžioje praėjo 9 esami testavimo atvejai.
Testai buvo papildomi prieš atitinkamus pertvarkymus.

Galutinis 40 testavimo atvejų rinkinys praėjo su abiem
versijomis. Pradinė versija papildomai patikrinta skriptu
verify_baseline.py, naudojant kodą iš pradinio komito
ir dabartinius testus atskiroje laikinoje kopijoje.

Papildomas __repr__() konkretaus laiko testas pridėtas
po pertvarkymo ir vėliau patikrintas su pradine versija.

### Aprėptis po pertvarkymo

| Metodas | Eilučių aprėptis | Šakų aprėptis |
|---|---:|---:|
| Scheduler.get_jobs() | 100 % | 100 % |
| Job.__str__() | 100 % | 100 % |
| Job.__repr__() | 100 % | 100 % |
| Job._job_func_name() | 100 % | 100 % |
| Job.at() | 100 % | 100 % |
| Job._set_at_timezone() | 100 % | 100 % |
| Job._parse_at_time() | 100 % | 96,2 % |

Lentelė parengta iš coverage JSON ataskaitos funkcijų
suvestinių. Aprėptis neįrodo visų įvesčių ar elgesio
variantų patikrinimo. Įdėtos funkcijos ataskaitoje
gali būti apskaitomos atskirai.

Originali visos bibliotekos testų sistema nebuvo
sėkmingai paleista Windows aplinkoje dėl time.tzset().

## Išvados

1. Pertvarkytos keturios pasirinktos kodo vietos:
   Scheduler.get_jobs() valdymo struktūra, funkcijos pavadinimo
   nustatymas tekstinės išvesties metoduose, laiko juostos
   apdorojimas ir laiko teksto analizė.

2. Pritaikyti KISS, DRY ir separation of concerns principai.
   Pašalintas nereikalingas else, panaikintas logikos
   dubliavimas ir išskirti aiškios paskirties pagalbiniai metodai.

3. Job.at() tapo trumpesnis ir lengviau suprantamas:
   jo CC sumažėjo nuo 25 iki 3, kognityvinis sudėtingumas —
   nuo 28 iki 2. Tačiau sudėtinga analizės logika išliko
   Job._parse_at_time(), kurio CC yra 20.

4. Ne visi rodikliai pagerėjo. Modulio MI sumažėjo
   nuo 28,09 iki 27,69, Job WMC padidėjo nuo 115 iki 117,
   o Ruff radinių skaičius liko 11. Tai rodo, kad metodų
   išskyrimas savaime nepašalina algoritmo sudėtingumo.

5. Esamos atsakomybės atskirtos aiškiau, tačiau pagalbiniai
   metodai vis dar priklauso nuo Job būsenos. Klasių
   Scheduler ir Job abipusė priklausomybė šiame darbe nekeista.

6. Tas pats galutinis 40 testavimo atvejų rinkinys praėjo
   su pradine ir pertvarkyta versijomis. Tai suteikia pagrindą
   teigti, kad patikrintas elgesys išsaugotas, tačiau
   negarantuoja visos bibliotekos elgesio tapatumo.

Toliau būtų tikslinga supaprastinti patį laiko analizės
algoritmą, papildyti tekstinės išvesties testus argumentų
ir atsitiktinių intervalų atvejais bei atskiru pakeitimu
spręsti dalinį būsenos pakeitimą po netinkamos įvesties.

## Testų rengimo prieš pertvarkymą pagrindimas

Didesnis ciklomatinis sudėtingumas reiškia daugiau
nepriklausomų vykdymo kelių ir sudėtingesnį testų parinkimą.

Testai prieš pakeitimą užfiksuoja dabartinį elgesį.
Juos pakartojus po pertvarkymo galima aptikti netyčia
pakeistas grąžinamas reikšmes, klaidas, būseną ar išvestį.

Testų papildymai ir kodo pertvarkymai išsaugoti atskirais
komitais, kad jų atlikimo tvarka būtų matoma istorijoje.

## AI naudojimas

Naudotas OpenAI Codex kodo paaiškinimams, pertvarkymo
ir testavimo pasiūlymams, matavimo skriptams bei ataskaitos
teksto rengimui.

Pasiūlymai tikrinti peržiūrint kodą, vykdant testus
ir paleidžiant Radon, cognitive-complexity, Pylint,
Ruff bei coverage.

Ne visi AI pateikti pradiniai testų lūkesčiai buvo teisingi:
visiškai nesukonfigūruoto Job objekto repr() sukėlė TypeError.
Testo paruošimas pataisytas pagal faktinį bibliotekos elgesį,
nekeičiant bibliotekos veikimo.

Susirašinėjimas išsaugomas ir prireikus pateikiamas dėstytojui.

## Demonstravimas gynimo metu

Komandos vykdomos projekto pagrindiniame aplanke.

### 1. Testai po pertvarkymo

```powershell
.\.venv\Scripts\python.exe -m pytest test_at_formats.py test_at_timezone.py test_job_display.py test_get_jobs.py test_at.py test_run_pending.py -v
```

### 2. Tie patys testai su pradine versija

```powershell
.\.venv\Scripts\python.exe verify_baseline.py
```

### 3. Metrikos

```powershell
.\.venv\Scripts\python.exe -m radon cc schedule -s
.\.venv\Scripts\python.exe check_cognitive_at.py
.\.venv\Scripts\python.exe check_cognitive_parse_at_time.py
.\.venv\Scripts\python.exe -m radon mi schedule -s
.\.venv\Scripts\python.exe check_structure.py
```

### 4. Statinė analizė

```powershell
.\.venv\Scripts\python.exe -m pylint schedule --persistent=n
.\.venv\Scripts\python.exe -m ruff check schedule --select E,F,B,SIM,C4,PLR
```

### 5. Aprėptis

```powershell
.\.venv\Scripts\python.exe check_coverage.py
```

check_coverage.py perskaito išsaugotą
analysis/after_refactoring_coverage.json.
Jis pats testų nepaleidžia.