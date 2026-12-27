# 🌐 ChatGPT Codex a Vibe Coding - Tvorba Webových Stránok

ChatGPT Sites umožňuje vytvoriť webové stránky a jednoduché interaktívne aplikácie pomocou prirodzeného jazyka. V aplikácii nájdeme ich správu pod položkou **Weby**. Ako vstup môžeme použiť vlastný obrázok, snímku obrazovky, papierovú skicu, návrh rozloženia alebo textové požiadavky.

Pri lokálnom vývoji môže ChatGPT Codex vytvárať a upravovať zdrojové súbory HTML, CSS a JavaScript. Obe možnosti využívajú iteratívnu prácu s AI, ale líšia sa spôsobom uloženia projektu, testovania a sprístupnenia výsledku.

## 🎙️ ChatGPT Voice pri Tvorbe Webu

ChatGPT Voice, postavený na GPT-Live, umožňuje viesť prirodzený hlasový rozhovor v desktopovej aplikácii a podľa dostupných možností koordinovať úlohy v ChatGPT, Work a Codexe. Hlasom môžeme opísať návrh, komentovať priebeh práce, spresniť požiadavky alebo požiadať o kontrolu konkrétneho výsledku. Voice neznamená neobmedzený prístup k počítaču či zdieľanie obrazovky. Rozsah práce závisí od povolených nástrojov, účtu a pracovného priestoru.

![Predstavujeme ChatGPT Voice v desktopovej aplikácii](materialy/weby/chatgpt-voice-uvod.png)

| Spôsob | Použitie |
| --- | --- |
| 🎙️ Hlasový chat | Prirodzený dialóg, postupné spresňovanie a kontrola práce |
| 📝 Diktovanie | Prepis reči na upraviteľný text, ktorý skontrolujete pred odoslaním |
| ⌨️ Textový dopyt | Presné požiadavky, podklady, príkazy alebo dlhšie kritériá |

### Spustenie hlasového chatu

1. Otvorte novú úlohu alebo existujúcu úlohu, ktorá podporuje Voice.
2. Vyberte možnosť začať hlasový chat. Pri prvom spustení povoľte prístup k mikrofónu.
3. Na obrazovke **Vyber si hlas** zvoľte preferovaný hlas, napríklad Maple. Dostupná ponuka sa môže líšiť.
4. Stlačte **Spustiť hlasový chat** a povedzte, čo má vzniknúť. V prípade potreby doplňte kontext alebo sa opýtajte na priebeh úlohy.

![Výber hlasu Maple a tlačidlo Spustiť hlasový chat](materialy/weby/chatgpt-voice-vyber-hlasu.png)

### Keď sa hlasový chat nepodarí spustiť

Chyba **Microphone is already in use** znamená, že mikrofón sa už používa. Ukončite predchádzajúci hlasový chat, prípadne zistite, či mikrofón nepoužíva iná aplikácia. Skontrolujte aj povolenia mikrofónu. Desktopová aplikácia podporuje najviac jeden aktívny hlasový chat súčasne. Po vyriešení problému vyberte **Skúsiť znova**; ak sa Voice nespustí, zvoľte **Späť** a pokračujte diktovaním alebo textom.

![Chyba Microphone is already in use a tlačidlo Skúsiť znova](materialy/weby/chatgpt-voice-mikrofon.png)

### Praktický hlasový dopyt

Priložte [vzorový obrázok](materialy/weby/referencia-portfolio.png), [testovacie texty](materialy/weby/podklady-webu.md) a [katalóg projektov](materialy/weby/katalog-projektov.json). Nasledujúci text povedzte nahlas alebo ho skopírujte do chatu.

```text
Vytvor pracovný návrh slovenského portfólia podľa môjho obrázka a testovacích textov. Chcem presne štyri projekty zo schváleného katalógu, jasnú navigáciu a kontaktný odkaz. Na mobile daj menu a karty pod seba, zachovaj farby a hierarchiu návrhu. Najprv mi ukáž náhľad a vysvetli, čo si vytvoril. Skontroluj šírky 360, 768 a 1440 pixelov, funkčnosť odkazov a ovládanie klávesnicou. Ak budem požadovať opravu, zmeň iba označenú časť a testy zopakuj. Nezbieraj údaje, nepridávaj externé služby a nič nepublikuj bez môjho výslovného súhlasu. Ak niečo chýba, zastav sa a opíš prekážku.
```

Ak agent niektorý hlasový pokyn pochopí nesprávne, objasnite ho. Výslovne potvrďte, ktorý prvok má zostať nezmenený. Pri dôležitých požiadavkách skontrolujte výsledok a zhrnutie v chate; hlasový prepis nemusí presne zachytiť každé slovo.

## 🧩 Prehľad Funkcií

| Funkcia | Na Čo Slúži |
| --- | --- |
| 🌐 **Weby (Sites)** | Prehľad vytvorených webov a ich správa v rozhraní |
| 🎨 **Tvorba zo skice alebo obrázka** | Premena vlastného vizuálneho návrhu na pracovný webový prototyp |
| 💻 **Tvorba v Codexe** | Práca so zdrojovými súbormi v samostatnom lokálnom projekte |
| 🔍 **Náhľad (Preview)** | Kontrola vzhľadu a správania pred nasadením |
| 📝 **Upraviť (Edit)** | Iteratívna úprava existujúceho webu podľa konkrétneho zadania |
| 🔁 **Remix** | Vytvorenie samostatnej adaptácie podporovaného webu bez zmeny originálu |
| 🔗 **Zdieľanie** | Nastavenie oprávnených návštevníkov a kopírovanie odkazu |
| 📊 **Analytika** | Kontrola dostupných údajov o používaní webu |
| ⚙️ **Nastavenia** | Správa konkrétneho webu, jeho konfigurácie a podporovaných možností |

```mermaid
flowchart TB
    A["🖼️ Obrázok alebo skica"] --> B["🎯 Dopyt GCSE"]
    B --> C{"Výstup"}
    C --> S["🌐 Sites"]
    C --> L["💻 Lokálny Codex"]
    S --> T["🔍 Náhľad a testy"]
    L --> T
    T --> Q{"Spĺňa zadanie?"}
    Q -->|Nie| R["🛠️ Konkrétna úprava"]
    R --> T
    Q -->|Áno| V["✅ Overený výsledok"]
    V --> D{"Nasadenie schválené?"}
    D -->|Nie| P["💾 Uložiť na kontrolu"]
    D -->|Áno| H["🔐 Overiť prístupy a sprístupniť"]

    classDef normal fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef success fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef caution fill:#fff0d6,stroke:#a64b00,color:#172033,stroke-width:2px;
    class A,B,C,S,L,T,Q,D normal;
    class V,H success;
    class R,P caution;
```

**Princíp:** najprv vytvoríme pracovný výsledok, overíme ho a postupne vylepšujeme. Nasadenie a sprístupnenie webu sú samostatné rozhodnutia.

## 🔀 ChatGPT Sites verzus Lokálny Codex

| Oblasť | 🌐 Sites | 💻 Lokálny Codex |
| --- | --- | --- |
| Základný výstup | Interaktívny web alebo jednoduchá webová aplikácia | Súbory projektu, napríklad `index.html`, `styles.css`, `app.js` |
| Úprava | Opis zmeny v konverzácii a kontrola náhľadu | Úprava zdrojového kódu a kontrola diffu |
| Testovanie | Interakcie, mobilný vzhľad a prístupy návštevníkov | Lokálne spustenie, manuálne a automatizované testy |
| Odovzdanie | Uložená verzia alebo nasadený web s URL | Lokálny priečinok alebo schválený repozitár |
| Nasadenie | Samostatný krok s overením publika | Samostatný krok podľa zvoleného hostingu alebo kompatibility so Sites |

Sites je vhodný na rýchly vizuálny prototyp, portfólio, informačnú stránku, kalkulačku alebo interný rozcestník. Lokálny Codex je vhodný, keď potrebujete vlastniť a spravovať zdrojové súbory, zvoliť technológiu alebo integrovať kód do existujúceho projektu.

Ak chcete nasadiť vlastný lokálny projekt cez Sites, najskôr nechajte Codex preveriť kompatibilitu. Codex CLI ani IDE rozšírenie nemajú samostatnú správu Sites; využívajú sa na editáciu a testovanie lokálneho projektu.

Súvisiaci návod: [ChatGPT Codex a Vibe Coding](ChatGPT_Codex.md).

## 🎯 Cieľ (Goal) pri Tvorbe Webu

Pri projekte, ktorý vyžaduje viac iterácií, nastavte konkrétny výsledok a podmienky dokončenia. Cieľ pomáha ChatGPT pokračovať v práci, kým dosiahne výsledok, pozastaví sa alebo potrebuje doplniť informácie. Na jednoduchú otázku alebo jednorazovú úpravu obvykle postačí bežný dopyt.

V ukázanom desktopovom rozhraní napíšte `/` a vyberte položku **Cieľ** s označením „Nastavenie cieľa na dosiahnutie“. Príkaz `/goal` na podporovaných desktopových modeloch zapína Persistent mode, v ostatných prípadoch dostupný Goal mode. V Codex CLI a rozšírení IDE sa príkaz `/goal` používa na nastavenie dlhodobejšieho cieľa v existujúcej relácii. Ak ešte neviete presne, čo má byť výsledkom, najskôr si potvrďte plán a kritériá.

| 🧩 Časť cieľa | Príklad |
| --- | --- |
| 🎯 Výsledok | Funkčné portfólio so štyrmi projektmi zo schváleného katalógu |
| 📏 Kritériá dokončenia | Funkčné odkazy, bez vodorovného rolovania pri 360, 768 a 1440 px, dostupné ovládanie klávesnicou |
| 🛡️ Hranice | Len testovacie podklady bez zberu údajov; žiadne zverejnenie bez schválenia |
| ✅ Kontrola | Skutočne vykonané testy a otvorené nedostatky v stručnom výstupe |

**Kopírovateľný príklad cieľa:** priložte [referenčný obrázok](materialy/weby/referencia-portfolio.png), [testovacie texty](materialy/weby/podklady-webu.md) a [katalóg projektov](materialy/weby/katalog-projektov.json). V rozhraní vyberte Cieľ a vložte tento text.

```text
Vytvor funkčný pracovný návrh slovenského portfólia podľa priloženého obrázka a testovacích podkladov. Zobraz presne všetky štyri projekty zo súboru katalog-projektov.json. Over, že navigácia a schválené odkazy fungujú, stránky pri šírkach 360, 768 a 1440 px nemajú vodorovné rolovanie a všetky ovládacie prvky sú dostupné klávesnicou. Zachovaj zjednané farby, hierarchiu a obsah. Pracuj iba s poskytnutými testovacími údajmi, nepridávaj zbieranie údajov ani externé služby. Ak chýba podklad alebo potrebuješ schválenie, zastav sa a opíš prekážku. Ulož pracovnú verziu a odovzdaj prehľad vykonaných testov, ich výsledkov a otvorených bodov. Nepublikuj ani nezdieľaj web bez môjho výslovného súhlasu.
```

Nastavenie cieľa nepridáva nové oprávnenia. V Goal mode môžete pomocou zobrazených ovládacích prvkov cieľ pozastaviť, obnoviť, upraviť či zrušiť. V Persistent mode môžete prácu priebežne usmerňovať. V oboch prípadoch overte dôkazy o výsledku a označte neoverené kontroly.

### ♾️ Persistent Mode pri Tvorbe Webu

Persistent mode je režim pre dlhšie úlohy v desktopovej aplikácii, v ktorom môže Codex pokračovať v jednej rozpracovanej úlohe cez viac etáp, skúšať ďalšie zlepšenia v dohodnutom rozsahu a reagovať na spätnú väzbu. Na rozdiel od klasického Goal mode nejde o samostatný spravovaný objekt cieľa s jeho vlastným panelom úpravy a zrušenia. Pri tvorbe webu je vhodný najmä vtedy, keď ďalšia úprava závisí od zistení z predchádzajúceho testu.

1. V nastaveniach desktopovej aplikácie (General) povoľte Persistent mode.
2. Vyberte podporovaný model, aktivujte symbol ∞ pri ovládaní uvažovania alebo použite príkaz `/persistent` či `/goal`. Overte, že rozhranie zobrazuje Persistent.
3. Zadajte konkrétny výsledok, podklady, kritériá dokončenia a hranice. Pri práci môžete priebežne dopĺňať spätnú väzbu.
4. Výsledok overte; režim nerozširuje oprávnenia, nezaručuje dokončenie ani neznamená neobmedzené vykonávanie. Môže spotrebovať viac tokenov.

**Príklad práce na webe:** v podporovanom režime vytvorte portfólio podľa [referenčného obrázka](materialy/weby/referencia-portfolio.png). Overte zobrazenie pri 360, 768 a 1440 px, funkčné odkazy a ovládanie klávesnicou. Opravte iba zistené nedostatky a kontroly zopakujte, najviac v troch cykloch. Pri nedostupnom vstupe alebo schválení sa zastavte. Odovzdajte uložený náhľad a výsledky testov bez publikovania.

Podrobnejší opis režimov a príkazov nájdete v [Slash Commands and Modes](Slash_Commands_and_Modes.md), časť Persistent Mode.

## 🖥️ Používateľské Rozhranie a Prvý Web

### 🌐 Priestor a Weby

1. V bočnom paneli otvorte **Weby**.
2. V priestore vyberte kategóriu **Weby**.
3. Pole **Hľadať weby** pomôže nájsť existujúci výstup.
4. Pri novej úlohe vyberte **+ Vytvoriť**.

### ➕ Vytvorenie Webovej Stránky

![Autentická ponuka Vytvoriť s položkou Webová stránka](ai_obrazky/weby/vytvorit-webovu-stranku.png)

Otvorte **+ Vytvoriť** a zvoľte **Webová stránka**. Stránka, prezentácia a webová stránka predstavujú rozdielne typy výstupov. Na začiatku si ujasnite, čo má používateľ vytváranej stránky vedieť alebo vykonať.

### 🧩 Vyvolanie Sites v Dopyte

V novom čete napíšte `@sites` a vyberte **Sites - Build and deploy websites**. Potom pripojte schválený obrázok alebo skicu a opíšte cieľ stránky. Alternatívou je formulácia **Vytvor nový web pomocou Sites**, ktorú doplníte o konkrétne požiadavky.

Napríklad:

```text
Vytvor nový web pomocou Sites.
Vychádzaj z môjho priloženého návrhu a priprav
pracovný náhľad bez nasadenia.
Najskôr stručne opíš, ktoré prvky návrhu vidíš,
a uveď otvorené otázky k funkčnosti.
```

### ⚙️ Správa Existujúceho Webu

![Autentická kontextová ponuka správy webu](ai_obrazky/weby/sprava-webu.png)

| Položka | Čo Robí |
| --- | --- |
| 📌 **Pripnúť** | Uľahčuje rýchly návrat ku konkrétnemu webu |
| 👥 **Zdieľať** | Otvára možnosti nastavenia prístupu a zdieľania |
| 🔗 **Kopírovať odkaz** | Skopíruje adresu webu; nemení jeho publikum |
| 🌍 **Otvoriť v prehliadači** | Umožňuje prezrieť web priamo v prehliadači |
| ✏️ **Upraviť** | Otvára pracovný kontext na zmenu vybraného webu |
| 🔁 **Remix** | Vytvára samostatnú adaptáciu podporovaného webu |
| 📊 **Analytika** | Otvára prehľad údajov o používaní webu |
| ⚙️ **Nastavenia** | Správa vlastností konkrétneho webu |
| 🗑️ **Odstrániť** | Odstránenie konkrétneho webu; trvalé odstránenie potvrdzujte len zámerne |

Pri úprave existujúceho webu vždy skontrolujte jeho názov a zachovajte pôvodné funkcie mimo požadovaného rozsahu. Remix slúži na samostatnú adaptáciu, pričom originál zostane nezmenený. Pri zdieľaní najprv skontrolujte, kto môže URL skutočne otvoriť.

## 🎨 Obrázok a Vlastný Návrh

### Analýza Vizuálnej Referencie

| Oblasť | Otázka Pri Tvorbe Webu |
| --- | --- |
| 📐 Rozloženie | Kde sú navigácia, hlavný nadpis, hlavný obsah a pätička? |
| 🎨 Vzhľad | Aké farby, písmo, medzery a vizuálnu hierarchiu chceme zachovať? |
| 🖱️ Správanie | Ktoré prvky sú klikateľné a aký má byť výsledok interakcie? |
| 📱 Mobil | Ako sa majú stĺpce, navigácia a obrázky prispôsobiť užšej obrazovke? |
| 🔐 Oprávnenia | Ktoré texty, fotografie a logá môžeme použiť? |

Obrázok sám osebe nevysvetľuje, kam smerujú odkazy, ako funguje vyhľadávanie alebo čo má robiť formulár. Tieto požiadavky doplníme slovne. Pri cudzích referenciách môžeme čerpať inšpiráciu z všeobecného rozloženia, ale nepoužívame cudzie značky, chránený obsah ani dôverné údaje bez oprávnenia.

### 🏗️ Vlastná Skica (Wireframe)

![Ilustračný wireframe testovacej webovej stránky](materialy/weby/skica-webu.svg)

Wireframe je zjednodušený návrh rozloženia. Môžete si ho zakresliť na papier alebo vytvoriť v grafickom editore. Nejde o hotové používateľské rozhranie Sites, ale o samostatný návrh, ktorým vysvetlíte svoju predstavu agentovi.

| Sekcia | Úloha |
| --- | --- |
| 🧭 Navigácia | Uľahčiť prechod na dôležité časti webu |
| ⭐ Hero | Vysvetliť účel stránky a hlavný prínos |
| 📢 Hlavné CTA | Určiť, čo má návštevník urobiť ďalej |
| 📂 Obsah | Ukázať služby, projekty, ukážky alebo potrebné informácie |
| 📬 Kontakt a pätička | Uviesť schválený kontakt a potrebné odkazy |

Podklad na cvičenie môžete otvoriť alebo stiahnuť: [skica-webu.svg](materialy/weby/skica-webu.svg).

### 📥 Vzorové Obrázky a Zadania

Stiahnite si konkrétne originálne vizuálne referencie, skicu, testovacie texty a zadania. Každú sadu možno použiť pri samostatnom cvičení.

| Projekt | Podklady | Zadanie |
| --- | --- | --- |
| 👤 Osobné portfólio | [Referenčný obrázok 1280 × 720](materialy/weby/referencia-portfolio.png), [testovacie texty](materialy/weby/podklady-webu.md), [katalóg](materialy/weby/katalog-projektov.json) | [GCSE 1](materialy/weby/zadania-gcse.md#1-osobné-portfólio-podľa-obrázka) |
| 🏢 Firemná služba | [Referenčný obrázok 1280 × 720](materialy/weby/referencia-firemna-sluzba.png), [skica PNG](materialy/weby/skica-webu.png), [texty a FAQ](materialy/weby/podklady-webu.md) | [GCSE 2](materialy/weby/zadania-gcse.md#2-firemná-služba-podľa-vlastného-návrhu) |
| 💻 Lokálny katalóg | [Skica PNG](materialy/weby/skica-webu.png), [skica SVG](materialy/weby/skica-webu.svg), [testovacie dáta JSON](materialy/weby/katalog-projektov.json) | [GCSE 3](materialy/weby/zadania-gcse.md#3-lokálny-katalóg-projektov-s-filtrom) |

![Originálna vizuálna referencia osobného portfólia](materialy/weby/referencia-portfolio.png)

![Originálna vizuálna referencia firemnej služby](materialy/weby/referencia-firemna-sluzba.png)

![Vzorová skica rozloženia webovej stránky](materialy/weby/skica-webu.png)

Sú to originálne cvičné návrhy, nie snímky reálnych webov. Všetky údaje sú testovacie.

## ✍️ Promptovací Framework GCSE

| Prvok | Čo Má Obsahovať |
| --- | --- |
| 🎯 **G - Goal (Cieľ)** | Konkrétny webový výstup a hlavná úloha návštevníka |
| 📂 **C - Context (Kontext)** | Publikum, jazyk, pracovné prostredie a technologické hranice |
| 📚 **S - Source (Zdroje)** | Vlastný obrázok, skica, schválené texty a relevantné materiály |
| ✅ **E - Expectation (Očakávanie)** | Funkcie, výstupné súbory, mobilné zobrazenie, testy a spôsob odovzdania |

Doplňte aj hranice práce, ochranu údajov, požiadavky na prístupnosť a pokyn, či sa má výsledok len uložiť bez nasadenia. Pri existujúcom webe uveďte, čo má po zmene zostať nezmenené.

### 📷 Dopyt 1 - Web Podľa Obrázka

**Účel:** vytvoriť profesionálne portfólio podľa vlastného vizuálneho návrhu.

```text
G - Goal
Vytvor v Sites prezentačný web pre osobné odborné portfólio, aby potenciálny klient rýchlo našiel projekty a kontakt. Hlavná akcia je otvorenie detailu projektu alebo kontaktného odkazu.

C - Context
Používatelia budú najčastejšie na mobilnom telefóne a notebooku. Web má byť v slovenčine, prehľadný, s čitateľným textom a bez prihlasovania. V prvej verzii nepoužívaj databázu ani externé analytické služby.

S - Source
Použi priložený vlastný obrázok ako vizuálnu referenciu. Zachovaj z neho hierarchiu, kompozíciu, farby a rozmiestnenie; nepreberaj text alebo značky, ktoré som neschválil. Texty a projekty čerpaj len z dodaných podkladov; chýbajúce označ ako vzorové.

E - Expectation
Vytvor navigáciu, hlavnú úvodnú sekciu, prehľad projektov, stručný profesijný profil a kontakt. Každý odkaz nech vedie na správny cieľ. Over dve mobilné šírky a desktop, navigáciu klávesnicou, alternatívne texty obrázkov a zrozumiteľný prázdny stav. Ulož verziu bez nasadenia a uveď otvorené otázky; nič nezdieľaj ani nepublikuj bez môjho súhlasu.
```

### 📝 Dopyt 2 - Web Podľa Vlastnej Skice

**Účel:** pretaviť papierovú skicu do informačnej stránky služby.

Použite [testovaciu skicu](materialy/weby/skica-webu.svg) alebo vlastný návrh a [vzorové textové podklady](materialy/weby/podklady-webu.md).

```text
G - Goal
Navrhni web pre testovaciu servisnú spoločnosť, ktorý predstaví rozsah troch služieb a návštevníka privedie k schválenému kontaktnému odkazu.

C - Context
Web bude určený pre dospelých záujemcov o službu, ktorí stránku často otvárajú na mobile. Použi prehľadný moderný dizajn, slovenský jazyk a jednu hlavnú výzvu na kontakt. Nepoužívaj marketingové tvrdenia, ktoré nemám podložené.

S - Source
Vychádzaj z mojej vlastnej papierovej skice. Použi iba schválené texty, fotografie a dodanú paletu; chýbajúce údaje nahraď jasne označenými testovacími položkami.

E - Expectation
Vytvor navigáciu, úvod, tri služby, krátke FAQ a kontaktnú sekciu s funkčným odkazom. Nepoužívaj formulár ani databázu v tejto fáze. Over mobilné rozloženie, prístupnosť klávesnicou a zhodu obsahu s podkladmi. Ulož návrh na kontrolu, nepublikuj ani neodosielaj žiadne dopyty.
```

## 💻 Lokálny Web v ChatGPT Codex

Vyberte samostatný testovací pracovný priečinok, nie existujúci produkčný systém. Codex má pracovať iba v zvolenom adresári a pripraviť návod na otvorenie výsledku.

| Súbor | Úloha |
| --- | --- |
| 📄 `index.html` | HTML štruktúra webu, nadpisy, sekcie, obrázky, odkazy |
| 🎨 `styles.css` | Rozloženie, farby, typografia, medzery, mobilné prispôsobenie |
| ⚡ `app.js` | Interaktívne správanie, filtre, vyhľadávanie, validácia |
| 📘 `README.md` | Návod na spustenie, použitie a zoznam otvorených obmedzení |

Súbory majú predstavovať funkčný výsledok, ktorý môžete otvoriť lokálne. Ak projekt používa načítanie JSON pomocou `fetch()`, pri bežnom otvorení súboru cez `file://` môže prehliadač prístup obmedziť. Vyžiadajte si preto overený postup spustenia lokálneho testovacieho servera alebo jednoduché riešenie s vloženými testovacími dátami.

### 💻 Dopyt 3 - Lokálny Prototyp

**Účel:** katalóg vlastných pracovných alebo študijných projektov s filtrom kategórií.

Pripravený vstup: [katalog-projektov.json](materialy/weby/katalog-projektov.json) obsahuje anonymné testovacie záznamy a verejné dokumentačné odkazy. Dopyt doplňte týmto súborom.

```text
G - Goal
Vytvor lokálnu webovú aplikáciu na prezeranie vlastných pracovných alebo študijných projektov, aby som mohol filtrovať záznamy podľa kategórie a nájsť odkazy na podklady.

C - Context
Pracuj iba v samostatnom testovacom priečinku. Použi čisté HTML, CSS a JavaScript bez servera, databázy, externého CDN a bez prihlasovania. Používateľ má aplikáciu otvoriť v prehliadači na počítači aj na mobile.

S - Source
Použi priloženú skicu alebo vlastný screenshot ako vizuálnu referenciu. Použi presne štyri záznamy z priloženého katalog-projektov.json. Zachovaj ID, názvy, popisy, kategórie a schválené odkazy; nevytváraj náhradné záznamy.

E - Expectation
Priprav súbory index.html, styles.css a app.js, stručné README s návodom na otvorenie. Zobraz názov, popis, kategóriu a bezpečný odkaz pri každom projekte. Katalóg musí fungovať po otvorení index.html v desktopovom prehliadači aj bez servera. Pri tvorbe načítaj priložený JSON a jeho dáta vlož do app.js; za behu nepoužívaj fetch ani import JSON. Pridaj filtrovanie a zrozumiteľný prázdny stav, keď žiadny projekt nevyhovuje. Over: 4 karty po otvorení, 2 po výbere Webový dizajn (projekt-001 a projekt-003), 4 po zrušení filtra. Over aj mobilné rozloženie, klávesnicu a funkčné odkazy. Vypíš zmenené súbory a výsledky kontrol; nedotýkaj sa iných projektov a nič nepublikuj.
```

### 🔎 Kontrola Zdrojových Zmien

1. Pri Git projekte použite `git status` a overte správny pracovný adresár a vetvu.
2. Skontrolujte `git diff` pred prijatím zmien.
3. Spustite relevantné testy a prezrite web v prehliadači.
4. Overte, že agent nezmenil nesúvisiace súbory ani nepridal nevyžiadané závislosti.
5. Commit, push a nasadenie vykonávajte iba ako samostatný schválený krok.

## 📱 Responsívny Dizajn a Prístupnosť

| Kontrola | Praktický Scenár |
| --- | --- |
| 📱 Mobilná šírka | Napríklad 360 px: obsah nepretŕča, navigácia je použiteľná |
| 📟 Tablet | Napríklad 768 px: prvky sa prispôsobia bez prekrývania |
| 🖥️ Desktop | Napríklad 1440 px: sekcie využívajú priestor bez neprimerane dlhých riadkov |
| ⌨️ Klávesnica | Tab, Shift+Tab a Enter; zreteľný fokus a dostupné ovládanie |
| 🔠 Čitateľnosť | Kontrast, veľkosť textu, logické poradie nadpisov |
| 🖼️ Obrázky | Zachovaný pomer strán a vhodný alternatívny text |

Uvedené šírky sú príklady testov, nie povinné breakpointy. Pri zmene z desktopu na mobil môže byť vhodné presunúť viacstĺpcové karty pod seba, zjednodušiť navigáciu a ponechať hlavné CTA dostupné. Základné ručné kontroly ešte nepredstavujú úplný audit prístupnosti.

### 🔁 Dopyt 4 - Oprava Náhľadu

**Účel:** opraviť jednu konkrétnu chybu zobrazenia bez zásahu do ostatných funkcií.

```text
G - Goal
Oprav rozloženie hlavnej sekcie tak, aby návštevník na mobilnej šírke vedel nájsť a použiť primárne CTA bez bočného rolovania.

C - Context
Desktopový vzhľad je schválený. Aktuálne sa pri úzkej obrazovke tlačidlo zobrazuje príliš nízko a text od neho nemá vhodný odstup. Nejde o nové zadanie celého webu.

S - Source
Použi aktuálnu verziu a priloženú snímku, na ktorej je problém viditeľný. Ostatné časti dizajnu sa riaď schváleným pôvodným návrhom.

E - Expectation
Uprav iba rozloženie a potrebné CSS hlavnej sekcie. Over, že tlačidlo vedie na pôvodnú adresu, je čitateľné a ovládateľné klávesnicou. Skontroluj šírky 360 a 768 px a desktop, zachovaj texty, funkcie a údaje. Vráť pracovný náhľad a stručný zoznam zmien; nepublikuj bez schválenia.
```

## 🧪 Praktické Testovanie

| Typ Testu | Čo Overiť |
| --- | --- |
| ✅ Funkčný | Navigácia, odkaz, filter alebo výpočet vykoná požadovanú akciu |
| ❌ Negatívny | Neplatný alebo prázdny vstup vyvolá zrozumiteľnú reakciu bez nechceného zápisu |
| 📏 Hraničný | Veľmi dlhý text, úzka obrazovka, žiadne výsledky alebo chýbajúci obrázok |
| 🔁 Regresný | Po zmene pôvodné funkcie stále fungujú |
| ♿ Prístupnosť | Ovládanie klávesnicou, popisy prvkov, fokus a čitateľnosť |
| 🔐 Prístupové pravidlá | Ak web pracuje so zdieľanými dátami, oprávnená osoba vidí len povolený obsah |

Pri prototypoch s jednoduchým filtrom skúste napríklad kategóriu s výsledkami, hľadanie bez zhody a obnovenie všetkých výsledkov. Pri obyčajnom portfóliu testujte skutočné odkazy a mobilné zobrazenie; netvrďte, že ste overili funkcie, ktoré stránka nemá.

## 🚦 Náhľad, Uložená Verzia, Nasadenie a Zdieľanie

| Stav | Význam |
| --- | --- |
| 🔍 Náhľad | Pracovné zobrazenie na posúdenie vzhľadu a funkcií |
| 💾 Uložená verzia | Zachovanie pracovného výstupu na neskoršiu kontrolu bez nasadenia |
| 🌐 Nasadený web | Web má reálnu nasadenú URL. Môže zostať súkromný alebo mať iné nastavené publikum |
| 👥 Sprístupnenie | Výber publika a oprávnení, prípadne zdieľanie odkazu |

Ak chcete výsledok najprv posúdiť, použite výslovný pokyn **Ulož verziu bez nasadenia**. Po kontrole otvorte web, overte jeho obsah a URL a až potom vyberte príslušné nastavenie zdieľania.

| Rozsah Prístupu | Použitie |
| --- | --- |
| 🔒 Súkromný | Pracovný prototyp pre vlastníka a prípadne správcu pracovného priestoru |
| 👤 Vybrané osoby | Iba konkrétni oprávnení pozvaní návštevníci |
| 🏢 Pracovný priestor | Interný web pre schválené publikum v organizácii |
| 🌍 Verejný | Web určený pre internet po kontrole obsahu a schválení |

Kopírovanie odkazu nemení nastavenie zdieľania. Rovnako prístup návštevníka k webu neudeľuje automaticky právo upravovať web ani prístup k cudzím pripojeným aplikáciám. Vlastnú doménu pripájajte len k doméne, ktorú máte pod kontrolou, podľa presných DNS záznamov z nastavení Sites.

## 🛡️ Bezpečnosť a Ochrana Údajov

1. Používajte vlastné alebo schválené fotografie, texty a skice. Cudzie logo a chránený obsah nepreberajte bez potrebného oprávnenia.
2. Na školenia používajte testovacie údaje. Odstráňte mená, kontaktné údaje, identifikátory a interné dokumenty, ktoré úloha nepotrebuje.
3. Heslá, tokeny, API kľúče a iné tajomstvá neukladajte do HTML, JavaScriptu, dopytov ani verejných repozitárov.
4. Pred použitím formulára určite, aké údaje skutočne potrebujete, kam sa ukladajú, kto k nim pristupuje a ako sa chránia.
5. Pri zdieľaných alebo osobných údajoch overte samostatné prístupy. Skrytie tlačidla v rozhraní samo osebe nechráni serverový záznam.
6. Nepripájajte živé účty, databázu alebo externé služby, ktoré cvičenie nepotrebuje.
7. Pred nasadením skontrolujte obsah, odkazy, formuláre, interakcie, povolenia a cieľové publikum.
8. Existujúci web zmeňte iba v dohodnutom rozsahu. Pri nevratnom odstránení webu vždy overte presný cieľ.

## 🧩 Praktické Projekty

### 👤 Dopyt 5 - Osobné Portfólio

Pracovný náhľad profesionálneho portfólia bez používateľských účtov. Používajte len vlastné alebo [testovacie podklady](materialy/weby/podklady-webu.md).

```text
G - Goal
Priprav osobné odborné portfólio, ktoré návštevníkovi predstaví moje schopnosti a projekty a ponúkne jednoduchý kontakt.

C - Context
Portfólio je určené pre dospelé odborné publikum. Použi slovenský jazyk, jednoducho čitateľné rozloženie a prístupný web. Nezbieraj žiadne údaje a nepridávaj prihlasovanie.

S - Source
Vychádzaj výlučne z vlastnej skice, schváleného profesijného textu, povolených fotografií a zoznamu projektov, ktoré ti priložím. Nepreberaj žiadny osobný údaj alebo tvrdenie navyše.

E - Expectation
Vytvor úvodný nadpis, prehľad štyroch projektov, sekciu o odborníkovi, kontaktný odkaz a responzívnu navigáciu. Over funkčné odkazy, rozloženie na mobile a desktope, čitateľnosť a klávesnicu. Ulož verziu bez nasadenia a uveď, čo ešte potrebuje potvrdenie.
```

### 🏢 Dopyt 6 - Firemná Služba

Informačný web pre menšiu spoločnosť bez živých formulárov, objednávok alebo platieb. Vzor: [testovacia skica](materialy/weby/skica-webu.svg) a [textové podklady](materialy/weby/podklady-webu.md).

```text
G - Goal
Navrhni jednostránkový web pre testovaciu menšiu spoločnosť, ktorý zrozumiteľne predstaví jej služby a pomôže návštevníkovi vybrať správny spôsob kontaktu.

C - Context
Záujemcovia porovnávajú poskytovateľov na mobile aj notebooku. Stránka má vysvetliť konkrétne prínosy bez neurčitých sľubov. V tejto fáze nepoužívame objednávky, platby, živé formuláre ani externé cookies.

S - Source
Použi iba schválené firemné texty, vlastnú skicu alebo návrh, povolené logo, brand manuál a fotografie. Ak sa údaj v podkladoch nenachádza, nechaj ho označený na doplnenie.

E - Expectation
Vytvor úvodnú sekciu, tri služby s opismi, FAQ a kontaktný odkaz. Over, že návštevník nájde odpovede na hlavné otázky, web funguje na mobile a linky vedú na správne ciele. Nepoužívaj neoverené ceny, recenzie ani dostupnosť. Ulož verziu bez nasadenia a vypíš otázky, ktoré má vlastník ešte potvrdiť.
```

### 📚 Dopyt 7 - Interný Rozcestník

Jednoduchý interný web na hľadanie zdrojov podľa kategórie. Ak nemáte schválené vlastné podklady, použite [anonymný katalóg projektov](materialy/weby/katalog-projektov.json) ako podklad s názvami, kategóriami, opismi a verejnými zdrojmi.

```text
G - Goal
Vytvor v Sites pracovný prototyp interného rozcestníka, ktorý členom tímu pomôže nájsť dokumenty a postupy podľa pracovnej situácie.

C - Context
Prototyp nesmie byť dostupný širokej verejnosti. V prvej fáze pracujeme s neosobnými testovacími záznamami a bez živého pripojenia k interným systémom. Používateľ má vedieť filtrovať obsah z mobilu aj z notebooku.

S - Source
Použi dodaný zoznam schválených vzorových dokumentov s názvom, stručným opisom, kategóriou a testovacím odkazom. Neprehľadávaj nič iné a nepreberaj skutočné interné súbory do verejného projektu.

E - Expectation
Vytvor kategórie, vyhľadávanie, karty zdrojov a zrozumiteľnú správu pri nulovej zhode. Over výber kategórie, prázdny stav, zrušenie filtra, správne linky a mobil. Ulož verziu bez nasadenia a navrhni, aké prístupové pravidlá by bolo treba pred prípadným interným zdieľaním preveriť.
```

## 💡 Tipy a Triky

1. Pred tvorbou ukážte agentovi obrázok a nechajte ho opísať viditeľné časti návrhu a chýbajúce požiadavky.
2. Väčšiu úlohu rozdeľte podľa sekcií, aby ste vedeli overiť každú zmenu samostatne.
3. Pri nefunkčnom prvku pošlite screenshot konkrétneho problému, popis vykonaného kroku a očakávaný výsledok.
4. Požiadajte o porovnanie s pôvodnou verziou, aby sa zachovali funkcie, ktoré už máte schválené.
5. Pri výstupe na mobil testujte skutočný prehliadač aj klávesnicu, nielen statický screenshot.
6. Vlastné logo a fotografie používajte z overených zdrojov a bez deformácie.
7. Pri internom prototype nepoužívajte produkčné údaje; najprv testujte s ukážkami.
8. Uložený návrh, súkromný nasadený web a verejne sprístupnený web rozlišujte aj pri odovzdávaní.

## ✅ Kontrolný Zoznam

- [ ] Web zodpovedá dohodnutému cieľu a vizuálnemu návrhu
- [ ] Texty, fotografie a odkazy sú schválené a pravdivé
- [ ] Mobilné, tabletové a desktopové zobrazenie je použiteľné
- [ ] Všetky relevantné odkazy a interakcie fungujú
- [ ] Navigácia klávesnicou, fokus a popisy sú overené
- [ ] Neobsahuje nadbytočné osobné údaje, heslá ani tajomstvá
- [ ] Prístupové pravidlá zodpovedajú požadovanému publiku
- [ ] Lokálny projekt obsahuje návod a prehľad skutočne vykonaných testov
- [ ] Stav výstupu je jasný: pracovná verzia, nasadený web alebo sprístupnenie
- [ ] Pred verejným nasadením prebehla samostatná kontrola a schválenie

## 📚 Oficiálne Zdroje

1. [OpenAI Help Center - Creating and using ChatGPT Sites](https://help.openai.com/en/articles/20001339-creating-and-using-chatgpt-sites)
2. [ChatGPT Learn - Sites](https://learn.chatgpt.com/docs/sites)
3. [ChatGPT Learn - Create a Site](https://learn.chatgpt.com/docs/sites/creating-a-site)
4. [ChatGPT Learn - Publish and Share](https://learn.chatgpt.com/docs/sites/publishing-and-sharing)
5. [OpenAI Help Center - Understanding responsibilities for ChatGPT Sites](https://help.openai.com/en/articles/20001337-understanding-responsibilities-for-your-chatgpt-sites)
6. [OpenAI - ChatGPT Codex](https://openai.com/codex/)
7. [OpenAI Developers - Codex](https://developers.openai.com/codex/)
8. [OpenAI Developers - Building frontend UIs with Codex and Figma](https://developers.openai.com/blog/building-frontend-uis-with-codex-and-figma)
9. [MDN - Responsive web design](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design)
10. [W3C - WCAG 2.2 Quick Reference](https://www.w3.org/WAI/WCAG22/quickref/)
11. [ChatGPT Learn - Slash commands](https://learn.chatgpt.com/docs/reference/slash-commands?surface=app)
12. [ChatGPT Learn - Long-running work](https://learn.chatgpt.com/docs/long-running-work)
13. [OpenAI Developers - Using Goals in Codex](https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex)
14. [ChatGPT Learn - ChatGPT Voice](https://learn.chatgpt.com/docs/features/voice)
15. [OpenAI Help Center - ChatGPT Voice](https://help.openai.com/en/articles/20001274-chatgpt-voice)
16. [OpenAI Help Center - Voice Dictation FAQ](https://help.openai.com/en/articles/12168547-voice-dictation-faq)
