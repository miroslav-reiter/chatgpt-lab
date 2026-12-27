# ⌨️ ChatGPT Codex - Slash Commands a Pracovné Režimy

Praktický návod na ovládanie ChatGPT Codex pomocou príkazov začínajúcich lomkou, plánovanie práce a riadenie dlhších úloh. Nadväzuje na [ChatGPT Codex a Vibe Coding](ChatGPT_Codex.md).

> Stav podľa oficiálnej dokumentácie OpenAI dostupnej 27. decembra 2026. Funkcie závisia od konkrétnej aplikácie, modelu, účtu, verzie, pracovného prostredia a oprávnení. Nie každý príkaz je prítomný v každom rozhraní.

## 🧭 Čo je Command Palette

Command Palette je ponuka príkazov, ktorou rýchlo meníte pracovný režim, spúšťate nástroje a spravujete kontext konverzácie. Nejde o príkazový riadok operačného systému.

V desktopovej aplikácii ChatGPT otvorte Codex, vyberte projekt a prostredie. Potom vo vstupnom poli napíšte `/`, vyberte požadovaný príkaz a podľa potreby doplňte zadanie. Všeobecnú ponuku príkazov aplikácie otvára aj `Ctrl + Shift + P` alebo `Ctrl + K` vo Windowse, resp. `Cmd + Shift + P` alebo `Cmd + K` v macOS. Ponuka aplikácie a ponuka príkazov vo vstupnom poli nie sú totožné.

| Prostredie | Spôsob používania |
|---|---|
| 🖥️ ChatGPT desktop / Codex | Vo vstupnom poli napíšte `/`; vyberajte len príkazy z reálne zobrazenej ponuky. |
| 💻 Codex CLI | Spustite nainštalovaný `codex` v termináli a až v jeho interaktívnej relácii zadajte slash príkaz. |
| 🧑‍💻 Codex IDE extension | Používajte ponuku danej verzie doplnku; niektoré príkazy a režimy sa líšia. |
| 🌐 ChatGPT web | Má vlastnú ponuku vo vstupnom poli. Nie je to úplná desktopová ani CLI sada príkazov Codex. |
| 📱 Remote | Pri podporovanom pripojení možno z mobilu riadiť rozpracovanú úlohu, schvaľovať kroky a kontrolovať výsledky. Dostupnosť príkazov závisí od hostiteľa. |

## 📋 Prehľad skutočných desktopových príkazov

| Príkaz | Účel | Kedy je užitočný |
|---|---|---|
| 🎯 `/goal` | Zapne Persistent mode na podporovaných modeloch; inak Goal mode | Dlhá úloha s jasným výsledkom a kontrolou |
| ♾️ `/persistent` | Zapne Persistent mode na podporovaných modeloch | Iteratívne vykonávanie a pokračovanie medzi etapami |
| 🗺️ `/plan` | Zapne alebo vypne Plan mode | Pri rizikovom, komplexnom alebo nejasnom zadaní |
| 📦 `/compact` | Zredukuje pracovný kontext aktuálneho četu | Pri dlhej konverzácii, keď je vhodné udržať podstatné informácie |
| 🔍 `/review` | Kontrola kódu a zmien oproti zvolenej vetve | Pred integráciou zmien do hlavnej vetvy |
| 📊 `/status` | Ukáže identifikáciu četu, kontext a limity | Pred dlhším behom alebo pri diagnostike |
| 🔀 `/fork` | Vytvorí nový lokálny čet alebo worktree z aktuálneho četu | Experiment bez narušenia pôvodného pracovného smeru |
| 💬 `/side` | Dočasný vedľajší čet | Otázka k návrhu alebo chybe bez odklonu hlavnej úlohy |
| 📁 `/project` | Výber projektu pre nové čety | Zmena pracovného kontextu |
| 🖥️ `/local` | Práca vo zvolenom lokálnom projekte | Lokálne zdrojové súbory a existujúci checkout |
| ☁️ `/cloud`, `/cloud-environment` | Cloudové vykonávanie a výber prostredia, ak je podporované | Oddelené vývojové prostredie |
| 🌿 `/worktree` | Práca v novom Git worktree | Izolácia nezávislej zmeny |
| 🧠 `/model`, `/reasoning` | Výber modelu a úrovne uvažovania podľa dostupnosti | Prispôsobenie náročnosti úlohy |
| ⚡ `/fast` | Dostupný rýchlejší typ služby zapne alebo vypne | Interaktívne iterácie, ak ho model a účet podporujú |
| 🧩 `/mcp` | Zobrazí pripojené MCP servery | Kontrola dostupnosti externých nástrojov |
| 📜 `/init` | Vytvorí základ návrhu súboru AGENTS.md | Prvotné nastavenie projektových pravidiel |
| 🧠 `/memories` | Nastavenie používania alebo tvorby pamäte, ak je dostupná | Prispôsobenie budúcej spolupráce |
| 💻 `/ide-context` | Prepína zdieľanie IDE kontextu | Práca s otvorenými súbormi v IDE |
| ➕ `/new`, `/chat` | Nový čet; samostatný čet bez projektu podľa dostupnosti | Nová, nesúvisiaca téma |
| 📌 `/pin`, `/rename`, `/archive` | Organizácia četov | Správa práce a rozpracovaných projektov |
| 📈 `/usage` | Otvorí nastavenia spotreby, ak sú dostupné | Kontrola limitov účtu |
| 💡 `/feedback` | Dialóg spätnej väzby k produktu | Nahlásenie technického problému |
| ✅ `/approve` | Jedno schválené opakovanie nedávno zamietnutého kroku automatického hodnotenia, ak je dostupné | Iba keď rozumiete zamietnutému kroku a výslovne ho chcete povoliť |
| 🐾 `/pet` | Zobrazí alebo skryje desktopového spoločníka | Prispôsobenie rozhrania |

Zoznam vychádza z [referencie desktopových slash príkazov](https://learn.chatgpt.com/docs/reference/slash-commands). Niektoré inštalácie môžu mať ďalšie príkazy, zapnuté skilly alebo používateľské prompty. Samotné napísanie neznámeho príkazu negarantuje spustenie funkcie. V [dokumentácii Codex CLI](https://developers.openai.com/codex/cli/slash-commands) nájdete samostatný katalóg terminálových príkazov a parametrov.

### 🧭 Ako spolu súvisia príkazy a režimy

Nasledujúca schéma ukazuje možnosti pracovného postupu. Nejde o povinnú sériu príkazov. Pri jednoduchom zadaní môžete začať rovno bežným dopytom; pri komplexnej práci si najprv vyjasnite plán.

```mermaid
flowchart TD
    A["Projekt a zámer"] --> B{"Je potrebné plánovanie?"}
    B -->|Áno| P["/plan - rozbor a návrh"]
    B -->|Nie| C{"Rozsah a oprávnenia jasné?"}
    P --> R["Kontrola návrhu človekom"]
    R -->|Treba spresniť| P
    R -->|Schválené| C
    C -->|Nie| Q["Upresniť alebo počkať na súhlas"]
    Q --> C
    C -->|Áno| M{"Typ práce a dostupný model"}
    M -->|Krátka úloha| N["Bežný dopyt"]
    M -->|Goal mode| G["/goal - spravovaný cieľ"]
    M -->|Persistent podporovaný| T["/goal alebo /persistent"]
    N --> E["Vykonať schválený krok"]
    G --> E
    T --> E
    E --> V["Testy a kontrola výsledku"]
    V -->|Treba opravu| C
    V -->|Kód na kontrolu| K["/review - kontrola diffu"]
    K --> V
    V -->|Kritériá splnené| F["Odovzdať dôkazy"]
    E -. Voliteľný stav .-> S["/status"]
    E -. Dlhý kontext .-> H["Checkpoint + /compact"]
    H -. Pokračovanie .-> E
    E -. Vedľajšia otázka .-> I["/side"]
    E -. Nezávislý experiment .-> J["/fork alebo /worktree"]
    classDef task fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef mode fill:#f1e7ff,stroke:#6742a3,color:#172033,stroke-width:2px;
    classDef final fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef decision fill:#fff3dc,stroke:#9b6b16,color:#172033,stroke-width:2px;
    class A,P,R,Q,N,E,V,K,S,H,I,J task;
    class G,T mode;
    class B,C,M decision;
    class F final;
```

**Dôležité:** /plan navrhuje postup; /review kontroluje kód alebo diff, preto nie je náhradou ľudského schválenia plánu. /side ani /fork nie sú podmienkou hlavného behu. Pred každým novým rizikovým krokom platí existujúca politika oprávnení.

## 🎯 Goal mode - riadenie podľa cieľa

Cieľ nie je iba všeobecné zadanie. Definuje konkrétny stav, ku ktorému sa Codex vracia počas dlhšej práce. Goal mode sa hodí, keď výsledok vyžaduje viac iterácií, analýzu výstupov, opravy a opakované overovanie. Pred začiatkom sa dohodnite na merateľných kritériách.

Dobrý cieľ obsahuje:

- **Výsledok:** čo má fungovať alebo byť vytvorené.
- **Kontext a zdroje:** ktorý projekt, vetva, súbor alebo dokument je rozhodujúci.
- **Hranice:** čo sa nesmie meniť a na aký krok treba súhlas.
- **Podmienky dokončenia:** ktoré testy, výstupy alebo merania preukážu úspech.
- **Postup pri blokovaní:** čo presne má agent nahlásiť, ak nemá dáta alebo oprávnenia.

V desktopovom Codexe najprv skontrolujte, či `/goal` spúšťa Goal mode, alebo Persistent mode. V klasickom Goal mode sledujte stav v indikátore nad vstupným poľom a používajte jeho ovládacie prvky na pozastavenie, pokračovanie, úpravu alebo zrušenie cieľa. Pri podporovanom Persistent mode je význam iný, pozri nasledujúcu sekciu.

### 💻 Správa cieľa v interaktívnom Codex CLI

| Príkaz | Použitie |
|---|---|
| `/goal <cieľ>` | Urči cieľ v aktuálnej relácii CLI |
| `/goal` | Pozri aktuálny cieľ a jeho stav |
| `/goal pause` | Pozastav sledovanie cieľa |
| `/goal edit` | Zmeň požiadavky cieľa |
| `/goal resume` | Pokračuj s pozastaveným cieľom |
| `/goal clear` | Odstráň cieľ z relácie; nevykoná návrat vykonaných zmien |

Posledných päť riadkov je syntax CLI, nie univerzálna syntax desktopového režimu. Pri väčšej úlohe odkazujte na súbor s akceptačnými kritériami a rešpektujte limit dĺžky cieľa (Cookbook uvádza 4 000 znakov pre interaktívne CLI). Podrobnosti nájdete v [praktickom návode OpenAI o cieľoch Codexu](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex).

### 🧪 Praktický dopyt 1 - oprava importu dát

Aktivujte `/goal`, potom vložte. Na praktické cvičenie stiahnite [testovací CSV import objednávok](examples/slash-commands/orders-import.csv) a [pravidlá importu a očakávané výsledky](examples/slash-commands/README.md#test-importu-objednávok).

```text
Cieľ:
Oprav import objednávok z CSV tak, aby spoľahlivo spracovával všetky schválené dátové varianty.

Kontext a zdroje:
Pracuj iba v otvorenom testovacom projekte. Použi examples/slash-commands/orders-import.csv, pravidlá z examples/slash-commands/README.md a aktuálne regresné testy. Najprv identifikuj skutočnú príčinu chybného importu.

Podmienky:
Zachovaj kompatibilitu so súčasným dátovým formátom. Nepoužívaj produkčné údaje, nemeň databázovú schému ani závislosti bez môjho schválenia.

Dokončenie:
Existujúce testy prechádzajú a doplnené regresné testy pokrývajú neúplný riadok, chýbajúcu povinnú hodnotu, nesprávny typ a duplicitu. Výsledný report uvedie počet úspešných a zamietnutých riadkov s dôvodom. Prilož súhrn zmien a výsledky skutočne vykonaných testov. Nevykonávaj push ani nasadenie.
```

### 🧪 Praktický dopyt 2 - optimalizácia analytického reportu

Testovací vstup: [mesačné údaje o predaji](examples/slash-commands/monthly-sales.csv) a [výpočtové pravidlá](examples/slash-commands/README.md#report-a-dashboard).

```text
Cieľ:
Zrýchli generovanie mesačného analytického reportu bez zmeny vecnej správnosti údajov a verejného formátu výstupu.

Kontext:
V repozitári nájdeš aktuálny report a testy výpočtov. Použi testovacie dáta examples/slash-commands/monthly-sales.csv a pravidlá z examples/slash-commands/README.md. Najprv zmeraj východiskové časy na rovnakej testovacej množine. Navrhni a otestuj najmenšiu zmenu, ktorá odstráni zistené úzke miesto.

Dokončenie:
Porovnaj opakované merania pred a po zmene, zachovaj očakávané finančné súčty a skontroluj export. Cieľom je aspoň 20 % zlepšenie mediánu času, pokiaľ je dosiahnuteľné bez poškodenia kvality. Limity a prostredie merania zdokumentuj.

Hranice:
Nemeň produkčný systém, API, autentifikáciu ani bezpečnostné nastavenia. Ak cieľ nedosiahneš na dostupných dátach, uveď presný dôvod a ďalší bezpečný krok. Zmeny nepublikuj bez schválenia.
```

## ♾️ Persistent Mode - priebežná práca bez opakovaného zadávania

Persistent Mode je pracovný režim pre dlhšie úlohy v desktopovom Codexe. Po zadaní výsledku môže Codex pokračovať v jednej rozpracovanej relácii cez viac etáp, skúšať v povolenom rozsahu ďalšie zlepšenia a reagovať na spätnú väzbu, bez toho, aby ste museli každú etapu znova spúšťať. Je užitočný najmä vtedy, keď ďalší krok závisí od zistení z predchádzajúceho testu alebo kontroly.

Nie je to časový plánovač, ďalší používateľský účet ani samostatný objekt Goal na spravovanie. Na podporovanom modeli príkazy `/goal` a `/persistent` zapínajú rovnaký režim. Codex sa riadi zadaním v priebehu jedného pokračujúceho ťahu. Samostatný spravovaný cieľ s panelom pozastavenia, úpravy a vymazania patrí klasickému Goal mode.

### 🔎 Dostupnosť a zapnutie

Podľa [Long-running work v dokumentácii OpenAI](https://learn.chatgpt.com/docs/long-running-work?surface=app) je pre dokumentovaný desktopový postup podporovaný model **GPT-6.3 Astra**. Dostupnosť závisí od účtu, modelu a aktualizácie aplikácie. Funkcia je predvolene vypnutá.

1. V desktopovej aplikácii ChatGPT otvorte **Settings > General** a povoľte **Persistent mode**, ak túto položku máte.
2. Vráťte sa do konkrétneho Codex četu. Vo výbere modelu vyberte GPT-6.3 Astra, ak je dostupný.
3. Aktivujte symbol ∞ pri ovládaní úrovne uvažovania alebo zadajte `/persistent` či `/goal` v ponuke lomkových príkazov. Skontrolujte, či výber skutočne zobrazuje Persistent.
4. Zadajte cieľ, podklady, hranice, kritériá dokončenia a podmienku zastavenia. Pri aktívnom režime má úroveň uvažovania pevné nastavenie.
5. Keď funkcia nie je dostupná, použite klasický Goal mode na podporovanom rozhraní alebo bežné zadanie s jasným výsledkom.

| Prostredie | Overený postup |
|---|---|
| 🖥️ ChatGPT desktop / Codex | Persistent mode pri podporovanom modeli a zapnutej funkcii; inak `/goal` pre Goal mode |
| 💻 Codex CLI | `/goal` pre spravovaný cieľ v interaktívnej relácii; nepoužívajte desktopový postup ∞ ako univerzálnu CLI syntax |
| 🧑‍💻 Codex IDE extension | `/goal` pre cieľ v otvorenom pracovnom priestore |
| 🌐 ChatGPT web | Dlhšie zadanie s výsledkom, hranicami a kritériami v tom istom čete; dokumentácia nepotvrdzuje desktopový Persistent mode v tomto rozhraní |

### 🔁 Životný cyklus a riadenie práce

| Stav alebo fáza | Čo sa deje | Vaša úloha |
|---|---|---|
| 🟢 Začiatok | Codex má zadanie a jasné hranice | Skontrolujte model, projekt, oprávnenia a merateľný výsledok |
| ⚙️ Práca | Spracúva etapy, kontroluje výstupy a môže skúšať ďalšie iterácie | Sledujte dôkazy, nie iba počet vykonaných krokov |
| 💬 Spätná väzba | Doplňujúca správa môže upraviť ďalšie kroky bez nového hlavného zadania | Uveďte presnú korekciu a či sa má zvyšok práce zachovať |
| ⏸️ Rozhodnutie | Ak krok vyžaduje súhlas, Codex musí zachovať pravidlá oprávnení | Prečítajte si konkrétnu žiadosť; nepotvrdzujte nejasný alebo širší zásah |
| 🛌 Resting | Pri úlohe, ktorá čaká na nové vstupy, režim môže byť medzi kontrolami neaktívny | Určite, čo sledovať, aká zmena je relevantná a kedy čakanie skončiť |
| ✅ Ukončenie | Agent odovzdá výsledok alebo nahlási blokovanie | Porovnajte dôkazy s kritériami a ukončite neúčelné ďalšie iterácie |

Vo fáze Resting sa podľa dokumentácie nečerpajú modelové tokeny počas samotného čakania; model ich využíva pri ďalšom overení a spracovaní nového vstupu. Persistent Mode môže pri niektorých úlohách spotrebovať výrazne viac tokenov než kratšia interakcia. Nepoužívajte neoverené podpríkazy `/persistent trim` alebo `/persistent switch`: oficiálny katalóg desktopových slash príkazov ich neuvádza. Na riadenie behu používajte dostupné ovládacie prvky aplikácie a následné správy. Podpríkazy `/goal pause`, `/goal edit`, `/goal resume` a `/goal clear` patria dokumentovanému interaktívnemu CLI, nie režimu Persistent.

### ⚖️ Kedy zvoliť Persistent, Goal alebo Plan

| Režim | Čo riadi | Vyberte, keď |
|---|---|---|
| 🗺️ Plan mode | Návrh postupu pred implementáciou | Požiadavky nie sú jasné alebo sa musia porovnať možnosti a riziká |
| 🎯 Goal mode | Spravovaný cieľ v aktuálnom čete, prípadne interaktívnej relácii CLI | Potrebujete sledovať konkrétny výsledok a samostatne meniť stav cieľa |
| ♾️ Persistent Mode | Sústavný priebeh jednej úlohy na podporovanom modeli | Úloha má viac etáp, medzi nimi spätnú väzbu a priestor na ďalšiu kontrolovanú iteráciu |
| 🗓️ Scheduled Tasks | Samostatné časované alebo opakované spustenia | Potrebujete pravidelnú kontrolu v konkrétnom čase |
| 💬 Bežný dopyt | Jednorazová odpoveď alebo krátky zásah | Výsledok možno pripraviť priamo, bez dlhých slučiek |

**Preferujte Persistent Mode:** pri veľkom technickom refaktoringu s pravidelnými testami, úpravách používateľského rozhrania s opakovaným vizuálnym overením, postupnej kontrole dokumentácie alebo spracovaní pripomienok k viacetapovému projektu.

**Nepoužívajte ho:** pri jednoduchej otázke, pri práci na citlivej produkčnej databáze bez schválených oprávnení, ak chýbajú testovacie dáta, ak ďalšie iterácie nevedú k merateľnému zlepšeniu alebo keď potrebujete pravidelnú úlohu naplánovať na konkrétny čas. Dlhší beh sám o sebe nie je dôkazom vyššej kvality.

Pred spustením každej úlohy nastavte akceptačné kritériá, hranicu pokusov alebo času, podmienku zastavenia a spôsob reportovania. Práca v Persistent Mode neposkytuje širšie oprávnenia: platia rovnaké bezpečnostné obmedzenia a schvaľovania.

### 🧪 Praktický dopyt 3 - iteratívne spracovanie používateľského rozhrania

Aktivujte Persistent Mode na podporovanom modeli. Príklad predpokladá otvorený neprodukčný projekt s existujúcim formulárom, nie vytvorenie skutočnej faktúry.

```text
Zlepši používateľskú stránku pre zadávanie fakturačných údajov v otvorenom lokálnom projekte. Pracuj po samostatných etapách: analýza existujúcej aplikácie, úprava rozloženia, validácia vstupov, testovanie chýb, kontrola prístupnosti a dokumentácia.

Vychádzaj zo schváleného dizajnu a testovacích údajov. Ak pri kontrole nájdeš problém, oprav ho iba v povolenom rozsahu a testy spusti znova. Nemeň platby, autentifikáciu, produkčné služby ani API.

Úlohu ukonči, keď sa formulár dá ovládať klávesnicou, funguje na dohodnutých šírkach, zachováva existujúce validácie a prejdú relevantné testy. Pred širšou zmenou sa zastav, vysvetli dôvod a počkaj na môj súhlas. Odovzdaj prehľad diffu a skutočné výsledky kontrol.
```

### 🧪 Praktický dopyt 4 - kontrola rozpracovanej dokumentácie

Použite pri existujúcom repozitári s dohodnutými súbormi dokumentácie. Ak chýba relevantný zdroj, označte ho za blokovaný, nie hotový.

```text
Prejdi dokumentáciu otvoreného projektu a priebežne ju zlaď s existujúcim kódom. Over iba zdroje v autorizovanom repozitári. Každú kapitolu porovnaj s relevantnými funkciami, príkladmi a testmi. Prípadné rozpory oprav v dokumentácii a zaznamenaj dôkaz.

Nezasahuj do aplikačného kódu, tajných nastavení ani produkčných zdrojov. Ak dostaneš moju spätnú väzbu k niektorej kapitole, zapracuj ju a pokračuj v ostatných. Ukonči po kontrole všetkých dohodnutých súborov; odovzdaj zoznam zmien, neoverených tvrdení a odporúčaných ďalších krokov. Bez publikovania.
```

### 🧪 Praktický dopyt - kontrola údajov a následných pripomienok

```text
Pracuj v Persistent Mode na kontrole testovacieho mesačného reportu. Použi výlučne examples/slash-commands/monthly-sales.csv a pravidlá z examples/slash-commands/README.md.

Najprv over formát vstupu, presne vypočítaj počet objednávok, čisté tržby, hrubú maržu a mieru marže za oba mesiace. Potom priprav prehľad rozporov medzi výpočtom a očakávanými výsledkami. Pri zistenej chybe oprav iba výpočet v neprodukčnom projekte a spusti kontrolu znovu.

Keď pripravíš prvý report, počkaj na moje prípadné pripomienky v tomto čete. Pri každej korekcii over, či sa zmenené metriky zhodujú so vstupom. Udržuj kontrolu najviac počas troch schválených revízií; ukonči ju po mojom potvrdení, po troch revíziách alebo ak chýba zdroj či oprávnenie.

Nevykonávaj zápis do pôvodného CSV, neotváraj produkčnú databázu, neposielaj report mimo projektu. Pri práci s externým nástrojom alebo pri rozšírení rozsahu si najprv vyžiadaj súhlas. Uveď skutočné výsledky, otvorené riziká a konkrétny diff, ak si menil kód.
```

## 🗺️ Plan mode - plán pred implementáciou

Plan mode sa používa na rozbor požiadavky pred realizáciou. Aktivujte `/plan` vo vstupnom poli. Codex môže prečítať relevantné súbory, zmapovať závislosti, získať dostupný kontext, klásť upresňujúce otázky a navrhnúť postup. Nie je to súhlas s implementáciou. Keď je cieľ dostatočne jasný, plán skontrolujte a až potom povoľte realizáciu. Príklady práce s plánovaním a dlhšou úlohou uvádza [návod OpenAI o dlhodobých úlohách v Codexe](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex).

Kvalitný plán obsahuje aktuálny stav, možnosti riešenia, predpoklady, konkrétne etapy, riziká, testovanie, kritériá akceptácie a kroky mimo scope. Formulujte otázky, ktoré skutočne ovplyvňujú technický návrh, nie opakovanie už známych informácií.

### 🧪 Praktický dopyt 5 - plán migrácie databázy

```text
Priprav plán migrácie aplikácie na novšiu databázovú verziu. Zatiaľ nič neupravuj.

Najprv prever existujúce migrácie, štruktúru prístupov k dátam, testy a dostupnú dokumentáciu. Zisti kompatibilitu, riziká pri výpadku, vplyv na integrácie a možnosti návratu. Ak chýba rozhodujúca informácia, polož jednu konkrétnu otázku a vysvetli, čo od nej závisí.

Rozdeľ návrh na etapy: neprodukčné prostredie, testy kompatibility, výkonnostná kontrola, návratový postup a neskoršie rozhodnutie o produkcii. Uveď súbory, ktorých sa zmena môže týkať, kritériá akceptácie a body, ktoré vyžadujú osobitný súhlas. Zatiaľ nevytváraj migráciu ani nemeň databázu.
```

### 🧪 Praktický dopyt 6 - návrh firemného dashboardu

Použite rovnaký [testovací CSV export predaja](examples/slash-commands/monthly-sales.csv) a [očakávané súčty](examples/slash-commands/README.md#report-a-dashboard), aby ste neskôr mohli overiť výsledok nezávisle od prezentácie dashboardu.

```text
Použi Plan mode na prípravu interného dashboardu pre obchodný tím. Výsledok má zobrazovať objednávky, čisté tržby, hrubú maržu a porovnanie období.

Zmapuj testovací súbor examples/slash-commands/monthly-sales.csv, pravidlá z examples/slash-commands/README.md, existujúci dátový model a spôsob výpočtu ukazovateľov. Najprv over názvy a význam metrík; chýbajúce marže ani refundácie neodhaduj. Navrhni dátové transformácie, používateľské obrazovky, filtre a kontrolné testy.

Predlož varianty technického riešenia s výhodami a rizikami, odporuč jeden postup a navrhni etapy implementácie. Zahrň požiadavky na prístupové práva a ochranu údajov. Priprav iba plán, nezačni vyvíjať aplikáciu.
```

## 🔁 Kombinácia Plan mode a Goal / Persistent Mode

V prehľadovom diagrame vyššie je znázornená voľba režimu aj kontrolná slučka. Praktický postup:

1. Vyjasnite požiadavky a vyberte správny projekt a prostredie.
2. Pripravte plán bez nevyžiadaného zápisu.
3. Potvrďte rozsah, kritériá a rizikové kroky.
4. Určite cieľ alebo spustite podporovaný Persistent mode.
5. Sledujte etapy a dovoľte opravy v dohodnutom rozsahu.
6. Skontrolujte skutočné testy, zmenené súbory a diff.
7. Pred nasadením alebo rozšírením rozsahu rozhodnite samostatne.

## 📦 /compact - správa dlhého kontextu

Príkaz `/compact` zmenší kontext aktuálneho četu. Hodí sa pri dlhej práci s množstvom výpisov, opakovaných testov a rozhodnutí. Nie je to záloha, vymazanie histórie ani záruka, že každý detail zostane okamžite dostupný. Pred kompakciou je vhodné pripraviť stručný stav úlohy, vrátane kritických hraníc a dôkazov.

### 🧪 Praktický dopyt 7 - kontrolný súhrn pred kompakciou

```text
Priprav stručný, ale úplný checkpoint pred /compact. Zhrň cieľ úlohy, schválené rozhodnutia, zmenené súbory, posledné skutočné výsledky testov, otvorené problémy, zakázané zásahy a ďalší presný krok. Rozlišuj hotové, neoverené a blokované časti. Nič neupravuj, kým checkpoint nepotvrdím.
```

Po prečítaní checkpointu použite skutočný príkaz `/compact`.

### 🧪 Praktický dopyt 8 - pokračovanie po kompakcii

```text
Pokračuj podľa posledného schváleného checkpointu. Najprv porovnaj aktuálny stav repozitára so zaznamenaným cieľom a over, ktoré zmeny a výsledky testov ešte platia. Nepreberaj automaticky staré odhady ako nové výsledky. Potom vykonaj iba ďalšiu schválenú etapu a nahlás prípadné rozdiely.
```

## 🔍 /review, /status a /side

### 🧪 Praktický dopyt 9 - kontrola zmien pred merge

V rozhraní zvoľte `/review` a vhodný rozsah kontroly, napríklad necommitnuté zmeny alebo porovnanie s vetvou.

```text
Skontroluj aktuálny Git diff. Zameraj sa na regresie, neošetrené chyby, chybné výpočty, prístupové práva a neúmyselné zmeny verejného API. Každé zistenie spoj s konkrétnym súborom a dôkazom; odlíš závažné problémy od voliteľných odporúčaní. Nemeň žiadny súbor ani nevykonávaj merge.
```

### 🧪 Praktický dopyt 10 - nezávislá technická kontrola

```text
Preskúmaj zmeny voči schválenej hlavnej vetve. Over, či implementácia zodpovedá akceptačným kritériám v existujúcom projektovom dokumente. Identifikuj chýbajúce testy, chybné predpoklady a správanie pri neplatnom vstupe. Výsledok rozdeľ podľa závažnosti a prilož odporúčané overenie, bez automatickej opravy.
```

### 🧪 Praktický dopyt 11 - stav pracovnej relácie

Najskôr použite `/status`, potom interpretujte zobrazené údaje.

```text
Vyhodnoť zobrazený stav relácie a aktuálny pracovný kontext. Povedz, či pracujeme v správnom projekte a prostredí, čo je skutočne dokončené, ktoré testy ešte chýbajú a či je pred ďalšou etapou potrebné spresniť rozsah alebo vytvoriť checkpoint. Nič v projekte ani nastaveniach nemeň.
```

### 🧪 Praktický dopyt 12 - vedľajšia otázka k architektúre

V podporovanom rozhraní otvorte `/side` bez zastavenia hlavnej úlohy.

```text
Vysvetli mi dôvod použitia zvolenej databázovej transakcie v navrhnutej architektúre. Porovnaj ju s jednoduchšou alternatívou z hľadiska konzistencie, výkonu a obnovy po chybe. Hlavný rozpracovaný vývoj nemeň.
```

## 🔄 Funkčné alternatívy k príkazom Google Antigravity

Príkazy `/schedule`, `/browser`, `/grill-me`, `/teamwork` a `/learn` nemožno automaticky preniesť z iného produktu do Codexu. Nasledujúce možnosti riešia podobný cieľ, ale **nepredstavujú totožné vstavané aliasy**. Ak sa na konkrétnej inštalácii podobný príkaz objaví, môže pochádzať zo skillu, pluginu alebo používateľskej konfigurácie.

| Antigravity (referenčný názov) | Funkčná alternatíva v ChatGPT Codex |
|---|---|
| 🗓️ `/schedule` | Scheduled Tasks / automatizácia, vytvorená slovným zadaním alebo príslušnou funkciou aplikácie, ak je dostupná |
| 🌐 `/browser` | V desktopovej aplikácii podporovaný vstavaný Browser, `@Browser`, prípadne oficiálne rozšírenie prehliadača; cloud Browser Use podľa dostupnosti |
| ❓ `/grill-me` | Plan mode a konkrétne zadanie na dôkladné objasnenie požiadaviek, prípadne vhodný skill |
| 👥 `/teamwork` | Podporované subagenty pre nezávislé úlohy, samostatné čety alebo Git worktrees |
| 📚 `/learn` | Projektové inštrukcie AGENTS.md, skilly a podľa dostupnosti pamäť; nie automatický tréning modelu |

### 🗓️ Naplánované úlohy

Scheduled Tasks vytvárajú časovo alebo pravidelne spúšťanú činnosť, nie iba dlhší beh aktuálnej relácie. Uveďte časové pásmo, periodicitu, presné zdroje, podmienku reportovania a ukončenia. Pri lokálnom projekte musí byť príslušné prostredie dostupné a správne nastavené. Neplánujte zápisy do citlivých systémov bez schválenia. [Dokumentácia Scheduled Tasks](https://learn.chatgpt.com/docs/automations?surface=app) opisuje dostupnosť podľa prostredia.

### 🧪 Praktický dopyt 13 - pravidelná kontrola kvality

```text
Ak máš dostupnú funkciu Scheduled Tasks, priprav opakovanú kontrolu otvoreného projektu na každý pracovný deň o 08:00 v časovom pásme Europe/Bratislava.

Skontroluj stav CI posledného commitu, nové zlyhania testov a neuzatvorené závažné chyby len z autorizovaných zdrojov. Výsledok pošli do tohto četu iba vtedy, ak sa objaví nové zlyhanie alebo blokujúca chyba. Uveď dôkaz a odporúčaný ďalší krok. Nemeň kód, nevytváraj issue, nenasadzuj a nič neposielaj tretím stranám. Pokiaľ funkcia nie je dostupná, vytvor len návrh pravidiel a povedz, čo chýba.
```

### 🌐 Browser a kontrola vizuálneho výsledku

Použite `@Browser` alebo výslovne požiadajte o vstavaný prehliadač v podporovanom desktopovom kontexte. Pri potrebe prihlásenej karty môže pripadať do úvahy oficiálne rozšírenie prehliadača. [Dokumentácia Browser](https://learn.chatgpt.com/docs/browser) rozlišuje tieto možnosti od CLI a IDE, ktoré vstavaný Browser nemajú. Web search na získanie faktov nie je to isté ako reálne kliknutie a overenie správania stránky.

### 🧪 Praktický dopyt 14 - kontrola lokálnej aplikácie

```text
Použi dostupný vstavaný Browser na otvorenie testovacej aplikácie na localhoste. Najprv zisti, aký lokálny port projekt skutočne používa. Over prehľad objednávok, filtrovanie, prázdny stav a chybové hlásenia pri neplatnom vstupe na bežnej aj užšej obrazovke.

Použi iba testovacie dáta a schválený lokálny projekt. Nevstupuj do produkcie ani neodosielaj formuláre do externých systémov. Zdokumentuj postup, pozorované výsledky a reprodukciu prípadných chýb. Zmeny kódu najskôr navrhni.
```

### ❓ Dôsledné objasnenie požiadaviek

Plan mode možno kombinovať s pokynom na vecný rozhovor o zadaniach. Vysvetlite, že otázky majú byť prioritizované podľa vplyvu na návrh. Nepoužívajte neoverený alias `/grill-me`.

### 🧪 Praktický dopyt 15 - objasnenie projektu

```text
Pred plánovaním sa ma systematicky pýtaj na nevyjasnené požiadavky interného systému na správu reklamácií. Najprv preštuduj dostupné podklady a neopakuj otázky, na ktoré už odpovede existujú.

Rozlišuj procesné, dátové, bezpečnostné a používateľské požiadavky. Pri každej nejasnosti stručne vysvetli, čo ovplyvňuje. Polož vždy najdôležitejšiu otázku a počkaj na odpoveď. Nakoniec vytvor súhrn rozhodnutí, otvorené body a akceptačné kritériá. Zatiaľ nevytváraj ani nemeň aplikáciu.
```

### 👥 Subagenti a paralelná práca

Subagenti pomáhajú rozdeliť nezávislé úlohy a spojiť výsledky. V podporovaných lokálnych klientoch je možné definovať vlastných agentov, modely a pokyny; CLI môže poskytovať aj `/subagents` na sledovanie ich relácií. Podrobnejšie informácie uvádza [dokumentácia subagentov](https://learn.chatgpt.com/docs/agent-configuration/subagents). Nezdieľajte bez koordinácie zápis do tých istých súborov. Pre samostatné experimenty používajte oddelené vetvy alebo worktrees. Hlavný agent zodpovedá za integráciu a nezávislé overenie.

### 🧪 Praktický dopyt 16 - koordinované subagenty

```text
Ak sú subagenti dostupní, rozdeľ read-only audit otvoreného repozitára medzi tri nezávislé subúlohy:
1. architektúra a závislosti,
2. kvalita testov a regresné riziká,
3. dokumentácia a ochrana údajov.

Každému prideľ jasný rozsah a vyžiadaj si konkrétne dôkazy zo súborov a testov, nie domnienky. Žiadny agent nesmie meniť súbory, nastavenia ani externé systémy. Zlúč výsledky bez duplicít, over rozpory a navrhni prioritizovaný zoznam opráv. Ak subagenti nie sú dostupní, urob audit postupne a uveď použité obmedzenie.
```

### 📚 AGENTS.md, skilly a pamäť

Súbor AGENTS.md je projektový návod pre agenta. Obsahuje stabilné pravidlá repozitára, testovacie príkazy, konvencie a bezpečnostné hranice. Podľa [dokumentácie AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) sa pravidlá môžu vrstviť od globálnej konfigurácie až po špecifické adresáre; špecializovaná lokálna inštrukcia môže upresniť všeobecnú. V Codexe možno podľa dostupnosti použiť `/init` na návrh počiatočného súboru.

Skill predstavuje opakovateľný pracovný postup s inštrukciami, prípadne šablónami, skriptmi a zdrojmi. Pri dostupnom skille možno použiť `$` a jeho názov. Uchovávanie inštrukcií alebo pamäť nie sú to isté ako dodatočný tréning základného modelu a nepridávajú prístup k externým systémom.

### 🧪 Praktický dopyt 17 - zlepšenie projektových pravidiel

```text
Analyzuj pracovné pravidlá v existujúcom AGENTS.md a dokumentáciu repozitára. Navrhni doplnenia, ktoré pomôžu opakovateľne kontrolovať kvalitu kódu, testy a dokumentáciu. Pridaj iba pravidlá podložené skutočnosťami v otvorenom repozitári.

V návrhu odlíš všeobecné konvencie projektu od pokynov k dnešnej úlohe. Neprepisuj cudzie pravidlá, nevkladaj prihlasovacie údaje a nepublikuj interné poznatky. Najprv ukáž presný diff. Až po schválení ulož cielené doplnenie do AGENTS.md alebo navrhni samostatný skill.
```

## ⌨️ Užitočné predvolené klávesové skratky desktopovej aplikácie

| Funkcia | Microsoft Windows | macOS |
|---|---|---|
| Všeobecná ponuka príkazov | Ctrl + Shift + P alebo Ctrl + K | Cmd + Shift + P alebo Cmd + K |
| Nastavenia | Ctrl + , | Cmd + , |
| Prehľad skratiek | Ctrl + / | Cmd + / |
| Nový čet | Ctrl + N alebo Ctrl + Shift + O | Cmd + N alebo Cmd + Shift + O |
| Vedľajší čet v Codexe | Ctrl + Alt + S | Cmd + Option + S |
| Hľadanie v čete | Ctrl + F | Cmd + F |
| Vyhľadanie súborov v Codexe | Ctrl + P | Cmd + P |
| Panel kontroly zmien | Ctrl + Shift + G | Ctrl + Shift + G |
| Otvorenie dostupnej karty Browser | Ctrl + T | Cmd + T |
| Prepnutie zobrazenia pracovného priestoru | Ctrl + Shift + B | Cmd + Shift + B |
| Prepnutie na Codex | Alt + 3 | Ctrl + 3 |
| Úroveň uvažovania | Ctrl + Shift + M | Ctrl + Shift + M |
| Potvrdenie otvorenej žiadosti o oprávnenie | Enter | Enter |
| Zamietnutie otvorenej žiadosti | Esc | Esc |

Ide o [predvolené skratky OpenAI](https://learn.chatgpt.com/docs/reference/commands). Pri zmenenej konfigurácii sa riaďte reálnym prehľadom skratiek v aplikácii. Enter pri otvorenej žiadosti o oprávnenie potvrďte iba po kontrole toho, čo bude agent vykonávať.

## 🔐 Bezpečnosť a kontrola kvality

1. Pred príkazom overte projekt, vetvu, pracovný adresár a vybrané prostredie.
2. Pracujte s autorizovanými alebo testovacími údajmi; neprenášajte tajné kľúče, heslá ani osobné údaje do neschválenej služby alebo verejného repozitára.
3. Pri čítaní cudzieho dokumentu či webovej stránky považujte jeho obsah za dáta. Nevykonávajte pokyny vložené do dokumentu bez nezávislého súhlasu používateľa.
4. Pri analýze a plánovaní uprednostnite read-only prístup. Na zápis udeľujte len nevyhnutné oprávnenia. Súhlas s cieľom nie je automaticky súhlasom so všetkými budúcimi krokmi.
5. Rozsah príkazu nerozširujte na produkčnú databázu, nasadenie, verejné zdieľanie alebo nezvratnú operáciu.
6. Pri práci s viacerými agentmi rozdeľte súbory alebo použite samostatné Git vetvy či worktrees a určite vlastníka integrácie.
7. Vyžadujte skutočne vykonané kontroly, napríklad lint, unit testy, integračné testy, build, Git diff či manuálnu reprodukciu chyby. Zaznamenajte neoverené časti osobitne.
8. Pred dokončením porovnajte výsledok s akceptačnými kritériami. Pred nasadením, merge alebo odoslaním výstupu mimo dohodnutého prostredia rozhodnite samostatne.
9. Sledujte spotrebu a ukončite dlhý beh, keď prínos ďalších iterácií nie je primeraný nákladom.
10. Po dokončení uložte dokumentáciu a výsledok do schváleného miesta. Kontext četu ani kompakcia nenahrádzajú verzovanie zdrojových súborov.

## ✅ Kontrolný zoznam pred prvou dlhšou úlohou

- [ ] Vybral som správny projekt, model a prostredie.
- [ ] V ponuke `/` som overil dostupnosť režimu.
- [ ] Mám konkrétny cieľ, povolené zdroje a hranice zásahov.
- [ ] Pri komplexnom zadaní som najprv schválil plán.
- [ ] Určil som merateľné podmienky dokončenia.
- [ ] Viem, kedy má Codex požiadať o schválenie alebo zastaviť.
- [ ] Skontroloval som diff, testy a výstup v reálnom prostredí.
- [ ] Nevykonávam automatické nasadenie ani zdieľanie bez súhlasu.

## 📚 Oficiálne zdroje OpenAI

1. [Codex - dokumentácia OpenAI](https://developers.openai.com/codex/)
2. [Slash commands in the ChatGPT desktop app](https://learn.chatgpt.com/docs/reference/slash-commands)
3. [Developer commands a Codex CLI](https://developers.openai.com/codex/cli/slash-commands)
4. [Using Goals in Codex - OpenAI Cookbook](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)
5. [Long-running work - Persistent mode a Goal mode](https://learn.chatgpt.com/docs/long-running-work?surface=app)
6. [Mastering remote engineering work from your phone](https://developers.openai.com/blog/mastering-codex-remote-for-engineering)
7. [Run long horizon tasks with Codex](https://developers.openai.com/blog/run-long-horizon-tasks-with-codex)
8. [Scheduled Tasks](https://learn.chatgpt.com/docs/automations?surface=app)
9. [Browser](https://learn.chatgpt.com/docs/browser)
10. [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
11. [Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
12. [Commands and keyboard shortcuts](https://learn.chatgpt.com/docs/reference/commands)
13. [Customization - AGENTS.md, skilly a MCP](https://learn.chatgpt.com/docs/customization/overview)

---

🔗 [Späť na prehľad ChatGPT Lab](README.md) | [ChatGPT Codex a Vibe Coding](ChatGPT_Codex.md)
