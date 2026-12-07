# „Schedule“ kodo kokybės analizė

**Studentas:** Lukas Jarutis  
**Grupė:** PRif-23/1 

## 1. Pasirinkta sistema

Analizuojama „Schedule“ — Python biblioteka periodinėms užduotims planuoti.

**Originali repozitorija:** https://github.com/dbader/schedule  

Biblioteka pasirinkta dėl nedidelės apimties, aiškios paskirties, prieinamo išeities kodo ir skirtingo sudėtingumo metodų. Jos veikimas pademonstruotas paleidus `demo_schedule.py`: sukurta ir įvykdyta suplanuota užduotis.

Analizės objektas — `schedule/__init__.py`. Demonstracinis kodas, mūsų testai ir matavimo skriptai neįtraukti į bibliotekos sudėtingumo bei prižiūrimumo matavimus.

Atliktas vienas vietinis pakeitimas: `Job.at()` minutinio formato tikrinime sujungtos įdėtos sąlygos. Pakeitimas išsaugotas `analysis/at_simplification.diff`.

Originalių projekto testų paleidimas „Windows“ aplinkoje sustojo dėl nepalaikomos `time.tzset()` funkcijos. Todėl vykdyti mūsų sukurti testai; visos originalios testų sistemos sėkmė netvirtinama.

## 2. Naudoti įrankiai

Darbas atliktas „Windows“ aplinkoje, naudojant **Python 3.12.10**.

| Įrankis | Versija | Paskirtis |
|---|---|---|
| Radon | 6.0.1 | Ciklomatinis sudėtingumas ir prižiūrimumo indeksas |
| cognitive-complexity | 1.3.0 | Kognityvinis sudėtingumas |
| Pylint | 4.1.3 | Statinė kodo analizė |
| Ruff | 0.17.3 | Antras statinės analizės įrankis |
| pytest | 9.1.1 | Testų vykdymas |
| coverage | 7.17.0 | Eilučių ir šakų aprėpties matavimas |

„Radon“ pasirinktas dėl Python metrikų palaikymo. Jo prižiūrimumo indeksas priklauso nuo skaičiavimo nustatymų ir nepakeičia konkrečių metodų analizės.

„cognitive-complexity“ leidžia matuoti pasirinktus metodus pagal jų abstraktųjį sintaksės medį (AST). Įrankio algoritmas nėra tikslus originalaus „SonarSource“ algoritmo atitikmuo.

„Pylint“ ir „Ruff“ pasirinkti dėl skirtingų tikrinimo taisyklių. Sutampantys jų pranešimai nelaikomi atskiromis programos problemomis. Radiniai priklauso nuo įjungtų taisyklių ir nustatytų ribų.

Struktūra matuota naudojant Python `ast` modulį ir „Radon“. Cohesion ir coupling vertinti rankine kodo peržiūra.

## 3. Metodų sudėtingumas

Pasirinkti trys metodai, atspindintys paprastą vykdymo atranką, sudėtingą laiko konfigūravimą ir skirtingų termino tipų apdorojimą.

| Metodas | Ciklomatinis sudėtingumas | Kognityvinis sudėtingumas |
|---|---:|---:|
| `Scheduler.run_pending()` | 4 | 1 |
| `Job.at()` | 25 | 29 |
| `Job.until()` | 8 | 10 |

Lentelėje pateiktos **pradinės versijos** reikšmės.

Ciklomatinis sudėtingumas apibūdina nepriklausomų vykdymo kelių skaičių. Kognityvinis sudėtingumas vertina logikos supratimo sunkumą, atsižvelgdamas į valdymo konstrukcijas ir jų įdėjimą. Šių metrikų skalės skiriasi.

`run_pending()` atrenka vykdytinas užduotis, jas surikiuoja ir perduoda vykdyti. Naudojamas kognityvinio sudėtingumo įrankis generatoriaus `for` ir `if` atskirai neįskaičiuoja, todėl gaunama reikšmė 1.

`at()` apdoroja laiko juostą, skirtingus laiko formatus ir jų tikrinimą. Daugybė šakų bei įdėtų sąlygų lemia didžiausią sudėtingumą iš pasirinktų metodų.

`until()` priima kelis termino duomenų tipus ir tikrina, ar terminas nėra praeityje. Jo sudėtingumas mažesnis nei `at()`, tačiau didesnis nei `run_pending()`.

### Rankinis ciklomatinio sudėtingumo patikrinimas

`run_pending()` kūnas:

```python
runnable_jobs = (job for job in self.jobs if job.should_run)
for job in sorted(runnable_jobs):
    self._run_job(job)
```

Pagal „Radon“ taisykles:

| Konstrukcija | Indėlis |
|---|---:|
| Pradinė reikšmė | 1 |
| Generatoriaus `for` | +1 |
| Generatoriaus `if` | +1 |
| Išorinis `for` | +1 |
| **Iš viso** | **4** |

Rankinis rezultatas sutampa su „Radon“ matavimu.

## 4. Testavimo poreikis ir atlikti testai

### Testavimo poreikio vertinimas

Ciklomatinis sudėtingumas yra orientyras bazinių kelių testavimui. Jis nenustato universalaus minimalaus testų skaičiaus: šis priklauso nuo padengimo kriterijaus ir konkrečių kelių pasiekiamumo.

| Metodas | CC | Bazinių kelių testavimo orientyras |
|---|---:|---:|
| `Scheduler.run_pending()` | 4 | 4 |
| `Job.at()` | 25 | 25 |
| `Job.until()` | 8 | 8 |

Tai teoriniai orientyrai, o ne įrodytas mūsų testų padengimas.

Išsamiau testuojant `Job.at()` reikėtų apimti dieninius, valandinius ir minutinius formatus, reikšmių ribas, netinkamus tipus, laiko juostų variantus ir savaitės dienų nustatymus.

Pradiniam `Job.until()` elgesio testų rinkiniui siūlomi bent aštuoni atvejai:

1. Ateities `datetime.datetime` priimamas.
2. Teigiamas `datetime.timedelta` priimamas.
3. Vėlesnis šiandienos `datetime.time` priimamas.
4. Tinkamas datos ir laiko tekstas priimamas.
5. Tik laiko tekstas susiejamas su šiandienos data.
6. Netinkamo formato tekstas atmetamas.
7. Nepalaikomas duomenų tipas atmetamas.
8. Praeities terminas atmetamas.

Šis rinkinys neįgyvendintas. Jo dydžio sutapimas su CC neįrodo bazinių kelių padengimo. Papildomai reikėtų tikrinti visus palaikomus teksto formatus ir termino ribą, naudojant kontroliuojamą laiką.

### `Scheduler.run_pending()` testai

Sukurti keturi atvejai:

| Situacija | Laukiamas rezultatas |
|---|---|
| Tuščias užduočių sąrašas | Vykdymas nekviečiamas |
| Užduotis numatyta ateityje | Vykdymas nekviečiamas |
| Viena vykdytina ir viena ateities užduotis | Perduodama tik vykdytina užduotis |
| Dvi vykdytinos užduotys įtrauktos atvirkštine laiko tvarka | Perduodamos pagal suplanuotą laiką |

Visi keturi testai praėjo. `_run_job` pakeistas stebimu pakaitalu, todėl tikrinta atranka ir perdavimo vykdyti tvarka, o ne užduočių funkcijų vykdymas.

Vykdant šiuos testus gauta **29 % viso `schedule` modulio aprėptis**. `run_pending()` vykdomos eilutės buvo pasiektos. Bendras modulio procentas nėra atskiro metodo aprėptis.

### `Job.at()` testai

Minutiniam formatui sukurti keturi atvejai:

- `":15"` priimamas ir išsaugomas kaip `00:00:15`.
- `":60"`, `"10:30"` ir `"abc"` atmetami su `ScheduleValueError`.

Po refaktoringo paleisti abu testų failai — **visi 8 atvejai praėjo**.

Vėliau pridėtas `test_invalid_at_changes_timezone_before_raising`. Jis patvirtino, kad po netinkamos laiko įvesties ankstesnis `at_time` išlieka, tačiau `at_time_zone` pasikeičia iš UTC į `Europe/Vilnius`.

Įtraukus šį testą, bendrame paleidime **praėjo visi 9 atvejai**. Tai patvirtina tik tikrintą elgesį, o ne visos bibliotekos teisingumą.

## 5. Prižiūrimumo indeksas

Pradinės versijos Maintainability Index (MI) išmatuotas „Radon“:

| Nustatymas | MI | Kategorija |
|---|---:|---|
| Numatytasis | 28,10 | A |
| Su `--multi` | 15,83 | B |

Komandos:

```powershell
.\.venv\Scripts\python.exe -m radon mi schedule -s
.\.venv\Scripts\python.exe -m radon mi schedule -s --multi
```

Numatytuoju režimu kelių eilučių tekstai įskaičiuojami kaip komentarai. `--multi` šį įskaičiavimą išjungia.

„Radon“ kategorijos:

- A: MI > 19.
- B: 9 < MI ≤ 19.
- C: MI ≤ 9.

Tarp šių matavimų kodas nebuvo pakeistas. Skirtumas rodo jautrumą dokumentacijos įskaičiavimui. Todėl MI vertinamas kartu su metodų sudėtingumu, struktūra ir statinės analizės radiniais. A kategorija savaime negarantuoja lengvos priežiūros.

## 6. Programos struktūra

| Klasė | Metodų skaičius | WMC |
|---|---:|---:|
| `Scheduler` | 10 | 26 |
| `Job` | 33 | 115 |

Metodai suskaičiuoti pagal AST, įtraukiant konstruktorius, privačius metodus ir metodus su `@property`. WMC apskaičiuotas kaip tiesiogiai klasėje aprašytų metodų „Radon“ ciklomatinių sudėtingumų suma.

`Job` turi daugiau metodų ir didesnį WMC, todėl šiai klasei tikslinga skirti daugiau dėmesio peržiūros bei testavimo metu. Vien metodų skaičius neįrodo blogo projektavimo.

### Cohesion

`Scheduler` atsakomybė gana aiški: užduočių sąrašo ir jų vykdymo valdymas.

`Job` apima konfigūravimą, laiko formatų tikrinimą, planavimą ir vykdymą. Šios funkcijos susijusios su užduoties sąvoka, tačiau sudaro kelias galimas atsakomybių atskyrimo kryptis.

Tai kokybinis vertinimas, o ne išmatuotas cohesion indeksas.

### Coupling

`Scheduler.every()` sukuria `Job` ir perduoda jam nuorodą į save. `Job.do()` tiesiogiai keičia `Scheduler.jobs` sąrašą:

```python
self.scheduler.jobs.append(self)
```

Todėl klasės susietos abipusiai. Pakeitus saugojimo būdą, gali reikėti keisti abi klases.

Siūlymas — registravimą paslėpti už `Scheduler.add_job(job)` metodo. Tai pagerintų inkapsuliaciją, tačiau nepanaikintų priklausomybės tarp klasių.

## 7. Statinė kodo analizė

Naudotos komandos:

```powershell
.\.venv\Scripts\python.exe -m pylint schedule --persistent=n
.\.venv\Scripts\python.exe -m ruff check schedule --select E,F,B,SIM,C4,PLR
```

Pradiniame paleidime „Pylint“ įvertinimas buvo **8,89/10**, o „Ruff“ pateikė **13 radinių**. Rezultatai priklauso nuo taisyklių rinkinio ir nėra veikimo teisingumo įrodymas.

Toliau nurodomos pradinės versijos vietos faile `schedule/__init__.py`.

| Problema ir vieta | Įrankis | Poveikis | Taisymo pasiūlymas |
|---|---|---|---|
| `Job.at()`, 471 eil.: 20 šakų, riba 12 | Pylint R0912, Ruff PLR0912 | Sunku sekti vykdymo variantus ir parinkti testus | Atskirti laiko juostos ir formatų tikrinimą |
| `Job.at()`, 471 eil.: 51 sakinys, riba 50 | Pylint R0915, Ruff PLR0915 | Viename metode sutelktos kelios operacijos | Atskirti teksto išskaidymą ir laiko objekto sudarymą |
| Įdėtos sąlygos, 512, 517, 523 eil. | Ruff SIM102 | Nereikalingas įdėjimo gylis | Tinkamas sąlygas sujungti naudojant `and` |
| `Job`, 209 eil.: 12 atributų, riba 7 | Pylint R0902 | Daugiau būsenos derinių, kurių nuoseklumą reikia užtikrinti | Svarstyti atskirą laiko konfigūracijos objektą |
| `Job.__repr__()`, 317 eil.: `dict(...)` | Ruff C408 | Nedidelė stiliaus problema | Naudoti žodyno literalą `{...}`, išlaikant raktus ir reikšmes |
| Ilgi komentarai, 238, 740, 767 eil. | Ruff E501 | Nepatogu skaityti siaurame lange | Padalyti komentarus į kelias eilutes |

Iš šių pasiūlymų įgyvendintas tik vienas įdėtų sąlygų sujungimas minutinio formato tikrinime.

### Kritinis radinių vertinimas

„Pylint“ taip pat pažymėjo 24 viešus `Job` metodus, kai riba yra 20. Dalis jų, pavyzdžiui, `.day`, `.hour` ir `.monday`, sudaro patogią bibliotekos sąsają. Jų šalinti vien dėl ribos nepagrįsta.

„Ruff“ siūlė skaičius `2`, `3` ir `23` pakeisti konstantomis. Laiko formato kontekste jų paskirtis gali būti pakankamai aiški, todėl kiekvienas siūlymas vertinamas atskirai.

## 8. Kodo peržiūra: `Job.at()`

### 1. Atskirti laiko juostos apdorojimą

**Principas:** separation of concerns.

Laiko juostos tikrinimą perkelti į pagalbinį metodą. Tai palengvintų skaitymą ir atskirą testavimą. `at()` dydis bei sudėtingumas tikėtinai sumažėtų, tačiau bendras programos sudėtingumas nebūtinai pasikeistų.

### 2. Atskirti laiko teksto analizę

**Principas:** vienos atsakomybės principas (SRP).

Formato tikrinimą ir valandos, minutės bei sekundės išskyrimą perkelti į pagalbinį metodą. Prieš skaidymą reikėtų testais užfiksuoti visų formatų elgesį. Poveikį metrikoms būtina pamatuoti.

### 3. Mažinti sąlygų įdėjimą

**Principas:** KISS.

Minutinio formato tikrinime:

```python
if self.unit == "minutes":
    if not re.match(r"^:[0-5]\d$", time_str):
```

pakeista į:

```python
if self.unit == "minutes" and not re.match(r"^:[0-5]\d$", time_str):
```

Išlaikytas trumpasis loginis vertinimas: formatas tikrinamas tik minutinei užduočiai.

| Rodiklis | Prieš | Po |
|---|---:|---:|
| `Job.at()` ciklomatinis sudėtingumas | 25 | 25 |
| `Job.at()` kognityvinis sudėtingumas | 29 | 28 |
| SIM102 radinių modulyje | 3 | 2 |

Ciklomatinis sudėtingumas nepakito, nes vidinį `if` pakeitė `and`. Po pakeitimo visi tuometiniai 8 testavimo atvejai praėjo.

### 4. Būseną keisti tik patikrinus įvestį

**Principas:** būsenos nuoseklumas.

`at_time_zone` pakeičiama prieš baigiant tikrinti `time_str`. Testu patvirtinta, kad po atmestos įvesties objektas gali likti iš dalies pakeistas.

Siūloma naują laiką ir laiko juostą pirmiausia paruošti vietiniuose kintamuosiuose, o atributus keisti tik sėkmingai atlikus visus tikrinimus.

Tai pagerintų elgesio aiškumą klaidos atveju. Sudėtingumo metrikos nebūtinai sumažėtų. Taisymas neįgyvendintas.

## 9. Bendrosios išvados

1. Bibliotekoje aiškiai atskirti planuotojo ir užduoties vaidmenys. Vis dėlto didžioji klasėse išmatuoto sudėtingumo dalis sutelkta `Job`, kurios WMC yra 115, palyginti su `Scheduler` WMC 26.

2. Sudėtingiausias iš pasirinktų metodų yra `Job.at()`: pradinės versijos CC yra 25, kognityvinis sudėtingumas — 29. Daugybė formatų ir sąlygų apsunkina jo priežiūrą bei išsamų testavimą.

3. MI reikšmės 28,10 ir 15,83 rodo rodiklio priklausomybę nuo dokumentacijos įskaičiavimo. Vien kategorijos nepakanka kokybei įvertinti.

4. Abu analizatoriai pažymėjo didelį `Job.at()` šakų ir sakinių skaičių. Stiliaus radiniai mažiau reikšmingi nei sudėtingumo ir būsenos nuoseklumo problemos.

5. Abipusė klasių priklausomybė ir tiesioginis `Scheduler.jobs` keitimas apsunkina saugojimo būdo keitimą. Registravimo metodo įvedimas pagerintų inkapsuliaciją.

6. Nedidelis refaktoringas sumažino kognityvinį sudėtingumą 29 → 28 ir pašalino vieną SIM102 radinį. Tai rodo, kad skaitomumo gerinimas nebūtinai sumažina ciklomatinį sudėtingumą.

Prioritetas tolesniam gerinimui — išsamiau testuoti `Job.at()`, užtikrinti būsenos nuoseklumą po klaidos ir atskirti įvesties analizės atsakomybes. Tai palengvintų bibliotekos priežiūrą, plėtimą ir testavimą.

## 10. AI naudojimas

Naudotas OpenAI Codex kodo ir metrikų paaiškinimams, matavimo skriptų bei testų rengimui, analizatorių radinių interpretacijai ir ataskaitos redagavimui.

Rezultatai tikrinti įrankiais, testais ir rankine kodo peržiūra. `run_pending()` ciklomatinis sudėtingumas papildomai patikrintas rankiniu skaičiavimu.

Įgyvendinto pakeitimo poveikis pamatuotas. Neįgyvendintų pasiūlymų poveikis aprašytas kaip tikėtinas. Susirašinėjimas su AI turi būti išsaugotas ir prireikus pateiktas dėstytojui.

## 11. Demonstravimas gynimo metu

Komandos vykdomos projekto pagrindiniame aplanke.

**Bibliotekos veikimas:**

```powershell
.\.venv\Scripts\python.exe demo_schedule.py
```

**Sudėtingumo matavimai:**

```powershell
.\.venv\Scripts\python.exe -m radon cc schedule -s
.\.venv\Scripts\python.exe check_cognitive.py
.\.venv\Scripts\python.exe check_cognitive_at.py
.\.venv\Scripts\python.exe check_cognitive_until.py
```

**Prižiūrimumas ir struktūra:**

```powershell
.\.venv\Scripts\python.exe -m radon mi schedule -s
.\.venv\Scripts\python.exe -m radon mi schedule -s --multi
.\.venv\Scripts\python.exe check_structure.py
```

**Statinė analizė ir testai:**

```powershell
.\.venv\Scripts\python.exe -m pylint schedule --persistent=n
.\.venv\Scripts\python.exe -m ruff check schedule --select E,F,B,SIM,C4,PLR
.\.venv\Scripts\python.exe -m pytest test_at.py test_run_pending.py -v
```

**Aprėpties demonstracija:**

```powershell
.\.venv\Scripts\python.exe -m coverage run --branch --source=schedule -m pytest test_run_pending.py -v
.\.venv\Scripts\python.exe -m coverage report -m
.\.venv\Scripts\python.exe -m coverage html
```

Aprėpties komanda sąmoningai vykdo tik `run_pending()` testų failą. Ankstesnis 29 % matavimas atliktas prieš refaktoringą.

Atliktas pakeitimas parodomas atidarius `analysis/at_simplification.diff`. Dabartinės komandos analizuoja pakeistą kodą, todėl pradinės versijos radinių skaičiai ir MI gali skirtis. Dabartinis `Job.at()` kognityvinis sudėtingumas yra 28.

## 12. Šaltiniai

1. [„Schedule“ analizuotas komitas](https://github.com/dbader/schedule/tree/82a43db1b938d8fdf60103bd41f329e06c8d3651).
2. [„Radon“ metrikų metodika](https://radon.readthedocs.io/en/latest/intro.html).
3. [„Radon“ komandų dokumentacija](https://radon.readthedocs.io/en/latest/commandline.html).
4. [„cognitive-complexity“ ir algoritmo apribojimai](https://github.com/Melevir/cognitive_complexity).
5. [„Pylint“ taisyklių aprašai](https://pylint.readthedocs.io/en/latest/user_guide/messages/messages_overview.html).
6. [„Ruff“ taisyklių aprašai](https://docs.astral.sh/ruff/rules/).
7. [„pytest“ dokumentacija](https://docs.pytest.org/en/stable/).
8. [„coverage.py“ dokumentacija](https://coverage.readthedocs.io/).