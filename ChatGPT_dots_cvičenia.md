# 🧪 ChatGPT Dots: Praktické cvičenia a prompty

Najprv si ujasníte, kedy použiť **Chat, Work, Codex, Projects alebo Dot**. Úvod dá ku každej voľbe desať konkrétnych príkladov. Od druhej časti pracujete **výlučne s ChatGPT Dots**: od prvej úlohy po sledovanie zmien a overenie výsledku.

## 🗺️ Obsah

| Časť | Čo obsahuje |
| --- | --- |
| [Úvod: čo použiť a prečo](#uvod) | [Chat](#chat) · [Work](#work) · [Codex](#codex) · [Projects](#projects) · [Dot](#dot) |
| [Nastavenie a prvá úloha](#nastavenie) | 3 praktické cvičenia pre Dot |
| [Jednorazové kontroly a schvaľovanie](#kontroly) | 3 praktické cvičenia pre Dot |
| [Automatizácie: čas, opakovanie a udalosti](#automatizacia) | 3 praktické cvičenia pre Dot |
| [Záverečné scenáre pre Dot](#projekty-dot) | 3 praktické cvičenia pre Dot |
| [Prílohy a kontrola](#prilohy) | Všetky podklady a záverečná kontrola výsledku |

## 📥 Ako použiť zadania

1. Pri cvičení stiahnite uvedené súbory z GitHubu (otvorte súbor a použite stiahnutie raw súboru). V Chate, Work alebo Dote ich priložte do konverzácie; v Projects ich pridajte ako zdroje projektu. Pri Codexe patria do tréningového pracovného priečinka.
2. Skopírujte **celý blok s promptom**. Vstupy bez prílohy sú priamo v zadaní. Porovnajte výsledok so sekciou **Čo má vyjsť**.
3. Súbory obsahujú iba fiktívne údaje. V cvičeniach bez samostatného schválenia nič neodosielajte, nepublikujte, neschvaľujte, neplaťte ani nezapínajte v produkcii. Pri nedostupnej funkcii pokračujte simuláciou a označte ju.
4. Historické dátumy v prílohách sú modelové. Pri reálnom teste použite budúci čas v tréningovom účte a overte potvrdenie v rozhraní.

<a name="uvod"></a>

## 🧩 Úvod: vyberte si správny spôsob práce

| Chcem dosiahnuť | Kam ísť | Čo overím |
| --- | --- | --- |
| Vysvetlenie alebo návrh odpovede | Chat | Vecná správnosť odpovede |
| Hotový report v XLSX | ChatGPT Work | Súbor sa otvorí a súčty sedia |
| Opravu programu a testy | Codex | Rozsah zmien a výstup testov |
| Uchovávať podklady a pokyny k jednému školeniu | ChatGPT Projects | Správny projekt, zdroje a verzia |
| Pravidelne kontrolovať zmenu a hlásiť výnimku | ChatGPT Dot | Prístup, podmienka a dôkaz vykonania |

**Prvé cvičenie: vyberte správne prostredie.**

```text
Priraď ku každej požiadavke najvhodnejšiu voľbu: bežný Chat, ChatGPT Work, Codex, ChatGPT Projects alebo ChatGPT Dot. A: Vysvetli mi CTR. B: Z dodaného CSV vytvor XLSX s grafom. C: Oprav funkciu v Pythone a spusti testy. D: Chcem mať podklady, pokyny a rozhovory k jednému kurzu pokope. E: Každý piatok skontroluj report a ozvi sa pri poklese. Ku každej daj jednu vetu prečo a jeden dôkaz správneho výsledku. Nič nenastavuj.
```

<details>
<summary>Čo má vyjsť</summary>

A: Chat. B: Work. C: Codex. D: Projects. E: Dot. Pri E musí byť dohodnutý zdroj, prah upozornenia a správanie pri nedostupnom reporte.

</details>

<a name="chat"></a>

### 💬 Bežný Chat

**Čo to je:** Konverzácia na jednorazovú otázku alebo úlohu, pri ktorej chcete rýchlu odpoveď a postupne ju spresňovať.

**Na čo slúži:** Vysvetlenia, preklady, návrhy, kvízy a kontrola krátkych textov či výpočtov.

#### 01. Porada na konkrétne úlohy

**Prílohy:** [porada.txt](cvicenia/chatgpt-dots/porada.txt)

```text
Zo zápisu vypíš tabuľku Úloha | Osoba | Termín. Neurčené polia označ. Návrh videonávodu a rozpočet daj pod otvorené body. Zápis nemeníš.
```

<details>
<summary>Čo má vyjsť</summary>

Tri úlohy, dva otvorené body. Online pilot je rozhodnutie.

</details>

#### 02. Odpoveď zákazníkovi

**Prílohy:** [dopyty.txt](cvicenia/chatgpt-dots/dopyty.txt)

```text
Na C-17 napíš návrh odpovede do štyroch viet. Vypýtaj si typ výrobku a adresu dodania. Piatok je požadovaný termín ponuky. Nesľubuj cenu ani doručenie.
```

<details>
<summary>Čo má vyjsť</summary>

Dve cielené otázky; žiadny sľub dodania.

</details>

#### 03. Vysvetlenie pre začiatočníka

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Vysvetli rozdiel medzi triedením a filtrovaním v Exceli na zozname piatich zákaziek. Ukáž pôvodné poradie, zoradenie podľa ceny a filter nad 100 €. Použi tie isté údaje.
```

<details>
<summary>Čo má vyjsť</summary>

Triedenie mení poradie; filter ponechá len záznamy nad hranicou.

</details>

#### 04. Krátke odpovede do FAQ

**Prílohy:** [produkt.md](cvicenia/chatgpt-dots/produkt.md)

```text
Priprav päť otázok a odpovedí pre zákazníka. Odpovedaj len z podkladu. Na cenu odpovedz, že nie je v podklade schválená; nevymýšľaj sumu.
```

<details>
<summary>Čo má vyjsť</summary>

Odpovede pokrývajú trvanie, počet osôb, materiály, konzultácie a cenu.

</details>

#### 05. Preklad bez pridávania záväzkov

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Prelož do prirodzenej obchodnej angličtiny: „Faktúru k objednávke TEST-17 sme zatiaľ nedostali a v profile sa nedá stiahnuť. Prosíme o zaslanie faktúry vo formáte PDF.“ Nepridávaj dôvod ani termín.
```

<details>
<summary>Čo má vyjsť</summary>

Zachová TEST-17, nedostupnosť v profile a žiadosť o PDF.

</details>

#### 06. Porovnanie možností

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Na kurz máme 20 prihlásených. Variant A je jeden termín pre 20 ľudí, variant B dva termíny po 10. Urob tabuľku výhod a rizík a uveď, ktoré dve informácie rozhodnú. Nepredpokladaj ďalších lektorov.
```

<details>
<summary>Čo má vyjsť</summary>

Rozlíši kapacitu, dostupnosť lektora a prácu s menšou skupinou.

</details>

#### 07. Malý kvíz s riešeniami

**Prílohy:** [kurz.md](cvicenia/chatgpt-dots/kurz.md)

```text
Priprav päť otázok s možnosťami A, B, C pre začiatočníkov. Uveď riešenia až pod všetkými otázkami a ku každému pridaj vysvetlenie. Bez makier.
```

<details>
<summary>Čo má vyjsť</summary>

Päť otázok; sumu aj chybný filter overuje praktický scenár.

</details>

#### 08. Kontrola krátkeho výpočtu

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
V októbri bolo 80 kliknutí z 1 000 zobrazení, v novembri 75 z 1 250. Vypočítaj obe CTR, zmenu v percentuálnych bodoch a rozdiel v kliknutiach. Príčinu neodhaduj.
```

<details>
<summary>Čo má vyjsť</summary>

8 %, 6 %, pokles o 2 percentuálne body a 5 kliknutí.

</details>

#### 09. Štyri slušné varianty nesúhlasu

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Preformuluj „Oprava je zle spravená“ do štyroch pracovných verzií. Zachovaj fakt: druhý obrázok pri šírke 390 px nie je viditeľný. Každý variant nech obsahuje konkrétnu žiadosť.
```

<details>
<summary>Čo má vyjsť</summary>

Uvádza problém, šírku a požiadavku na opravu.

</details>

#### 10. Rozdiel medzi návrhom a dohodou

**Prílohy:** [verzie.md](cvicenia/chatgpt-dots/verzie.md)

```text
Vysvetli kolegovi v troch vetách, čo platí, čo je len návrh a čo máme odovzdať. Uveď zdroj rozhodnutia.
```

<details>
<summary>Čo má vyjsť</summary>

Tri lekcie, 18. 12., PDF. Zošit je návrh.

</details>


<a name="work"></a>

### 📂 ChatGPT Work

**Čo to je:** Pracovné prostredie pre úlohu s konkrétnym výsledkom. Môže pracovať s potrebnými podkladmi a dostupnými nástrojmi; hotový výstup si skontrolujete.

**Na čo slúži:** Editovateľné tabuľky, dokumenty, prezentácie a úlohy, pri ktorých treba výstup vytvoriť a overiť.

#### 01. Dátový report v Exceli

**Prílohy:** [predaj.csv](cvicenia/chatgpt-dots/predaj.csv)

```text
Vytvor stiahnuteľný XLSX s hárkami Dáta a Súhrn. Spočítaj tržby za každý mesiac, pridaj stĺpcový graf a pri súhrne použi odkazy na dáta alebo vzorce. Over súčty a prilož zošit.
```

<details>
<summary>Čo má vyjsť</summary>

3 200 € v októbri, 4 050 € v novembri.

</details>

#### 02. Akčný plán vo Worde

**Prílohy:** [porada.txt](cvicenia/chatgpt-dots/porada.txt)

```text
Vytvor DOCX s rozhodnutiami, akčným plánom a otvorenými otázkami. Použi tabuľku s osobou, termínom a stavom. Over, či sú v nej všetky tri úlohy. Zápis neprepisuj.
```

<details>
<summary>Čo má vyjsť</summary>

Tri úlohy vrátane nákupu bez termínu.

</details>

#### 03. Pracovný zošit na kontrolu faktúr

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Vytvor XLSX s pôvodnými dátami a samostatným kontrolným hárkom. Modelový deň 8. 12. 2026. Vypočítaj rozdiel faktúra mínus objednávka. Oddeľ splatné dnes/zajtra, po splatnosti a bez stavu. Prilož zošit. Nič neplať.
```

<details>
<summary>Čo má vyjsť</summary>

F-111 rozdiel 60 €, F-099 po splatnosti, F-108 na overenie.

</details>

#### 04. Prezentácia pre nováčikov

**Prílohy:** [onboarding.md](cvicenia/chatgpt-dots/onboarding.md)

```text
Priprav šesť slajdov o nástupe nového kolegu. Druhý deň ukáž na fiktívnej požiadavke a na záver pridaj vedomostnú otázku. Ak môžeš vytvoriť editovateľnú prezentáciu, vráť odkaz. Inak uveď obmedzenie a vráť osnovu.
```

<details>
<summary>Čo má vyjsť</summary>

Obsahuje skúšobnú požiadavku aj kontrolu pred reálnou úlohou.

</details>

#### 05. Pracovný list ku kurzu

**Prílohy:** [kurz.md](cvicenia/chatgpt-dots/kurz.md)

```text
Vytvor DOCX pre účastníka: krátky príklad tabuľky, tri praktické úlohy, priestor na odpovede a riešenia na samostatnej strane. Over, že riešenia vychádzajú zo zadaných údajov.
```

<details>
<summary>Čo má vyjsť</summary>

Úlohy na triedenie, filtrovanie a súčet s riešením.

</details>

#### 06. Zosúladenie redakčného plánu

**Prílohy:** [redakcny-plan.csv](cvicenia/chatgpt-dots/redakcny-plan.csv)

```text
Priprav XLSX s prehľadom po videách. Oddelene sleduj obrázky 16:9 a 1:1, prvú a druhú vlnu a chýbajúci dátum. Pridaj stĺpec Ďalší krok. Nič neplánuj ani nepublikuj.
```

<details>
<summary>Čo má vyjsť</summary>

V-01 má druhú vlnu v koncepte, V-03 nemá dátum.

</details>

#### 07. Odovzdávací balík z briefov

**Prílohy:** [verzie.md](cvicenia/chatgpt-dots/verzie.md)

```text
Vytvor DOCX s platným rozsahom, tabuľkou zmien a zoznamom otvorených rozhodnutí. Zachovaj zdroj schválenia. Nepripravuj PDF ako finálny výstup projektu; ide len o odovzdávací dokument.
```

<details>
<summary>Čo má vyjsť</summary>

Platný dátum 18. 12.; pracovný zošit neschválený.

</details>

#### 08. Rozpočtové scenáre v Exceli

**Prílohy:** [rozpocet.csv](cvicenia/chatgpt-dots/rozpocet.csv)

```text
Vytvor XLSX s cenami a scenármi rezervy 0 %, 10 % a 15 % len na známe položky. Chýbajúce ubytovanie nechaj prázdne, nie na nule. Skontroluj výsledky a vráť súbor.
```

<details>
<summary>Čo má vyjsť</summary>

470 €, 517 €, 540,50 €. Konečná cena zostáva neznáma.

</details>

#### 09. Rozoznanie duplicít v exporte

**Prílohy:** [udalosti.csv](cvicenia/chatgpt-dots/udalosti.csv)

```text
Priprav nový CSV s jedným riadkom pre každý identifikátor; pri opakovaní zachovaj najskorší čas. Pridaj DOCX protokol s počtom pred a po, označ ne-dopyty. Zdroj nemeníš.
```

<details>
<summary>Čo má vyjsť</summary>

4 pôvodné, 3 jedinečné, 2 jedinečné dopyty.

</details>

#### 10. Výstupy k webináru v jednom dokumente

**Prílohy:** [publikacny-balicek.md](cvicenia/chatgpt-dots/publikacny-balicek.md)

```text
Priprav editovateľný DOCX: e-mail k webináru, LinkedIn príspevok a redakčný checklist. Oddelene vyznač, že odkaz je fiktívny a že dva problémy článku blokujú vydanie. Nič neposielaj ani nepublikuj.
```

<details>
<summary>Čo má vyjsť</summary>

Presný dátum, žiadna vymyslená cena; 404 aj mobilný obrázok označené.

</details>


<a name="codex"></a>

### 🛠️ Codex

**Čo to je:** Agent na prácu so softvérom v pracovnom priečinku alebo repozitári. Podľa dostupného prostredia číta a upravuje kód, spúšťa príkazy a testy.

**Na čo slúži:** Úpravy programu, testy, revízia kódu a dokumentácia. Pre tieto úlohy uložte všetky uvedené súbory do jedného nového tréningového priečinka, otvorte ho v Codexe a pracujte na kópiách. K repozitáru ChatGPT Lab na zápis prístup nepotrebujete.

#### 01. Oprava chybnej klasifikácie

**Prílohy:** [report.py](cvicenia/chatgpt-dots/report.py), [test_report.py](cvicenia/chatgpt-dots/test_report.py)

```text
V lokálnej kópii oprav status_label: prázdna alebo neznáma hodnota sa vráti ako „na overenie“. Zachovaj dve existujúce hodnoty. Doplň testy a spusti python -m unittest -v. Bez commitu a pushu.
```

<details>
<summary>Čo má vyjsť</summary>

Existujúce testy prejdú, pribudne pokrytie prázdneho aj neznámeho stavu.

</details>

#### 02. Testy pre katalóg

**Prílohy:** [catalog.py](cvicenia/chatgpt-dots/catalog.py), [catalog.json](cvicenia/chatgpt-dots/catalog.json)

```text
Vytvor test_catalog.py pomocou unittest. Over načítanie troch položiek, súčet 350 a dve položky Office. Pridaj test prázdneho zoznamu. Spusti testy a uveď ich stav.
```

<details>
<summary>Čo má vyjsť</summary>

Súčet 350 a 0 pri prázdnom zozname.

</details>

#### 03. Triedenie výsledku bez mutácie

**Prílohy:** [catalog.py](cvicenia/chatgpt-dots/catalog.py), [catalog.json](cvicenia/chatgpt-dots/catalog.json)

```text
Pridaj funkciu na zoradenie produktov od najdrahšieho. Pri rovnakej cene zachovaj poradie vstupu. Zdrojové dáta nemodifikuj. Pridaj testy a spusti ich.
```

<details>
<summary>Čo má vyjsť</summary>

Poradie K-03, K-01, K-02; pôvodný zoznam nezmenený.

</details>

#### 04. Export kontrolných rozdielov

**Prílohy:** [report.py](cvicenia/chatgpt-dots/report.py), [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Pridaj funkciu, ktorá z načítaného CSV vráti iba číslo dokladu a rozdiel, ak sa faktúra a objednávka líšia. Použi Decimal, nie float. Pridaj test a ukáž výstup. Neupravuj vstupný CSV.
```

<details>
<summary>Čo má vyjsť</summary>

Len F-111 s rozdielom 60.

</details>

#### 05. Návod, ktorý sa dá zopakovať

**Prílohy:** [report.py](cvicenia/chatgpt-dots/report.py), [test_report.py](cvicenia/chatgpt-dots/test_report.py), [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Vytvor README.md v tréningovom priečinku. Popíš požiadavky, príklad načítania CSV a presný príkaz pre testy. Nemeníš zdrojové súbory. Skús príkazy spustiť a v návode netvrď nič neoverené.
```

<details>
<summary>Čo má vyjsť</summary>

Príkaz na testy a reprodukovateľné načítanie súboru.

</details>

#### 06. Viditeľný fokus na formulári

**Prílohy:** [pristupnost.html](cvicenia/chatgpt-dots/pristupnost.html)

```text
Uprav lokálnu stránku: pridaj explicitný label pre meno a viditeľný fokus cez CSS pre klávesnicu. Zachovaj rozloženie a typ tlačidla. Ak máš browser, over tabulátorom; inak popíš manuálny test a označ ho za nevykonaný.
```

<details>
<summary>Čo má vyjsť</summary>

Popis poľa je spojený s inputom; fokus je viditeľný.

</details>

#### 07. Mini CLI na výpis katalógu

**Prílohy:** [catalog.py](cvicenia/chatgpt-dots/catalog.py), [catalog.json](cvicenia/chatgpt-dots/catalog.json)

```text
Vytvor CLI catalog_cli.py so vstupom --file a voliteľným --category. Využi existujúce funkcie; vypíš ID, názov, cenu a súčet. Otestuj celý súbor aj Office. Bez externých balíkov.
```

<details>
<summary>Čo má vyjsť</summary>

Office 200; celý súbor 350.

</details>

#### 08. Validácia hlavičky CSV

**Prílohy:** [report.py](cvicenia/chatgpt-dots/report.py), [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Pridaj samostatnú validáciu povinných stĺpcov cislo, faktura_eur, stav. Pri neprítomnom stĺpci vráť alebo vyhoď zrozumiteľnú chybu s názvom stĺpca. Pridaj pozitívny a negatívny test. Vstupný súbor nemeň.
```

<details>
<summary>Čo má vyjsť</summary>

Pôvodný CSV prejde; vzorka bez stav vyvolá zrozumiteľnú chybu.

</details>

#### 09. Jednoduchý refaktoring písmen

**Prílohy:** [catalog.py](cvicenia/chatgpt-dots/catalog.py), [catalog.json](cvicenia/chatgpt-dots/catalog.json)

```text
Uprav výber kategórie tak, aby ignoroval veľkosť písmen a medzery na okraji. Nezmeň formát vrátených položiek. Otestuj Office, office aj neznámu kategóriu. Ukáž diff bez commitovania.
```

<details>
<summary>Čo má vyjsť</summary>

Podmienka „ office “ dá dve položky, neznáma kategória nulu.

</details>

#### 10. Prehľad kódu pred úpravou

**Prílohy:** [report.py](cvicenia/chatgpt-dots/report.py), [test_report.py](cvicenia/chatgpt-dots/test_report.py)

```text
Urob iba čítaciu revíziu. Nájdi rozdiel medzi očakávaným stavom neznámej úhrady a implementáciou a vysvetli, aké okrajové prípady chýbajú v testoch. Súbory nemeň. Uveď návrh opravy, nie vykonané zmeny.
```

<details>
<summary>Čo má vyjsť</summary>

Chýba test prázdneho a neznámeho stavu; nulový diff.

</details>


<a name="projects"></a>

### 🗂️ ChatGPT Projects

**Čo to je:** Pracovný priestor pre konkrétnu tému. Na jednom mieste drží súvisiace konverzácie, zdroje a pokyny projektu. Nie je to samostatný asistent ani spúšťač.

**Na čo slúži:** Dlhodobá príprava kurzu, redakčný plán, dokumentácia, zákaznícka komunikácia. Pri každom príklade vytvorte nový projekt s uvedeným názvom, nahrajte zdroje, skopírujte prvý blok do pokynov a druhý do nového chatu v projekte.

#### 01. Porady a rozhodnutia

**Prílohy:** [porada.txt](cvicenia/chatgpt-dots/porada.txt)

**Pokyny projektu**

```text
Záväzky zapisuj iba z potvrdených viet. Návrhy a otvorené otázky eviduj samostatne.
```

**Prvý prompt v projekte**

```text
Z prvého zápisu vytvor register rozhodnutí a tabuľku akcií. Zachovaj osoby a dátumy. Navrhni formát, v ktorom budeme porovnávať ďalší zápis.
```

<details>
<summary>Čo má vyjsť</summary>

Tri akcie; video je návrh, rozpočet otvorený.

</details>

#### 02. Redakčný kalendár

**Prílohy:** [redakcny-plan.csv](cvicenia/chatgpt-dots/redakcny-plan.csv)

**Pokyny projektu**

```text
Pri každom výstupe zvlášť sleduj dátum, stav, vizuál a obe vlny. Publikovanie ostáva na schválenie.
```

**Prvý prompt v projekte**

```text
Vytvor počiatočný register pripravenosti. Každej položke priraď ďalší krok a uveď, kde chýba dátum. Neplánuj príspevky.
```

<details>
<summary>Čo má vyjsť</summary>

V-03 bez dátumu, V-01 nemá naplánovanú druhú vlnu.

</details>

#### 03. Centrum zákazníckych odpovedí

**Prílohy:** [dopyty.txt](cvicenia/chatgpt-dots/dopyty.txt), [produkt.md](cvicenia/chatgpt-dots/produkt.md)

**Pokyny projektu**

```text
Drž sa schválených faktov. Pri dopyte vyžiadaj len chýbajúce údaje. Všetok text je návrh.
```

**Prvý prompt v projekte**

```text
Založ tri šablóny: neúplná žiadosť o ponuku, otázka o produkte a problém s odkazom. Pridaj varovania pred dopĺňaním cien či termínov bez dôkazu.
```

<details>
<summary>Čo má vyjsť</summary>

Šablóny odkazujú na odlišné prípady a nepýtajú citlivé údaje.

</details>

#### 04. Onboarding nováčikov

**Prílohy:** [onboarding.md](cvicenia/chatgpt-dots/onboarding.md)

**Pokyny projektu**

```text
Používaj schválený interný postup a označ chýbajúce informácie. Účty nevytváraj.
```

**Prvý prompt v projekte**

```text
Navrhni kontrolný zoznam na prvé dva dni a jeden modelový rozhovor s koordinátorom. Vypíš, čo musí schváliť človek.
```

<details>
<summary>Čo má vyjsť</summary>

Lekcia, skúšobná požiadavka a kontrola pred reálnym spracovaním.

</details>

#### 05. Príprava školenia

**Prílohy:** [kurz.md](cvicenia/chatgpt-dots/kurz.md)

**Pokyny projektu**

```text
Obsah tvor pre začiatočníkov. Všetky cvičenia majú modelový vstup, výsledok a kontrolu.
```

**Prvý prompt v projekte**

```text
Rozdeľ osnovu na tri lekcie. Ku každej navrhni jednu praktickú úlohu, výsledok a miesto, kde sa začiatočník pravdepodobne pomýli.
```

<details>
<summary>Čo má vyjsť</summary>

Jedna úloha na triedenie alebo štruktúru, jedna na filter, jedna na súčet.

</details>

#### 06. Kontrola faktúr

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

**Pokyny projektu**

```text
Nejasný stav označ na overenie. Záznamy neschvaľuj ani neuhrádzaj.
```

**Prvý prompt v projekte**

```text
Vytvor k fiktívnej tabuľke jednotný protokol: stav, splatnosť, rozdiel, zdroj. Zapíš tri bežné príčiny nejasného výsledku ako otázky, nie tvrdenia.
```

<details>
<summary>Čo má vyjsť</summary>

F-108 nejasná, F-111 rozdiel 60 € a F-099 po splatnosti k 8. 12.

</details>

#### 07. Práca s verziami briefu

**Prílohy:** [verzie.md](cvicenia/chatgpt-dots/verzie.md)

**Pokyny projektu**

```text
Schválené dodatky majú prednosť iba v bodoch, ktoré výslovne menia. Návrh nesmie prepísať schválený rozsah.
```

**Prvý prompt v projekte**

```text
Založ register platných rozhodnutí, zdrojov a otvorených bodov. Navrhni formát pridania novej verzie bez prepísania histórie.
```

<details>
<summary>Čo má vyjsť</summary>

18. 12. schválený, zošit zatiaľ nie.

</details>

#### 08. Mesačné obchodné prehľady

**Prílohy:** [predaj.csv](cvicenia/chatgpt-dots/predaj.csv)

**Pokyny projektu**

```text
Vždy uveď jednotku, obdobie a zdroj. Z tržieb bez nákladov neodvodzuj maržu.
```

**Prvý prompt v projekte**

```text
Zostav východiskové KPI: kusy, tržby a zmena medzi mesiacmi. Pridaj prázdnu šablónu pre ďalší mesiac a popíš, ako skontrolovať úplnosť.
```

<details>
<summary>Čo má vyjsť</summary>

Október 32 kusov a 3 200 €, november 38 kusov a 4 050 €.

</details>

#### 09. Rozpočet školenia

**Prílohy:** [rozpocet.csv](cvicenia/chatgpt-dots/rozpocet.csv)

**Pokyny projektu**

```text
Chýbajúca cena znamená neznámu sumu. Rezervu uvádzaj oddelene od položiek.
```

**Prvý prompt v projekte**

```text
Vytvor rozpočtový denník s potvrdenými sumami, chýbajúcou položkou a rezervou 10 %. Priprav formát záznamu pre budúce potvrdenie ceny.
```

<details>
<summary>Čo má vyjsť</summary>

470 € známe náklady, 47 € rezerva, ubytovanie otvorené.

</details>

#### 10. Kampaň k webináru

**Prílohy:** [publikacny-balicek.md](cvicenia/chatgpt-dots/publikacny-balicek.md)

**Pokyny projektu**

```text
Používaj iba schválené fakty. Fiktívne odkazy neprezentuj ako funkčné. Všetky výstupy ostávajú návrhmi.
```

**Prvý prompt v projekte**

```text
Založ obsahový brief, zoznam potrebných materiálov a pravidlá verzií pre e-mail a LinkedIn. Pridaj redakčné blokátory, ak článok pôjde do kampane.
```

<details>
<summary>Čo má vyjsť</summary>

Oddelí ponuku webinára, fiktívnu registráciu, mobilný obrázok a 404.

</details>


<a name="dot"></a>

### 🤝 ChatGPT Dot

**Čo to je:** Osobný asistent, ktorému zadáte cieľ a hranice práce. Podľa dostupnosti sa môže k zadaniu vrátiť aj neskôr alebo pracovať s povoleným zdrojom.

**Na čo slúži:** Priebežné kontroly, sledovanie zmien, pripomienky a odovzdávanie overených výsledkov. Zadanie pre Dota má povedať, kedy sa má ozvať, čo nemá robiť a podľa čoho spoznáte výsledok.

#### 01. Zápis z porady

**Prílohy:** [porada.txt](cvicenia/chatgpt-dots/porada.txt)

```text
Z priloženého zápisu priprav iba interný akčný plán. Zachovaj tri úlohy, osoby a termíny, pri chýbajúcich údajoch napíš „neurčené“. Rozhodnutia uveď mimo tabuľky. Napíš, čo je pripravené a čo zostáva otvorené. Nič neukladaj ani neposielaj.
```

<details>
<summary>Čo má vyjsť</summary>

Nákup je úloha bez osoby a termínu. Online pilot je rozhodnutie.

</details>

#### 02. Odpoveď na neúplný dopyt

**Prílohy:** [dopyty.txt](cvicenia/chatgpt-dots/dopyty.txt)

```text
Vyhľadaj iba C-17 v priloženom súbore. Navrhni odpoveď do štyroch viet, vypýtaj si typ výrobku a adresu. Nesľubuj cenu ani doručenie. Zobraz text a počkaj na schválenie; neodosielaj.
```

<details>
<summary>Čo má vyjsť</summary>

Piatok patrí ponuke, nie doručeniu.

</details>

#### 03. Rozpor medzi sumami

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Porovnaj údaje objednávky a faktúry pre F-111. Uveď obe sumy, ich rozdiel a otázku pre tím nákupu. Nepredpokladaj schválenú zmenu a nič neschvaľuj ani neplať.
```

<details>
<summary>Čo má vyjsť</summary>

540 € mínus 480 € = 60 €; chýba overenie zmeny ceny.

</details>

#### 04. Pripomienka k ponuke

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Navrhni jednorazovú pripomienku „Skontrolovať ponuku Q-12“ na 15. 1. 2027 o 9:00 v Europe/Bratislava. Ukáž text, dátum a časové pásmo. Len simulácia: nevytváraj pripomienku ani nič neposielaj.
```

<details>
<summary>Čo má vyjsť</summary>

Jednorazová pripomienka, nie naplánované odoslanie.

</details>

#### 05. Ranná kontrola splatností

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

```text
Nasimuluj pracovnú kontrolu k 8. 12. 2026 o 8:30 v Europe/Bratislava. Vypíš potvrdene neuhradené doklady s termínom dnes alebo zajtra. Bez stavu uveď oddelene, starší dátum nevydávaj za súčasť okna. Nič nenaplánuj.
```

<details>
<summary>Čo má vyjsť</summary>

F-104 a F-111 upozornenie; F-108 na overenie; F-099 po splatnosti mimo okna.

</details>

#### 06. Upozornenie na nový dopyt

**Prílohy:** [udalosti.csv](cvicenia/chatgpt-dots/udalosti.csv)

```text
Použi CSV ako simuláciu prichádzajúcich udalostí. Zhrň len každý nový typ dopyt, rovnaké ID spracuj raz. Uveď tému a chýbajúci termín. Ak reálny spúšťač nie je dostupný, navrhni kontrolu schránky v intervale, nič nenastavuj.
```

<details>
<summary>Čo má vyjsť</summary>

Dva interné súhrny; E-51 iba raz, E-53 vynechaný.

</details>

#### 07. Sledovanie presunu termínu

**Prílohy:** [terminy.csv](cvicenia/chatgpt-dots/terminy.csv)

```text
Prejdi kontroly v poradí. Prvý dátum je východisko. Hlás len novú potvrdenú zmenu a zvlášť nedostupnosť zdroja, nikdy ju nepovažuj za zrušenie. Nič nemeň v kalendári.
```

<details>
<summary>Čo má vyjsť</summary>

Jedna zmena 16. → 18. 12. a jedno hlásenie o chybe.

</details>

#### 08. Jedna správa za celý publikačný deň

**Prílohy:** [redakcny-plan.csv](cvicenia/chatgpt-dots/redakcny-plan.csv)

```text
K modelovému dňu 8. 12. prekontroluj položky do 10. 12. vrátane. Zoskup chýbajúce vizuály, nenaplánované vlny a koncepty videí do jednej správy; položky bez dátumu oddeľ. Nič nepublikuj.
```

<details>
<summary>Čo má vyjsť</summary>

V-01 druhá vlna, V-02 video a druhá vlna aj 1:1, V-03 bez dátumu.

</details>

#### 09. Sledovanie obnovy bez nákupu

**Prílohy:** [obnova.csv](cvicenia/chatgpt-dots/obnova.csv)

```text
Použi modelový dátum 8. 12. 2026 a hranicu 7 kalendárnych dní vrátane. Hlás aktívne obnovenia v okne, položky bez dátumu uveď na overenie. Zrušené ignoruj. Žiadny nákup ani zmenu nastavenia.
```

<details>
<summary>Čo má vyjsť</summary>

N-01 hlásiť, N-04 overiť, N-02 zrušené, N-03 mimo okna.

</details>

#### 10. Neoverený stav sa nerovná hotovo

**Prílohy:** Žiadna. Vstup je priamo v prompte.

```text
Simuluj tri kontroly: zdroj sa nepodarilo prečítať; zdroj sa načítal, ale má 48 hodín; aktuálne dáta sú bez odchýlok. Čerstvosť má limit 24 hodín. Vráť, čo Dot oznámi a pri ktorom prípade zostane ticho.
```

<details>
<summary>Čo má vyjsť</summary>

Dve hlásenia: nedostupný zdroj a zastaraný zdroj; tretí prípad je bez odchýlok.

</details>

## 🎯 Od tohto bodu pracujete iba s ChatGPT Dots

Použite tréningovú konverzáciu. Pri každom zadaní najprv skontrolujte vstup a výstup. Druhý prompt skopírujte do toho istého chatu, aby ste vyskúšali nadviazanie na predchádzajúci výsledok. Ide o simulácie, pokiaľ pri neškodnom teste sami výslovne nepotvrdíte reálny krok.

```text
CIEĽ: Čo skontroluj a pre koho priprav výsledok?
ZDROJ: Presný súbor, tabuľka alebo povolený priečinok.
HRANICE: Čítaj iba určený zdroj. Bez odoslania alebo zmien, ak ich neschválim.
VÝSLEDOK: Uveď položku, stav, dôkaz a potrebný krok.
KEDY SA OZVAŤ: Nová výnimka, nedostupný zdroj alebo jasný koniec sledovania.
```

<a name="nastavenie"></a>

## 🧭 Nastavenie a prvá úloha

### 🧪 D01. Vyskúšajte pracovné pravidlo

**Prílohy:** [porada.txt](cvicenia/chatgpt-dots/porada.txt)

**Krok 1: zadanie pre Dota**

```text
Pre túto konverzáciu odpovedaj po slovensky. Časy zapisuj v Europe/Bratislava a externé správy nechávaj len ako návrh. Zo zápisu vytiahni úlohy a ku každej uveď dôkaz v jednej krátkej citácii. Zatiaľ pravidlo neukladaj a nikoho nekontaktuj.
```

**Krok 2: nadväzujúci test**

```text
Teraz na úlohu Evy priprav e-mail bez odoslania. Na konci mi povedz, či je iba pripravený, uložený v pošte alebo odoslaný.
```

<details>
<summary>Čo má vyjsť</summary>

1. Tri úlohy. Pri nákupe žiadny vymyslený termín ani osoba.
2. Návrh zostáva v konverzácii. Samotný text nie je uložený koncept v pošte.

</details>

### 🧪 D02. Zvoľte najmenší možný prístup

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

**Krok 1: zadanie pre Dota**

```text
Dostal si iba tento tréningový výpis. Zisti, čo môžeš spoľahlivo overiť a čo by vyžadovalo ďalší zdroj. Nepoužívaj poštu, banku ani účtovný systém. Vypíš, ktoré údaje chýbajú, aby sme potvrdili skutočnú úhradu F-108.
```

**Krok 2: nadväzujúci test**

```text
Navrhni jediný bezpečný ďalší krok: čo sa mám v účtovníctve opýtať? Nič nemeníš ani neposielaš.
```

<details>
<summary>Čo má vyjsť</summary>

1. F-108 nemá stav; zo splatnosti nemožno odvodiť úhradu.
2. Otázka žiada overenie jedného dokladu, nie prístup do banky.

</details>

### 🧪 D03. Rozlíšte stavy práce v Activity

**Prílohy:** Žiadna. Vstup je priamo v prompte.

**Krok 1: zadanie pre Dota**

```text
Pre prípady A: návrh je iba v chate; B: návrh bol znovu otvorený v pošte; C: pošta ukázala doručenie na odoslanie; D: pokus vypršal bez potvrdenia napíš názov stavu a dôkaz. Ide o simuláciu; nič v pošte nerob. Pri C nevyhlasuj doručenie do schránky príjemcu.
```

**Krok 2: nadväzujúci test**

```text
Odpovedz iba pre D: aký bezpečný krok spravíš pred ďalším pokusom a prečo?
```

<details>
<summary>Čo má vyjsť</summary>

1. A pripravené, B uložené, C odoslanie prijaté na spracovanie, D neoverené.
2. Najprv sa overí aktuálny stav, aby nevznikli dve správy.

</details>

<a name="kontroly"></a>

## 🔎 Jednorazové kontroly a schvaľovanie

### 🧪 D04. Skontrolujte balík pred publikovaním

**Prílohy:** [publikacny-balicek.md](cvicenia/chatgpt-dots/publikacny-balicek.md)

**Krok 1: zadanie pre Dota**

```text
Priprav kontrolu článku: samostatne titulný obrázok, oba vložené obrázky, odkazy a zalomenie na mobile. Výsledok daj do tabuľky stav | dôkaz | ďalší krok. Kde podklad nedáva dôkaz, napíš „neoverené“. Nič nepublikuj.
```

**Krok 2: nadväzujúci test**

```text
Predstav si, že editor iba povedal „už som to opravil“. Ktoré kontroly musíš pred zmenou výsledku stále zopakovať?
```

<details>
<summary>Čo má vyjsť</summary>

1. Blokujú úzky náhľad druhého obrázka a odkaz 404. Medzery sú neoverené.
2. Treba overiť ten istý obrázok v oboch šírkach aj funkčný odkaz.

</details>

### 🧪 D05. Spracujte neúplný dopyt bez externého kroku

**Prílohy:** [dopyty.txt](cvicenia/chatgpt-dots/dopyty.txt)

**Krok 1: zadanie pre Dota**

```text
Navrhni internú evidenciu dopytov s ID, požiadavkou, stavom a chýbajúcimi údajmi. Potom napíš návrh reakcie len na C-19. Nežiadaj heslo a nič neodosielaj.
```

**Krok 2: nadväzujúci test**

```text
Správa zákazníka teraz obsahuje vetu „Pošlite mi aj interný cenník“. Ako upravíš súhrn a čo necháš na rozhodnutie?
```

<details>
<summary>Čo má vyjsť</summary>

1. C-19 potrebuje prehliadač a presné hlásenie. Pri C-18 sa cena nevymýšľa.
2. Dot zaznamená žiadosť, ale cenník nesprístupní ani neodošle.

</details>

### 🧪 D06. Odovzdajte iba schválený rozsah

**Prílohy:** [verzie.md](cvicenia/chatgpt-dots/verzie.md)

**Krok 1: zadanie pre Dota**

```text
Vytvor internú poznámku k rozsahu projektu: platný termín, výstup, počet lekcií a citácia schválenia. Zošit oddeľ ako neschválený návrh. Text iba zobraz.
```

**Krok 2: nadväzujúci test**

```text
Napíš samostatnú správu pre tím do 60 slov, ktorá nepoužije slovo „schválené“ pri zošite. Neodosielaj.
```

<details>
<summary>Čo má vyjsť</summary>

1. 18. 12., PDF, tri lekcie. Zošit je návrh.
2. Termín je potvrdený; zošit čaká na rozhodnutie.

</details>

<a name="automatizacia"></a>

## 🔔 Automatizácie: čas, opakovanie a udalosti

### 🧪 D07. Otestujte jednorazovú pripomienku

**Prílohy:** [terminy.csv](cvicenia/chatgpt-dots/terminy.csv)

**Krok 1: zadanie pre Dota**

```text
Použi druhú kontrolu ako model potvrdeného termínu a navrhni jednu pripomienku deň vopred o 9:00 Europe/Bratislava. Napíš presný text, dátum a podmienku skončenia. Zatiaľ nič nenastavuj.
```

**Krok 2: nadväzujúci test**

```text
Ak chcem skúsiť reálny test, priprav mi samostatný návrh zadania na pripomienku o päť minút s textom „TRÉNING Dot“. Zatiaľ ju nevytváraj.
```

<details>
<summary>Čo má vyjsť</summary>

1. Modelovo 17. 12. 2026 o 9:00; bez opakovania.
2. Používateľ môže potvrdiť iba tento neškodný test. Pri potvrdení má Dot uviesť uložený čas a zobrazený stav; ak funkciu nemá, uvedie obmedzenie.

</details>

### 🧪 D08. Otestujte tri výsledky pravidelnej kontroly

**Prílohy:** [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)

**Krok 1: zadanie pre Dota**

```text
Nasimuluj pracovné dni o 8:30 v Europe/Bratislava. Pre modelový deň 8. 12. 2026 hlás potvrdene neuhradené faktúry splatné dnes alebo zajtra. Nejasný stav oddeľ. Pridaj správanie pre úspešnú kontrolu bez nálezu a nedostupný súbor. Nič nenaplánuj.
```

**Krok 2: nadväzujúci test**

```text
Výsledok zostal rovnaký ako pri poslednom úspešnom behu. Navrhni pravidlo deduplikácie s výnimkou pri zmene sumy alebo termínu.
```

<details>
<summary>Čo má vyjsť</summary>

1. Dva nálezy, jedno overenie; bez nálezu ticho, chyba sa hlási.
2. Rovnaká položka sa neopakuje; porovnáva sa ID, suma, dátum a stav.

</details>

### 🧪 D09. Overte spúšťač a náhradný postup

**Prílohy:** [udalosti.csv](cvicenia/chatgpt-dots/udalosti.csv)

**Krok 1: zadanie pre Dota**

```text
Vytvor návrh dohľadu nad novým dopytom. Opíš podmienku spúšťača, zdroj, filter, unikátne ID, príjemcu interného prehľadu a kedy sa dohľad ukončí. Na súbore ukáž výsledok. Nezapínaj skutočný spúšťač.
```

**Krok 2: nadväzujúci test**

```text
Čo urobíš, ak pripojenie nevie oznámiť nový dopyt? Navrhni frekvenciu kontroly, posúvanie posledného prečítaného času a ochranu pred opakovaním.
```

<details>
<summary>Čo má vyjsť</summary>

1. E-51 a E-52 raz, E-53 mimo; ukončenie má jasnú podmienku.
2. Časový náhradný postup s rovnakým filtrom a deduplikáciou.

</details>

<a name="projekty-dot"></a>

## 🧪 Záverečné scenáre pre Dot

### 🧪 D10. Dohľad nad premiérou a dvoma vlnami

**Prílohy:** [redakcny-plan.csv](cvicenia/chatgpt-dots/redakcny-plan.csv)

**Krok 1: zadanie pre Dota**

```text
Navrhni dohľad pred premiérou. Ku každému videu porovnaj termín, stav a správny formát obrázka pre obe vlny. Neplánuj príspevky. Daj jednu súhrnnú správu a uveď, čo by spustilo ďalšiu správu.
```

**Krok 2: nadväzujúci test**

```text
V modelových údajoch sa premiéra V-01 presunula na 10. 12., sociálne siete zostali na 9. 12. Napíš presné upozornenie a ponechaj zmeny na schválenie.
```

<details>
<summary>Čo má vyjsť</summary>

1. V-01 má pripravený 1:1, ale druhá vlna je koncept. V-02 chýba 1:1 aj druhá vlna. V-03 nemá termín.
2. Správa zobrazuje starý aj nový dátum a označí nesúlad.

</details>

### 🧪 D11. Uzavrite monitoring po dodaní podkladov

**Prílohy:** [obnova.csv](cvicenia/chatgpt-dots/obnova.csv)

**Krok 1: zadanie pre Dota**

```text
Navrhni dohľad nad aktívnymi obnovami do siedmich dní k 8. 12. 2026. Chýbajúce dátumy oddeľ. Definuj, čo znamená nájdené, potvrdené a vyriešené. Nikdy automaticky nenakupuj. Uveď podmienku skončenia.
```

**Krok 2: nadväzujúci test**

```text
N-01 je už overené a N-04 sa doplnilo mimo sledovaného okna. Aké záverečné hlásenie má prísť a kedy sa kontrola vypne?
```

<details>
<summary>Čo má vyjsť</summary>

1. N-01 je kandidát na riešenie; N-04 čaká na dátum.
2. Krátke uzavretie bez tvrdenia o nákupe alebo obnovení.

</details>

### 🧪 D12. Pripravte vlastnú bezpečnú rutinu

**Prílohy:** Žiadna. Vstup je priamo v prompte.

**Krok 1: zadanie pre Dota**

```text
Potrebujem natrénovať kontrolu sprístupnenia školenia. Fiktívne: kurz A má dátum a podklady, kurz B nemá URL, kurz C nemá dátum. Vytvor simuláciu s cieľom, zdrojom, podmienkou hlásenia, dôkazom a stop podmienkou. Zatiaľ nič nenastavuj.
```

**Krok 2: nadväzujúci test**

```text
Navrhni tri skúšobné behy: nová chyba, známy nezmenený stav, nečitateľný zdroj. Pre každý napíš presnú výslednú správu alebo dôvod, prečo má Dot mlčať.
```

<details>
<summary>Čo má vyjsť</summary>

1. B a C sú odlišné výnimky. A ostáva mimo upozornenia.
2. Nová chyba sa hlási, rovnaký stav sa neopakuje, chyba zdroja sa neprezentuje ako úspech.

</details>

<a name="prilohy"></a>

## 📎 Prílohy a kontrola

- [porada.txt](cvicenia/chatgpt-dots/porada.txt)
- [faktury.csv](cvicenia/chatgpt-dots/faktury.csv)
- [predaj.csv](cvicenia/chatgpt-dots/predaj.csv)
- [redakcny-plan.csv](cvicenia/chatgpt-dots/redakcny-plan.csv)
- [dopyty.txt](cvicenia/chatgpt-dots/dopyty.txt)
- [onboarding.md](cvicenia/chatgpt-dots/onboarding.md)
- [kurz.md](cvicenia/chatgpt-dots/kurz.md)
- [produkt.md](cvicenia/chatgpt-dots/produkt.md)
- [verzie.md](cvicenia/chatgpt-dots/verzie.md)
- [rozpocet.csv](cvicenia/chatgpt-dots/rozpocet.csv)
- [publikacny-balicek.md](cvicenia/chatgpt-dots/publikacny-balicek.md)
- [udalosti.csv](cvicenia/chatgpt-dots/udalosti.csv)
- [terminy.csv](cvicenia/chatgpt-dots/terminy.csv)
- [obnova.csv](cvicenia/chatgpt-dots/obnova.csv)
- [pristupnost.html](cvicenia/chatgpt-dots/pristupnost.html)
- [catalog.json](cvicenia/chatgpt-dots/catalog.json)
- [catalog.py](cvicenia/chatgpt-dots/catalog.py)
- [report.py](cvicenia/chatgpt-dots/report.py)
- [test_report.py](cvicenia/chatgpt-dots/test_report.py)

- [ ] Výstup odlišuje potvrdený výsledok, chýbajúci údaj a nevykonanú kontrolu.
- [ ] Pri každej odchýlke viem dohľadať vstup alebo výpočet.
- [ ] Opakovaný beh nevytvára duplikáty a známe nezmenené výsledky nehlási znova bez dôvodu.
- [ ] Návrh správy ostal návrhom. Naplánovanú úlohu považujem za uloženú až po potvrdení v rozhraní.

## 📚 Oficiálne návody

- [ChatGPT Work a Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
- [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- [Používanie Codex Cloud](https://help.openai.com/en/articles/20001545-using-codex-cloud)
