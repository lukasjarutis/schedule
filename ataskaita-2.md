# „Schedule“ kodo kokybės gerinimas

**Studentas:** Lukas Jarutis
**Grupė:** PRif-23/1

## Pradinė versija

Repozitorijos pradinis komitas:
5944bc7c56f6e48b4599464cf2bddfde1a314fe5

Ši versija apima pirmame darbe atliktą minutinio laiko
formato tikrinimo sąlygų sujungimą. Antro darbo rezultatai
bus lyginami su šia būsena.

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