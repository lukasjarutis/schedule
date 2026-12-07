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