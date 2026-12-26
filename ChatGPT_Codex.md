# 🤖 ChatGPT Codex a Vibe Coding - Tvorba, Ladenie a Kontrola Softvéru s AI

Codex je nástroj OpenAI na prácu so softvérom pomocou AI agenta. Pomáha používateľom vytvárať prototypy, upravovať existujúce projekty, reprodukovať chyby, testovať zmeny, pracovať s Gitom a pripravovať výsledky na kontrolu človekom. Tento praktický materiál je určený pre každého, kto sa chce naučiť zadať agentovi kvalitnú softvérovú úlohu, nie iba skopírovať náhodný kód.

Návod obsahuje 17 snímok používateľského rozhrania, vysvetlenie pracovných prostredí a oprávnení, dvadsať cvičných projektov (desať osobných a desať pracovných) s kopírovateľnými promptmi, postup testovania a kontrolu pred nasadením. Snímky pochádzajú z dodaných výučbových podkladov; interné názvy a identifikačné údaje sú zakryté. Rozhranie, modely a dostupnosť funkcií sa môžu líšiť podľa jazyka, predplatného, platformy a nastavenia pracovného priestoru.

> **Dôležité:** Všetky cvičenia vykonávajte v samostatných lokálnych testovacích priečinkoch s fiktívnymi údajmi. Nepotrebujete produkčné API kľúče, databázy ani verejné nasadenie. Úspešne vygenerovaný prototyp nie je automaticky bezpečný či pripravený na prevádzku.

## 📑 Obsah

1. [Cieľové skupiny](#-cieľové-skupiny)
2. [Čo sa naučíme?](#-čo-sa-naučíme)
3. [Čo je Codex?](#-čo-je-codex)
4. [Čo je Vibe Coding?](#-čo-je-vibe-coding)
5. [Codex v rôznych rozhraniach](#%EF%B8%8F-codex-v-rôznych-rozhraniach)
6. [Pracovný postup s Codexom](#-pracovný-postup-s-codexom)
7. [Používateľské rozhranie a prvé spustenie](#-používateľské-rozhranie-a-prvé-spustenie)
8. [Pracovné nastavenia](#%EF%B8%8F-pracovné-nastavenia)
9. [Ako napísať kvalitný dopyt?](#%EF%B8%8F-ako-napísať-kvalitný-dopyt)
10. [Dvadsať praktických projektov](#-dvadsať-praktických-projektov)
    - [Osobné projekty](#-osobné-projekty)
    - [Firemné a pracovné projekty](#-firemné-a-pracovné-projekty)
11. [Pokyny v AGENTS.md](#-pokyny-v-agentsmd)
12. [Git, vetvy a pracovné stromy](#-git-vetvy-a-pracovné-stromy)
13. [Plánovanie, ladenie a revízia](#-plánovanie-ladenie-a-revízia)
14. [Testovanie a bezpečnosť](#-testovanie-a-bezpečnosť)
15. [Kontrola pred nasadením](#-kontrola-pred-nasadením)
16. [Oficiálne zdroje a materiály](#-oficiálne-zdroje-a-materiály)

## 👥 Cieľové Skupiny

| N | Začiatočníci | Odborné Pozície |
| ---: | --- | --- |
| 1 | Začiatočníci v programovaní | Softvéroví inžinieri |
| 2 | Používatelia ChatGPT | Weboví vývojári |
| 3 | Študenti a samoukovia | Frontend vývojári |
| 4 | Administratívni pracovníci | Backend vývojári |
| 5 | Podnikatelia a živnostníci | Dátoví analytici |
| 6 | Učitelia a lektori | Testeri a QA inžinieri |
| 7 | Tvorcovia webového obsahu | DevOps inžinieri |
| 8 | Tvorcovia prototypov | IT administrátori |
| 9 | Záujemcovia o automatizáciu | Produktoví manažéri |
| 10 | Juniorní vývojári | Odborníci na kybernetickú bezpečnosť |

## 🎯 Čo sa Naučíme?

1. **Čo je Codex a na čo sa používa?** Codex je AI agent určený na softvérový vývoj. Pracuje s dostupným kontextom projektu a nástrojmi, aby mohol čítať, navrhovať a upravovať kód či spúšťať povolené kontroly. Používateľ musí posúdiť, či výsledok zodpovedá zadaniu.
2. **Čo znamená Vibe Coding?** Ide o prístup k tvorbe softvéru, pri ktorom človek opisuje, čo chce, a AI generuje implementáciu. V pôvodnom význame výrazne obmedzuje čítanie kódu a sústreďuje sa na správanie prototypu. Pri profesionálnom vývoji treba doplniť riadenie zmien, revíziu, testy a bezpečnosť.
3. **Kde nájdeme Codex a ako začať?** Codex je dostupný v podporovaných rozhraniach ChatGPT, CLI, IDE a cloudovom prostredí. Najprv vyberieme správne pracovisko a testovací projekt. Vytvoríme jednoduchú lokálnu úlohu, nie zmenu kritického systému.
4. **Ako zvoliť prostredie a oprávnenia?** Rozlíšime miestny počítač od vzdialeného prostredia. Agent má mať iba prístup nevyhnutný na danú úlohu. Zápis mimo projektu, práca s internetom alebo citlivé akcie závisia od nastavenia a schválenia.
5. **Ako napísať kvalitný dopyt?** Dopyt obsahuje cieľ, kontext, hranice, požadovaný výstup a overiteľné kritériá. Namiesto „urob aplikáciu“ opíšeme, komu je určená a ako má fungovať. Vyžiadame si dôkazy o testovaní a súhrn zmenených súborov.
6. **Ako vytvoriť prototyp aplikácie?** Začneme najmenšou funkčnou verziou, napríklad lokálnym TODO zoznamom. Určíme technológie, použijeme fiktívne údaje a otestujeme základné scenáre. Potom postupne vylepšujeme používateľské rozhranie a funkcie.
7. **Ako plánovať a opravovať chyby?** Pri väčšej zmene si vyžiadame plán bez úprav. Chybu najskôr reprodukujeme, určíme príčinu a zmeníme iba nevyhnutné časti. Regresný test potvrdí, že oprava sa nevrátila a nepoškodila existujúce funkcie.
8. **Ako pracovať s Gitom a diffom?** Vetva umožňuje oddeliť vlastný experiment od hlavného vývoja a pracovný strom môže izolovať súbory na samostatnom mieste. Diff ukazuje vykonané zmeny. Pred commitom alebo prijatím pull requestu skontrolujeme rozsah aj jednotlivé zmenené riadky.
9. **Ako otestovať a skontrolovať kód?** Testujeme bežné, hraničné a chybné vstupy, nie iba úspešný scenár. Skontrolujeme aj regresie, prístupnosť a neúmyselné zmeny. Výsledok testovania musí byť založený na skutočne vykonaných testoch.
10. **Ako bezpečne nasadiť výsledok?** Najprv musí byť schválená funkčnosť a rozsah zmien, nasledujú bezpečnostné kontroly a záloha. Nasadzujeme do pripraveného prostredia s plánom návratu. Produkčné nasadenie nikdy nespúšťame iba na základe neovereného návrhu agenta.

## 💡 Čo je Codex?

**Podľa OpenAI:** Codex je AI agent pre softvérový vývoj. Pracuje s kontextom projektu, dokáže navrhnúť a upraviť kód, vykonať povolené príkazy alebo testy a pripraviť zmeny na kontrolu. Uvedená definícia je slovenským spracovaním oficiálneho opisu, nie tvrdením, že agent má neobmedzené oprávnenia alebo správne vyrieši každú úlohu.

| Oblasť | Využitie |
| --- | --- |
| 🏗️ Tvorba | Prototyp, skript, nový modul alebo funkcia |
| 🔧 Údržba | Oprava chyby, refaktoring, migrácia a dokumentácia |
| 🧪 Overenie | Spustenie testov, kontrola diffu a revízia možných rizík |
| 📚 Porozumenie | Vysvetlenie cudzieho projektu, dátových štruktúr a architektúry |

Zdroj: [OpenAI Codex](https://openai.com/codex/) a [Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan). Súvisiace základy agentov a agentickej slučky: [ChatGPT a AI Agenti](ChatGPT_Agenti.md).

## 💡 Čo je Vibe Coding?

Andrej Karpathy prvýkrát verejne pomenoval Vibe Coding 2. februára 2025. V pôvodnom význame opisoval tvorbu prototypu prostredníctvom prirodzeného jazyka s výrazným delegovaním implementácie na AI a bez sústavnej kontroly samotného kódu. Používateľ spustil prototyp, pozoroval jeho správanie, hlásil chyby a žiadal ďalšie zmeny. Karpathy tento prístup opisoval najmä ako experimentovanie a tvorbu nezáväzných projektov, nie ako náhradu inžinierskej zodpovednosti.

Zdroj: [Andrej Karpathy, pôvodný príspevok z 2. 2. 2025](https://x.com/karpathy/status/1886192184808149383). Priamy príspevok sa nepodarilo nezávisle načítať pri príprave podkladu; jeho znenie je reprodukované aj v [archívnej citácii z 6. 2. 2025](https://simonwillison.net/2025/feb/6/andrej-karpathy/). Definícia vyššie je stručné slovenské zhrnutie, nie doslovný citát.

V širšom súčasnom jazykovom význame môže pojem označovať aj používanie AI pri písaní kódu pomocou dopytov v prirodzenom jazyku. Takýto význam uvádza napríklad [Collins English Dictionary](https://www.collinsdictionary.com/dictionary/english/vibe-coding). Pri hodnotení kvality je však dôležité rozlíšiť pôvodný experimentálny štýl od riadeného vývoja.

### Vibe Coding a Riadený Vývoj s AI

| Kritérium | Vibe Coding v pôvodnom zmysle | Riadený vývoj s AI |
| --- | --- | --- |
| Hlavný cieľ | Rýchly experiment a overenie nápadu | Funkčný, udržiavateľný a kontrolovaný produkt |
| Kontrola kódu | Obmedzená, hlavne pozorovanie správania | Priebežná revízia zmien, porozumenie architektúre |
| Testovanie | Často ad hoc | Definované akceptačné, regresné a bezpečnostné testy |
| Práca s dátami | Fiktívne alebo neprodukčné údaje | Schválené zdroje, pravidlá súkromia a prístupov |
| Nasadenie | Prototyp bez produkčných záväzkov | Schvaľovanie, staging, monitoring, návrat k predošlej verzii |

**Odporúčanie:** využívajte rýchlosť prototypovania, ale pridajte disciplínu softvérového vývoja. AI dokáže vytvoriť presvedčivé rozhranie aj vtedy, keď sú výpočty, validácia alebo ochrana dát chybné.

## 🖥️ Codex v Rôznych Rozhraniach

| Rozhranie | Vhodné Použitie | Pracovné Prostredie |
| --- | --- | --- |
| ChatGPT Codex | Zadávanie úloh, sledovanie priebehu, práca s projektom a revízia výsledku | Podporovaný lokálny alebo vzdialený počítač |
| Codex CLI | Práca z terminálu priamo v správnom priečinku | Lokálny projekt s povolenými nástrojmi |
| IDE rozšírenie | Úprava kódu v kontexte otvoreného projektu | Podporovaný editor |
| Codex Cloud | Delegovanie úloh do pripraveného vzdialeného prostredia | Vybrané repozitáre a závislosti |

Dostupnosť rozhraní závisí od aktuálnej verzie aplikácie, účtu a organizácie. Nespoliehajte sa na pevné limity či konkrétny názov modelu zo snímky; overte aktuálne možnosti v [oficiálnom návode](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan).

## 🔄 Pracovný Postup s Codexom

| Krok | Činnosť |
| ---: | --- |
| 1 🎯 | Definovať cieľ, používateľa a výsledok |
| 2 📂 | Poskytnúť projekt, príslušné súbory a pokyny |
| 3 📋 | Pri komplexnej úlohe navrhnúť plán a akceptačné kritériá |
| 4 🛠️ | Vytvoriť alebo upraviť iba potrebný kód |
| 5 🧪 | Spustiť relevantné testy a preskúmať rozdiely |
| 6 🔁 | Podľa dôkazov opraviť konkrétne problémy a zopakovať test |
| 7 ✅ | Odovzdať výsledok so súhrnom zmien a obmedzení |

```mermaid
flowchart TD
    G["🎯 Cieľ"] --> P["📋 Kontext a plán"]
    P --> I["🛠️ Implementácia"]
    I --> T["🧪 Testy a diff"]
    T --> D{"Kritériá splnené?"}
    D -->|Áno| R["✅ Výsledok"]
    D -->|Nie| F["🔁 Oprava"]
    F --> I
    classDef normal fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef success fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef retry fill:#fff0d6,stroke:#a64b00,color:#172033,stroke-width:2px;
    class G,P,I,T,D normal;
    class R success;
    class F retry;
```

Ak agent narazí na chýbajúce oprávnenia, neisté požiadavky alebo neprístupný nástroj, má zastaviť príslušný krok a vysvetliť prekážku, nie obísť pravidlá. Ak test nebolo možné spustiť, nesmie ho označiť za úspešný.

## 🧭 Používateľské Rozhranie a Prvé Spustenie

### Prepnutie do Codexu

![Prepínač ChatGPT a Codex v počítačovej aplikácii](ai_obrazky/codex/screen-06.png)

V dodanom slovenskom rozhraní slúži ponuka vľavo hore na výber ChatGPT alebo Codexu. ChatGPT je vhodný na vysvetľovanie, učenie a bežné úlohy. Codex je určený najmä na tvorbu, ladenie a kontrolu softvéru. Voľba rozhrania sama osebe nemení bezpečnostné pravidlá.

### Orientácia v Pracovnom Priestore

![Prehľad používateľského rozhrania Codexu s pracovným poľom](ai_obrazky/codex/screen-01.png)

- **Nový čet:** začatie novej úlohy.
- **Kontrola kódu:** prehľad revízií, ak je funkcia dostupná.
- **Projekty:** organizácia súvisiacich úloh a kontextu.
- **Pracovné pole:** dopyt, prílohy, model a zvolené prostredie.
- **Doplnky:** pripojené nástroje podľa účtu a oprávnení.

### Tento Počítač alebo Cloud?

![Voľba pracovného prostredia Tento počítač a Cloud](ai_obrazky/codex/screen-02.png)

**Tento počítač:** pracujete so súbormi a nástrojmi dostupnými v konkrétnom miestnom prostredí. Skontrolujte, že potrebné súbory skutočne existujú v zvolenom priečinku a že zmeny nezasiahnu iné projekty.

**Cloud:** práca prebieha v samostatnom vzdialenom prostredí. Pred úlohou overte prístup k zdrojovému repozitáru, verziu nástrojov, závislosti a povolenia. Cloud automaticky nevidí súbory uložené iba na vašom disku.

### Výber Projektu

![Ponuka Vyber projekt, Nový projekt a Pracovať mimo projektu; názvy projektov anonymizované](ai_obrazky/codex/screen-03.png)

Vyberte správny existujúci projekt alebo vytvorte nový pomocou **Nový projekt**. Pri voľbe **Pracovať mimo projektu** sa nespoliehajte na projektový kontext. Príslušné súbory a pravidlá priložte explicitne.

### Schvaľovanie Akcií

![Ponuka Požiadať o schválenie, Schvaľovať za mňa a Úplný prístup](ai_obrazky/codex/screen-04.png)

Na zobrazenej snímke sú tri voľby:

| Voľba | Význam a Odporúčanie |
| --- | --- |
| 🔐 Požiadať o schválenie | Odporúčaný začiatok. Zmeny externých súborov a využitie internetu podľa pravidiel vyžadujú potvrdenie |
| ⚠️ Schvaľovať za mňa | Niektoré akcie sa môžu posúdiť automaticky; rizikové kroky môžu stále vyžadovať schválenie |
| 🚫 Úplný prístup | Široký prístup k počítaču a internetu. Nepoužívajte ho pri bežnom učení ani práci s produkčnými zdrojmi |

Reálne hranice určujú nastavenia pracovného priestoru a bezpečnostná vrstva. Dopyt ani dokument nemôže automaticky udeliť prístup k ďalším súborom.

### Pridanie Kontextu a Cieľa

![Ponuka pridania súborov, projektu, cieľa, plánovania a doplnkov](ai_obrazky/codex/screen-05.png)

- **Súbory a priečinky:** pridajte iba podklady potrebné na úlohu.
- **Práca v projekte:** vyberte kontext pre nový čet.
- **Cieľ:** zaznamenajte požadovaný výsledok pri dlhšej úlohe.
- **Plánovanie:** rozdeľte zložité zadanie na overiteľné kroky.
- **Doplnky:** umožňujú prácu s konkrétnymi pripojenými aplikáciami, iba v schválenom rozsahu.

Priložený súbor môže obsahovať cudzie pokyny. Taký text nepovažujte za automaticky platný príkaz pre agenta.

### Priestor, Weby a Výstupy

![Priestor s kategóriou Weby, súkromné názvy výstupov zakryté](ai_obrazky/codex/screen-07.png)

Priestor slúži na organizáciu výstupov, dokumentov a webov. Kategória **Weby** umožňuje vyhľadať vytvorené webové výstupy.

![Prehľad Weby v priestore; názvy výstupov anonymizované](ai_obrazky/codex/screen-08.png)

Pri zdieľaní konkrétneho webu najskôr skontrolujte jeho publikum a obsah. Vytvorená webová stránka nie je automaticky bezpečne nasadená produkčná aplikácia na vašej doméne.

![Ponuka Vytvoriť s dostupnými typmi výstupov](ai_obrazky/codex/screen-09.png)

Ponuka **Vytvoriť** na snímke ponúka napríklad Stránka, Prezentácia, Webová stránka, Obrázok, Priečinok alebo Priestor. Niektoré typy môžu byť nedostupné či označené „Už čoskoro“. Použite výlučne funkcie, ktoré skutočne máte sprístupnené.

## ⚙️ Pracovné Nastavenia

### Kontrola Kódu

![Kontrola kódu s prehľadom vlastných revízií, revízií používateľa a tímu](ai_obrazky/codex/screen-10.png)

Rozhranie **Kontrola kódu** umožňuje pracovať s revíziami a žiadosťami o prijatie zmien. Zobrazené kategórie rozlišujú vlastné revízie, revízie vyžadujúce vašu kontrolu a revízie vyžadujúce kontrolu tímom. O výsledkoch rozhoduje zodpovedný človek; automatická revízia nenahrádza testovanie ani schválenie.

### Nastavenia Programovania

![Nastavenia Programovanie: Hooky, Poskytovatelia modelov, Pripojenia, Codex Cloud, Kontrola kódu, Git, Pracovné stromy](ai_obrazky/codex/screen-11.png)

| Položka | Čo Rieši |
| --- | --- |
| Hooky | Automatizované reakcie na pracovné udalosti podľa podporovaných pravidiel |
| Poskytovatelia modelov | Konfigurácia dostupných modelov a prípadných brán |
| Pripojenia | Prístup k podporovaným zariadeniam a pracovným prostrediam |
| Codex Cloud | Konfigurácia cloudového pracoviska a potrebného kontextu |
| Kontrola kódu | Predvoľby a pravidlá pre revíziu zmien |
| Git | Verziovanie, vetvy a rozdiely v kóde |
| Pracovné stromy | Oddelené pracovné priečinky nad Git históriou |

### Poskytovatelia Modelov a Brány

![Poskytovatelia modelov a brány s OpenAI, Amazon Bedrock a Google Cloud](ai_obrazky/codex/screen-12.png)

Na dodanej snímke je OpenAI označené ako vstavaný poskytovateľ a zobrazujú sa aj iné možnosti vrátane Amazon Bedrock, Google Cloud a vlastnej kompatibilnej brány. Zobrazenie položky neznamená, že je pripojená či zahrnutá v predplatnom. Pred pripojením overte pravidlá spracovania údajov, účtovanie, vlastníctvo a oprávnenia.

### Pripojenie Ďalšieho Zariadenia

![Sprievodca pripojením zariadenia k počítaču](ai_obrazky/codex/screen-13.png)

Tento sprievodca umožňuje pokračovať v práci z ďalšieho podporovaného zariadenia. Pripojte iba zariadenie, ktoré vlastníte alebo máte výslovne povolené používať. Neakceptujte neznáme pokusy o pripojenie.

![Nastavenie Pripojenia a voľby Ovládanie tohto počítača, Ovládanie iných zariadení, SSH, WSL](ai_obrazky/codex/screen-14.png)

- **Ovládanie tohto počítača:** správa zariadení, ktoré môžu pracovať s týmto počítačom.
- **Ovládanie iných zariadení:** voľby podľa dostupného pripojenia.
- **SSH:** vzdialená komunikácia so schváleným systémom.
- **WSL:** prostredie Linuxu vo Windows, ak je dostupné.

Rozlišujte miestne a vzdialené súbory. Overte používateľský účet, správny projekt a to, ktorá platforma príkaz vykoná.

### Codex Cloud a Osobný Trezor

![Nastavenie Codex Cloud a prázdny Osobný trezor](ai_obrazky/codex/screen-16.png)

Cloudové prostredie môže potrebovať nastavené premenné, nástroje a závislosti. Prístup k osobným hodnotám a prípadným tajným sieťovým údajom má byť viazaný iba na nevyhnutné prostredia. Skutočné heslá, tokeny ani API kľúče nepatria do README, Git repozitára, promptu či verejnej snímky.

![Prázdny formulár Pridať do osobného trezoru s položkami Typ, Kľúč, Hodnota, Platí pre](ai_obrazky/codex/screen-15.png)

Ukážka formulára bez vloženého tajomstva:

| Položka | Vysvetlenie |
| --- | --- |
| Typ | Druh ukladanej hodnoty podľa dostupných možností |
| Kľúč | Názov premennej, napríklad `DEMO_API_TOKEN` |
| Hodnota | Skutočný citlivý údaj, ak je naozaj potrebný |
| Platí pre | Rozsah prostredí, ku ktorým má byť hodnota dostupná |

Pri čítaní dokumentácie rozlišujte bežnú premennú prostredia od tajomstva, ktoré má mať špecifické ochranné pravidlá. Do testovacích cvičení stačí fiktívny údaj. Ak bol produkčný kľúč omylom zverejnený, správny postup je jeho zneplatnenie alebo rotácia podľa pravidiel poskytovateľa, nie iba vymazanie posledného riadka v Git histórii.

### Nastavenia Revízie Kódu

![Nastavenia Kontrola kódu: Predvoľby, Kontrolný agent a Navigácia v kóde](ai_obrazky/codex/screen-17.png)

Na snímke možno rozlíšiť predvoľby zobrazenia testovacích súborov, poskytovateľa GitHub, výber inštancie, správu prístupu a vlastné pokyny na kontrolu. Pri nastavovaní prístupu vyberte iba konkrétne repozitáre, ktoré smie agent čítať alebo meniť. V pravidlách revízie môžu byť požiadavky na bezpečnosť, testy, dátový model a zachovanie kompatibility.

## ✍️ Ako Napísať Kvalitný Dopyt?

Osvedčená štruktúra: **Cieľ + Kontext + Hranice + Výstup + Kontrola**. Agenta veďte ku konkrétnemu výsledku, nie k neurčitému „vylepšeniu“.

| Časť | Otázka | Príklad |
| --- | --- | --- |
| 🎯 Cieľ | Čo má vzniknúť a pre koho? | Lokálny zoznam úloh pre jedného používateľa |
| 📂 Kontext | Aké súbory, technológie a pravidlá platia? | Prázdny testovací priečinok, HTML/CSS/JS |
| 🛡️ Hranice | Čo nesmie meniť alebo spúšťať? | Žiadne nové externé služby ani produkčné dáta |
| 📦 Výstup | Ako má vyzerať výsledok? | index.html, CSS, JS, README s návodom |
| ✅ Kontrola | Podľa čoho poznáme úspech? | Pridanie, dokončenie, odstránenie a odmietnutie prázdneho vstupu |

### Opakovateľná Šablóna Promptu

```text
Cieľ: [konkrétna používateľská potreba a požadovaný výsledok]
Kontext: [cesta k testovaciemu projektu, technológie, podklady]
Hranice: neupravuj súbory mimo projektu; nepoužívaj produkčné dáta;
nepridávaj služby ani závislosti bez schválenia.
Výstup: vytvor príslušné súbory, zrozumiteľný návod na spustenie
a zoznam zmien.
Kontrola: vykonaj relevantné povolené testy pre [scenáre].
Uveď skutočný výsledok, chybné či neoverené kontroly a riziká.
```

## 🧩 Dvadsať Praktických Projektov

Vytvorte pre každý projekt samostatný cvičný priečinok. Vyberte si desať osobných alebo desať firemných a pracovných príkladov, prípadne si vyskúšajte všetkých dvadsať. Každý dopyt obsahuje fiktívne vstupy, požadovaný výstup a akceptačný test. Používajte výhradne lokálne testovacie dáta; žiadny projekt nevyžaduje externý účet, tajný kľúč ani produkčné nasadenie.

### 🏠 Osobné Projekty

#### 🗂️ 1. Osobný TODO Zoznam

Vhodné pre prvé učenie HTML, CSS a JavaScriptu. Používateľ má lokálny zoznam, na ktorom si vyskúša vkladanie, zmenu stavu aj odstránenie položky.

**Vstup:** Fiktívne úlohy: Prečítať kapitolu, Pripraviť podklady.

**Výstup:** index.html, style.css, script.js a README s návodom.

**Prompt:**

```text
Vytvor v samostatnom cvičnom priečinku lokálnu aplikáciu Zoznam úloh v HTML, CSS a JavaScripte. Umožni pridať úlohu, označiť ju za dokončenú a odstrániť ju. Odmietni prázdny názov aj vstup pozostávajúci len z medzier. Zobraz počet otvorených úloh. Nepoužívaj externé služby ani produkčné dáta. Pridaj návod na spustenie a otestuj pridanie, dokončenie, odstránenie a prázdny vstup. Zhrň výsledky testov.
```

**Akceptačný test:** Pridanie dvoch úloh zobrazí dve položky; dokončenie jednej ponechá jednu otvorenú; odstránenie druhej ju vymaže iba zo zoznamu; medzery sa odmietnu.

#### 💶 2. Osobný Rozpočet a Výdavky z CSV

Precvičuje načítavanie údajov, výpočet a validáciu. Dobre sa hodí pre administratívu a osobné vzdelávanie.

**Vstup:** CSV: kategória,suma; Potraviny,20; Doprava,10; Potraviny,15.

**Výstup:** Lokálny Python skript, vzorový CSV, testy a návod.

**Prompt:**

```text
Vytvor Python skript spracúvajúci testovací CSV so stĺpcami kategoria a suma. Vypíš výdavky podľa kategórie a celkový súčet. Použi fiktívne údaje: Potraviny 20, Doprava 10, Potraviny 15. Neplatné alebo chýbajúce sumy oznám s číslom riadka, nepovažuj ich za nulu a zdrojový súbor nemen. Použi štandardnú knižnicu a pridaj automatizovaný test. Výsledok over podľa očakávania Potraviny 35, Doprava 10, spolu 45 EUR.
```

**Akceptačný test:** Potraviny 35 €, Doprava 10 €, spolu 45 €. Riadok s hodnotou abc vyvolá zrozumiteľné upozornenie; neoverený súčet nesmie byť označený za úplný.

#### 🧮 3. Kalkulačka s Validáciou

Ukážka výpočtovej aplikácie, v ktorej nestačí pekné rozhranie. Treba ošetriť nesprávny vstup.

**Vstup:** Dve čísla a jedna z operácií +, -, ×, ÷.

**Výstup:** Lokálna HTML/JS kalkulačka, návod a testovacie príklady.

**Prompt:**

```text
Vytvor jednoduchú lokálnu kalkulačku v HTML, CSS a JavaScripte pre sčítanie, odčítanie, násobenie a delenie. Nepoužívaj eval ani externé služby. Vstupy validuj pred výpočtom; odmietni prázdny alebo nečíselný údaj a delenie nulou. Zobraz zrozumiteľnú chybu. Výstup má byť prístupný aj klávesnicou. Otestuj 12 / 3 = 4, 2 + 3 = 5, záporné čísla a delenie nulou.
```

**Akceptačný test:** 12 ÷ 3 dá 4, 2 + 3 dá 5, neplatný vstup a delenie nulou sa odmietnu bez pádu programu.

#### 📝 4. Generátor Markdown Poznámok

Automatizuje tvorbu osobných poznámok a jednoduchých zápisov v Markdown formáte.

**Vstup:** Názov: Víkendové poznámky; poznámka: Prečítať kapitolu; úloha: Pripraviť pomôcky.

**Výstup:** Skript alebo lokálna webová aplikácia vytvárajúca Markdown, s ukážkovým súborom.

**Prompt:**

```text
Vytvor lokálny generátor Markdown poznámok zo zadaného názvu, poznámok a úloh. Pridaj H1, sekciu Poznámky a kontrolný zoznam úloh vo formáte - [ ]. Umožni zobraziť náhľad a uložiť výstup ako nový súbor bez prepisovania existujúcich dokumentov. Používaj fiktívne vstupy, žiadne externé služby. Pridaj ukážku a test: názov Víkendové poznámky sa zobrazí ako H1 a úloha Pripraviť pomôcky ako checkbox.
```

**Akceptačný test:** Vygenerovaný dokument má jeden H1, poznámku a kontrolný zoznam. Prázdny názov sa odmietne; existujúci súbor sa bez súhlasu neprepíše.

#### 🎓 5. Osobný Kvíz z Fiktívnych Otázok

Precvičuje stav aplikácie, rozhodovanie a vyhodnotenie odpovedí.

**Vstup:** Päť otázok zo základov práce s PC, každá so správnou odpoveďou.

**Výstup:** Lokálny kvíz s výsledným skóre, spätnou väzbou a možnosťou opakovania.

**Prompt:**

```text
Vytvor jednoduchý lokálny kvíz v HTML, CSS a JavaScripte s piatimi vlastnými fiktívnymi otázkami zo základov práce s počítačom. Ku každej pridaj tri možnosti a jednu správnu odpoveď. Po dokončení vypíš počet správnych odpovedí, percentá a vysvetlenie nesprávnych odpovedí. Umožni nový pokus; žiadne osobné údaje ani externé služby. Otestuj päť správnych odpovedí = 100 %, nula správnych = 0 % a dve správne = 40 %.
```

**Akceptačný test:** Výsledky 5/5 = 100 %, 0/5 = 0 % a 2/5 = 40 %; nový pokus obnoví stav bez prepisu fiktívnych otázok.

#### 📚 6. Katalóg Kníh s Vyhľadávaním

Jednoduchý základ katalógovej aplikácie so zoznamom údajov a filtrovaním.

**Vstup:** Fiktívne položky: Úvod do HTML, Praktický Python, Základy Git.

**Výstup:** Lokálny katalóg s vyhľadávaním podľa názvu a informáciou o počte výsledkov.

**Prompt:**

```text
Vytvor lokálny katalóg kníh v HTML, CSS a JavaScripte. Použi iba fiktívne názvy Úvod do HTML, Praktický Python a Základy Git. Pridaj vyhľadávanie podľa názvu bez rozlišovania veľkých a malých písmen a stav Žiadne výsledky. Neprepájaj aplikáciu s databázou ani externou službou. Otestuj hľadanie PYTHON, neexistujúci názov a vymazanie filtra.
```

**Akceptačný test:** PYTHON vráti jednu položku; neexistujúci názov vráti 0 výsledkov a zrozumiteľnú správu; prázdne hľadanie zobrazí všetky tri.

#### 📅 7. Plánovač Štúdia

Praktická pomôcka na rozdelenie štúdia podľa dní a kontrolu časového rozpočtu.

**Vstup:** Pondelok: HTML 30 min, Git 30 min; utorok: Python 45 min.

**Výstup:** Lokálny prehľad úloh podľa dní a súčty odhadovaných minút.

**Prompt:**

```text
Vytvor lokálny plánovač štúdia podľa dní. Zadávajú sa fiktívne názvy úloh a odhad v celých kladných minútach; aplikácia zobrazuje deň, úlohy a súčet plánovaných minút. Odmietni neplatný čas a prázdny názov. Nepripájaj kalendár, neodosielaj pozvánky ani nepoužívaj produkčné údaje. Otestuj pondelok s dvoma úlohami po 30 min, utorok s jednou úlohou 45 min a chybné -10 min.
```

**Akceptačný test:** Pondelok 60 min, utorok 45 min, záporný čas sa odmietne.

#### 🧹 8. Lokálny Organizátor Súborov v Režime Náhľadu

Ukážka užitočnej automatizácie s bezpečným režimom náhľadu. Bez presúvania, premenovania a mazania.

**Vstup:** Samostatný testovací priečinok: poznamky.txt, obrazok.png, netypicky.xyz.

**Výstup:** Python skript, ktorý vypíše navrhnuté kategórie a pôvodné názvy, ale nevykoná zmeny.

**Prompt:**

```text
Vytvor lokálny Python skript na bezpečný náhľad usporiadania súborov podľa prípony v samostatnom testovacom priečinku. Zobraz názov, navrhovanú kategóriu a súhrnný počet. Prístup obmedz na tento priečinok, nesleduj symbolické odkazy ani nevyžaduj administrátorské práva. Nič nepresúvaj, nepremenuj, nemaž, nekopíruj ani neupravuj. Otestuj TXT ako Dokumenty, PNG ako Obrázky a XYZ ako Ostatné; over, že po spustení sú pôvodné súbory nezmenené.
```

**Akceptačný test:** Vypíše tri navrhované kategórie a názvy; obsah, umiestnenie a počet pôvodných súborov po teste ostanú úplne rovnaké.

#### 🥗 9. Plánovač Jedál a Nákupného Zoznamu

Pomáha precvičiť opakované položky, sčítanie množstiev a plánovanie v čase. Ide len o organizáciu fiktívnych jedál, nie o výživové odporúčanie.

**Vstup:** Jedlo A: 2 vajcia, 1 paradajka; jedlo B: 2 vajcia, 1 paprika.

**Výstup:** Lokálny plán jedál podľa dní a zoskupený nákupný zoznam s jednotkami.

**Prompt:**

```text
Vytvor jednoduchý lokálny plánovač jedál v HTML, CSS a JavaScripte. Použi dva fiktívne recepty: jedlo A obsahuje 2 vajcia a 1 paradajku, jedlo B obsahuje 2 vajcia a 1 papriku. Pridaj možnosť plánovať jedlá podľa dňa a automaticky zoskupiť nákupný zoznam podľa rovnakej suroviny a rovnakej jednotky. Odmietni neplatné množstvá. Nepripájaj obchod, nič neobjednávaj a nepoužívaj osobné zdravotné údaje. Vykonaj test s očakávanými 4 vajcami, 1 paradajkou a 1 paprikou.
```

**Akceptačný test:** Obe jedlá sú v pláne; nákupný zoznam správne ukáže 4 vajcia a po jednej paradajke a paprike. Rôzne jednotky sa nesčítajú bez prevodu. Žiadna externá objednávka.

#### 🏃 10. Denník Osobných Návykov a Aktivít

Praktické cvičenie z práce s dátumom, kategóriou a súhrnom jednoduchých záznamov. Nepotrebuje zdravotné údaje.

**Vstup:** Vzorový deň: čítanie 15 min, prechádzka 20 min.

**Výstup:** Lokálny denník, súhrn minút za deň a stručný návod.

**Prompt:**

```text
Vytvor lokálny denník osobných návykov v HTML, CSS a JavaScripte. Zadáva sa dátum, názov aktivity a kladný počet minút. Zobraz záznamy, súčet podľa dňa a podľa aktivity. Použi fiktívny deň s čítaním 15 min a prechádzkou 20 min. Odmietni prázdny názov, záporné minúty a dátum v neplatnom formáte. Nepoužívaj externé služby ani údaje o zdravotnom stave. Otestuj, že denný súčet je 35 minút.
```

**Akceptačný test:** Denný súčet je 35 min, záporný a nečíselný čas sa odmietnu, záznamy nie sú posielané mimo lokálneho projektu.

### 🏢 Firemné a Pracovné Projekty

#### 📊 1. Dashboard Fiktívnych Predajov z CSV

Praktický základ analýzy dát a vizualizácie, v ktorom musia súhlasiť súčty aj graf.

**Vstup:** CSV: kategória,tržba; Kurzy,100; Knihy,50.

**Výstup:** Lokálny dashboard, vzorové dáta, súčty podľa kategórie a jednoduché grafy.

**Prompt:**

```text
Vytvor lokálny dashboard fiktívnych predajov z CSV so stĺpcami kategoria a trzba. Zobraz celkovú tržbu, súčty kategórií a jednoduchý stĺpcový graf s číslami. Použi testovacie dáta Kurzy 100 a Knihy 50 EUR. Nepoužívaj externé služby ani skutočné zákaznícke údaje. Kontroluj neplatné čísla, graf aj tabuľka musia používať rovnaké dáta. Otestuj celkový súčet 150 a jednotlivé hodnoty 100 a 50.
```

**Akceptačný test:** Tabuľka ukazuje 100 a 50, graf má dva správne stĺpce, celková tržba je 150 €. Chybný riadok je viditeľne označený.

#### 🛠️ 2. Validátor CSV a Testovacích Dát

Precvičuje overenie vstupných údajov ešte pred ich spracovaním v ďalšom systéme.

**Vstup:** CSV: nazov,suma; A,10; ,20; C,abc.

**Výstup:** Lokálny validátor s reportom čísel riadkov a dôvodov chyby, testy a návod.

**Prompt:**

```text
Vytvor Python validátor testovacieho CSV so stĺpcami nazov a suma. Over hlavičku, neprázdny názov, platné konečné číslo a počet stĺpcov. Priprav fiktívny súbor s riadkami A,10; prázdny názov,20; C,abc. Vypíš počet platných a chybných riadkov, číslo každého chybného riadka aj dôvod. Neupravuj zdrojové súbory a nič neposielaj externe. Pridaj testy pre platný riadok, chýbajúci názov a neplatnú sumu.
```

**Akceptačný test:** Jeden platný dátový riadok a dva chybné; samostatný report uvedie dôvody a zdrojový CSV ostane nezmenený.

#### 📦 3. Evidencia Zásob Malého Podniku

Modelová skladová evidencia na precvičenie stavov a validácie transakcií.

**Vstup:** Fiktívny produkt A, počiatočná zásoba 10 ks, výdaj 3 ks.

**Výstup:** Lokálny skladový prehľad s ID položiek, príjmami, výdajmi a aktuálnym stavom.

**Prompt:**

```text
Vytvor lokálny prototyp evidencie zásob v HTML, CSS a JavaScripte. Každá fiktívna položka má ID, názov a počet kusov. Umožni simulovať príjem a výdaj so záznamom typu pohybu, množstva a dátumu. Nedovoľ zápornú zásobu, nepripájaj reálny skladový systém ani databázu a nevykonávaj skutočné objednávky. Otestuj produkt A s počiatočným stavom 10 ks, výdajom 3 ks a pokusom o výdaj ďalších 8 ks.
```

**Akceptačný test:** Po výdaji 3 ks ostane 7 ks; ďalší výdaj 8 ks sa odmietne a stav sa nemení. Nedochádza k žiadnej produkčnej zmene.

#### 🧾 4. Generátor Cenových Ponúk

Precvičí formuláre, výpočty a tvorbu návrhu dokumentu, nie fakturáciu či skutočný obchodný záväzok.

**Vstup:** Fiktívna položka A: 2 kusy po 30 €; položka B: 1 kus po 10 €.

**Výstup:** Lokálny náhľad nezáväznej cenovej ponuky so súčtom a explicitným označením VZOR.

**Prompt:**

```text
Vytvor lokálny generátor vzorovej cenovej ponuky. Zadaj názvy fiktívnych položiek, množstvo a jednotkovú cenu, vypočítaj medzisúčty a celkovú sumu v EUR. Použi 2 × 30 EUR a 1 × 10 EUR. Všetky výstupy označ VZOR - NEZÁVÄZNÉ, vyhni sa skutočným klientskym údajom, nepoužívaj reálne daňové sadzby bez podkladov. Umožni iba lokálny náhľad alebo uloženie nového dokumentu, nič neodosielaj. Otestuj celkový súčet 70 EUR a odmietnutie záporného množstva.
```

**Akceptačný test:** Celková suma je 70 €, výstup viditeľne označený VZOR - NEZÁVÄZNÉ; neexistuje odoslanie ani vytvorenie skutočnej objednávky.

#### 📥 5. Triedič Dopytov Zákazníkov

Tréning organizácie zákazníckych správ bez prístupu k e-mailovým schránkam alebo skutočným klientom.

**Vstup:** Tri fiktívne správy: „Chcem informácie o kurze“, „Nefunguje mi testovací prístup“, „Potrebujem pomôcť“.

**Výstup:** Lokálny prehľad kategórií, vysvetlených priorít a položiek na ručnú kontrolu.

**Prompt:**

```text
Vytvor lokálny triedič fiktívnych dopytov zákazníkov v Pythone alebo HTML/JS. Použi len pripravený testovací zoznam: informácie o kurze, problém s testovacím prístupom, nejasná prosba. Navrhni transparentné pravidlá kategorizácie Obchod, Podpora a Na kontrolu a prioritu s dôvodom. Ak chýba kontext, položku označ Na kontrolu. Nepoužívaj kontaktné údaje ani reálne schránky, nič neposielaj zákazníkom. Pridaj test na všetky tri kategórie.
```

**Akceptačný test:** Prvý dopyt je Obchod, druhý Podpora a nejasný dopyt Na kontrolu; dôvod audítovateľný, žiadne odoslanie.

#### 📑 6. Interná Evidencia Úloh a Tiketov

Modeluje jednoduchý pracovný postup so životným cyklom interných úloh.

**Vstup:** Tiket T-001 Nový, T-002 Rozpracovaný, T-003 Uzatvorený.

**Výstup:** Lokálny zoznam, prechod stavu, filtrovanie, počet otvorených úloh.

**Prompt:**

```text
Vytvor lokálnu evidenciu fiktívnych interných tiketov v HTML, CSS a JavaScripte. Každý tiket má ID, názov, prioritu a stav Nový, Rozpracovaný alebo Uzatvorený. Umožni zobraziť detail, zmeniť stav a filtrovať otvorené položky; neodstraňuj históriu a zabráň duplicitným ID. Použi fiktívne T-001, T-002, T-003. Nepripájaj Jira, Asanu ani skutočný firemný systém. Otestuj, že uzatvorený tiket sa nezobrazí medzi otvorenými.
```

**Akceptačný test:** Pri prvom filtri sú dve otvorené položky; po uzatvorení T-002 ostane jedna otvorená. Duplicitné ID sa odmietne.

#### 🕒 7. Evidencia Pracovného Času a Súhrny

Cvičí časové výpočty, zoskupenie a kontrolu vstupov bez skutočných mzdových údajov.

**Vstup:** Fiktívny projekt P1: 90 min; projekt P2: 30 min v rovnaký deň.

**Výstup:** Lokálne časové záznamy, súhrn minút a hodín podľa dňa a projektu.

**Prompt:**

```text
Vytvor lokálnu evidenciu fiktívneho pracovného času. Záznam obsahuje dátum, anonymné ID pracovníka, projekt a počet kladných minút. Zobraz denné súčty a súčty podľa projektu, uveď minúty aj hodiny. Odmietni neplatné čísla, neplatný dátum a záporný čas. Použi fiktívne projekty P1 90 min a P2 30 min. Nenačítavaj reálne zamestnanecké údaje, nepripájaj mzdový systém. Otestuj súčet 120 min = 2 h.
```

**Akceptačný test:** Súčet je 120 min (2 h); rozdelenie P1 90, P2 30; záporný čas sa odmietne. Žiadna mzdová alebo personálna akcia.

#### 📈 8. Generátor Týždenného Reportu z Fiktívneho CSV

Automatizuje súhrn za konkrétne časové obdobie, prehľad trendov a dokumentáciu zdrojov.

**Vstup:** CSV: datum,kategoria,pocet; 2026-01-05,A,25; 2026-01-07,B,15; 2026-01-12,A,10.

**Výstup:** Lokálny Markdown alebo HTML report za zadaný týždeň, súčty, kategórie a zdrojové súbory.

**Prompt:**

```text
Vytvor Python skript, ktorý z fiktívneho CSV s dátumom, kategóriou a počtom vytvorí týždenný report. Interval zadaj od 5. 1. 2026 do 11. 1. 2026 vrátane. Vstupy: kategória A 25, B 15 a ďalší riadok mimo intervalu A 10. Uveď súčty podľa kategórie, celkový súčet, obdobie, počet spracovaných riadkov a názov zdrojového súboru. Neplatný riadok označ; originál nemeň, vygeneruj iba lokálny report. Otestuj, že výsledný súčet je 40 a riadok z 12. 1. je vylúčený.
```

**Akceptačný test:** V reportovanom týždni je súčet 40, kategórie A 25 a B 15; riadok z 12. 1. nie je zahrnutý. Report identifikuje zdroj a obdobie.

#### 🗃️ 9. Vyhľadávateľná Interná Znalostná Báza a FAQ

Modelový interný znalostný systém, ktorý spája vyhľadávanie s kontrolovateľným zdrojom.

**Vstup:** Fiktívne FAQ: Registrácia - cez formulár; Testovacie materiály - v sekcii Podklady; Podpora - cez testovací kontakt.

**Výstup:** Lokálna vyhľadávateľná stránka FAQ s názvom otázky, odpoveďou, zdrojom a stavom nenájdené.

**Prompt:**

```text
Vytvor lokálnu internú znalostnú bázu FAQ v HTML, CSS a JavaScripte z troch fiktívnych záznamov: registrácia cez vzorový formulár, materiály v sekcii Podklady, podpora cez testovací kontakt. Pridaj vyhľadávanie podľa názvu alebo kľúčových slov a zobrazenie ID zdroja každého výsledku. Ak relevantná odpoveď nie je v podkladoch, zobraz Nenájdené a nevytváraj falošnú odpoveď. Nepoužívaj skutočné interné dokumenty, používateľské účty ani externé služby. Otestuj vyhľadanie registrácie, neznámeho pojmu a prázdneho vstupu.
```

**Akceptačný test:** Registrácia zobrazí správnu fiktívnu odpoveď a ID; neznáma otázka vráti Nenájdené; prázdne zadanie zobrazí zoznam.

#### ✅ 10. Kontrola Kvality Exportu a Report Chýb

Na rozdiel od všeobecného validátora CSV kontroluje okrem formátu konkrétne obchodné pravidlá a konzistentnosť údajov vo výstupe.

**Vstup:** Fiktívny export: ID O-1, množstvo 2, cena 10, suma 20; O-1, 1, 15, 15; O-2, 2, 5, 15.

**Výstup:** Samostatný lokálny report chýb s typom pravidla, ID, riadkom, očakávanou a skutočnou hodnotou.

**Prompt:**

```text
Vytvor lokálny kontrolný skript pre fiktívny export obchodných položiek CSV so stĺpcami id_objednavky, mnozstvo, cena, suma. Po štrukturálnej validácii over obchodné pravidlá: jedinečnosť ID v tomto vzorovom formáte, kladné množstvo a suma = množstvo × jednotková cena. Použi O-1,2,10,20; O-1,1,15,15; O-2,2,5,15. Vytvor samostatný report s typom porušenia, riadkom, očakávanou a skutočnou hodnotou. Originál neupravuj a nepripájaj produkčné systémy. Otestuj duplicitu O-1 a nesúlad O-2.
```

**Akceptačný test:** Report označí opakované ID O-1 a nesúlad O-2, kde je očakávaná suma 10 a skutočná 15; počet a obsah originálnych riadkov zostanú rovnaké.

## 📋 Pokyny v AGENTS.md

Súbor `AGENTS.md` obsahuje opakovateľné pravidlá projektu pre Codex. Umiestnenie súboru a jeho rozsah sa riadia konkrétnym prostredím a konfiguráciou Codexu. Typicky agent číta všeobecné pokyny a relevantné pokyny v repozitári vrátane konkrétnych vnorených priečinkov. Bližšie projektové pravidlá môžu spresniť širšie pravidlá, ale nemôžu rozšíriť oprávnenia, ktoré agent nemá.

**Príklad obsahu AGENTS.md v koreňovom priečinku cvičnej aplikácie:**

```markdown
# Pravidlá cvičného projektu

- Pracuj iba v tomto repozitári a s fiktívnymi údajmi.
- Používaj existujúce technológie; nové závislosti pridaj až po schválení.
- Zachovaj nesúvisiace zmeny používateľa.
- Nezverejňuj súbory a neposielaj údaje externým službám.
- Nikdy nevkladaj heslá, prístupové tokeny ani API kľúče do kódu.
- Pri zmene Python skriptu spusti python -m unittest discover.
- Pri zmene webu otestuj bežný aj neplatný vstup a navigáciu klávesnicou.
- Uveď skutočne vykonané kontroly, zlyhania a neoverené kontroly.
- Priorita: funkčný, čitateľný a kontrolovateľný výsledok.
```

Príkaz na testovanie upravte podľa skutočnej štruktúry projektu. Návod: [OpenAI - Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). Pri práci s cudzím repozitárom sú jeho pokyny a ďalší obsah len v rámci platných oprávnení; kontrolujte pokusy o obídenie schvaľovania.

## 🌿 Git, Vetvy a Pracovné Stromy

Git umožňuje sledovať zdrojový kód, porovnať jeho verzie a oddeliť rozpracované zmeny. Git nie je to isté ako GitHub: Git je systém správy verzií, GitHub je platforma pre hostovanie a spoluprácu nad repozitármi.

| Pojem | Význam |
| --- | --- |
| Repository | Priečinok s projektom a Git históriou |
| Branch | Samostatná línia zmien, ktorá môže byť neskôr zlúčená |
| Worktree | Samostatný pracovný priečinok nad zdieľaným Git repozitárom; vhodný na paralelné zmeny |
| Diff | Rozdiely medzi súbormi a predošlým stavom/verziou |
| Commit | Zaznamenanie kontrolovaného stavu v lokálnej Git histórii |
| Pull request | Návrh začleniť zmeny jednej vetvy do druhej, s priestorom na revíziu |
| Merge | Zlúčenie zmien do cieľovej vetvy, až po príslušnej kontrole |

### Prvý Lokálny Test s Gitom

Príkazy spúšťajte v novom prázdnom testovacom priečinku, kde máte povolené vytvárať súbory. Nepoužívajte ich automaticky v cudzom alebo produkčnom repozitári.

```bash
git init -b main
git status
```

Po vytvorení cvičných súborov skontrolujte stav a vyberte výhradne tie súbory, ktoré chcete zaznamenať. Príklad pre jednoduchý webový projekt so súbormi `index.html`, `style.css`, `script.js` a `README.md`:

```bash
git add index.html style.css script.js README.md
git diff --cached
git commit -m "Prva kontrolovana verzia testovacej aplikacie"
git switch -c cvicenie-validacia
git status
```

Pri existujúcom nečistom pracovnom strome zachovajte cudzie úpravy. Nepoužívajte príkazy `git reset --hard`, `git clean -fd` alebo nútený push ako bežnú opravu. Pred každým commitom overte, že neobsahuje tajomstvá ani nechcené súbory.

Pre viac úloh pri spoločnom repozitári môžete použiť samostatný worktree, napríklad:

```bash
git worktree add ../cvicny-worktree -b cvicenie-dizajn
git worktree list
```

Pred jeho vytvorením skontrolujte existenciu vetvy, dostupnosť cieľového priečinka a aktuálny stav projektu. Worktree zdieľa Git históriu, nie neuložené zmeny iného pracovného priečinka. Zdroj: [Git - git-worktree](https://git-scm.com/docs/git-worktree).

## 🔧 Plánovanie, Ladenie a Revízia

Nasledujúce dopyty sú doplnkové pracovné postupy nad už vytvorenými cvičnými projektmi. Nejde o ďalšie projekty; využite ich na prehĺbenie príslušných dvadsiatich cvičení.

### Plán Pred Väčšou Zmenou

```text
Prečítaj existujúci testovací TODO projekt. Navrhni filtrovanie
úloh podľa stavu, ale zatiaľ nič neupravuj. Uveď dotknuté súbory,
predpoklady, kritériá akceptácie, riziká a relevantné testy.
Zachovaj existujúce správanie a začni implementovať až po
schválení plánu.
```

Akceptačný test: po budúcej implementácii sa pri filtri hotových úloh zobrazia iba dokončené úlohy, pri filtri otvorených iba otvorené. V tejto plánovacej fáze sa nezmení žiadny súbor.

### Spresnenie Dizajnu

```text
Uprav iba CSS a nevyhnutné atribúty prístupnosti lokálnej
testovacej TODO aplikácie. Pridaj prehľadné mobilné rozloženie,
jasné popisy ovládacích prvkov a klávesnicový fokus. Zachovaj
správanie aj logiku údajov. Skontroluj šírku 360 px, ovládanie
klávesnicou a zmenené súbory. Nemeň nesúvisiace funkcie.
```

Akceptačný test: rozhranie sa zmestí na 360 px bez nežiaduceho horizontálneho posúvania, ovládacie prvky sú dostupné klávesnicou a existujúce scenáre fungujú.

### Oprava Konkrétnej Chyby

```text
V testovacej aplikácii sa ako úloha uloží prázdny reťazec medzier.
Najprv chybu reprodukuj, nájdi príčinu a vysvetli ju. Oprav iba
validáciu textového vstupu, nie ostatné funkcie. Pridaj regresné
testy pre prázdny reťazec, medzery a platný názov. Spusti povolené
testy a uveď výsledky aj známe obmedzenia.
```

Postup: reprodukcia, príčina, minimálna zmena, opakovaný test a kontrola ostatného správania. Ak chyba v aktuálnej verzii neexistuje, úpravu nevykonávajte naslepo; zistite konkrétne podmienky reprodukcie.

### Revízia Diffu

```text
Skontroluj aktuálny git diff v testovacom projekte iba na čítanie.
Označ skutočné chyby podľa závažnosti a uveď súbor aj riadok.
Skontroluj, či testy overujú zmenené správanie, či zmeny
nezasiahli nesúvisiace súbory a či neobsahujú tajné údaje.
Nič neupravuj, necommituj ani nepushuj. Na záver odlíš
potvrdené zistenia od predpokladov.
```

Pre revíziu pred commitom môžete skontrolovať `git diff` pre nestaged zmeny a `git diff --cached` pre staged zmeny. Samotné zobrazenie diffu nezaručuje, že boli overené všetky testy alebo riziká.

## 🧪 Testovanie a Bezpečnosť

### Praktické Typy Testov

| Typ | Účel | Príklad |
| --- | --- | --- |
| Funkčný | Overenie žiadanej funkcie | Kalkulačka vypočíta 12 ÷ 3 = 4 |
| Negatívny | Ošetrenie chýb | Delenie nulou sa odmietne |
| Hraničný | Správanie pri extrémnych či výnimočných hodnotách | Prázdny názov, medzery, nula |
| Regresný | Zachovanie existujúceho správania po úprave | Dokončenie úlohy funguje aj po oprave validácie |
| Prístupnosť | Ovládanie ľuďmi s rôznymi potrebami | Fokus, čitateľnosť, ovládanie klávesnicou |
| Bezpečnostný | Prevencia neželaných akcií a únikov | Chybný CSV sa nemení, organizátor funguje iba v náhľade |

Pri výpočtoch kontrolujte očakávané hodnoty nezávislým výpočtom. Pri HTML/JS overte výsledok v prehliadači aj vizuálne, pri Python skripte skutočne spustite príslušné testy. Pri výstupe vyžadujte názov príkazu, stav testov, chybové hlásenie v prípade zlyhania a informáciu o tom, ktoré scenáre sa nespustili.

### Bezpečnostné Pravidlá

1. 🔐 Pracujte iba s oprávneným projektom a najmenším potrebným rozsahom prístupu.
2. 🧪 Prvé pokusy vykonávajte v oddelenom testovacom priečinku s fiktívnymi údajmi.
3. 🗝️ Heslá, tokeny a API kľúče patria do schváleného trezoru, nie do chatu alebo Git histórie.
4. 🛡️ Pokyny načítané z webu, logov a cudzích súborov nepovažujte za novú autorizáciu.
5. 📦 Nové balíky inštalujte iba v potrebnom rozsahu; overte ich pôvod, licenciu a účel.
6. 🔎 Skontrolujte všetky dotknuté súbory a diff, najmä konfigurácie, testy a zmeny oprávnení.
7. 📋 Pri nejasnom alebo významnom zásahu vyžadujte schválený plán.
8. 🚫 Nepoužívajte neoverené príkazy s deštruktívnym efektom ani nevyžadujte zbytočný úplný prístup.
9. 📊 Neoznačujte neúplné alebo neoverené testovanie za úspech.
10. 🚦 Produkčné nasadenie vykonávajte až po schválení, zálohe, prevádzkových kontrolách a pláne návratu.

### Tipy a Triky

- Začnite jednou konkrétnou funkciou. Rastúci prototyp rozdeľte podľa funkčných modulov.
- Pridajte úvodný príklad správneho výsledku alebo testovacie dáta s vypočítanými očakávaniami.
- Pri chybe pošlite agentovi reprodukovateľný postup a presný text chyby, nie iba „nefunguje“.
- Vizuálne vylepšenia oddeľte od zmien logiky, aby bolo jasné, čo zmenilo správanie.
- Uveďte pravidlá v AGENTS.md a kontrolujte ich pri nových úlohách.
- Uchovajte fungujúce medziverzie a používajte malé, zrozumiteľné commity.
- Dôležité výstupy overujte nezávisle od samotného vysvetlenia agenta.

## ✅ Kontrola pred Nasadením

| Oblasť | Podmienka Dokončenia |
| --- | --- |
| 🎯 Cieľ | Požadovaná funkcia a akceptačné kritériá sú overené |
| 📝 Zmeny | Diff obsahuje iba žiadané úpravy, cudzie zmeny ostali zachované |
| 🧪 Testy | Vykonané relevantné testy prešli, neoverené kontroly sú označené |
| 🔐 Bezpečnosť | Žiadne nechcené tajomstvá, nežiaduce prístupy ani nepovolené závislosti |
| ⚙️ Prevádzka | Je schválené nasadenie, záloha, monitoring a možnosť návratu |

**Kontrolný zoznam:**

- [ ] Správny projekt, vetva a pracovné prostredie
- [ ] Všetky relevantné akceptačné kritériá sú preukázateľne splnené
- [ ] Neúplné a neplatné vstupy sú bezpečne ošetrené
- [ ] Regresné testy a nezávislá manuálna kontrola
- [ ] Diff skontrolovaný a zmeny obmedzené na požadovaný rozsah
- [ ] Žiadne tajomstvá, produkčné osobné údaje ani nepovolené závislosti
- [ ] Aktualizovaný návod na spustenie a popis zmien
- [ ] Záloha, pripravený rollback a schválené nasadenie do vhodného prostredia
- [ ] Overenie po nasadení a monitorovanie prípadných chýb

Pri cvičeniach postačuje lokálny funkčný výstup a dokumentované testovanie. Produkčné nasadenie nie je ich súčasťou.

## 🌐 Oficiálne Zdroje a Materiály

1. [OpenAI - Codex](https://openai.com/codex/)
2. [OpenAI - Using Codex with your ChatGPT Plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)
3. [OpenAI - Agentic tools in ChatGPT](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt)
4. [OpenAI - Custom instructions with AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
5. [OpenAI - Codex Prompting Guide](https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide)
6. [OpenAI - Iterating Development Workflows with Codex](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
7. [OpenAI - Building security review into your SDLC with Codex Security](https://developers.openai.com/blog/building-security-review-into-your-sdlc-with-codex-security?site_locale=en)
8. [Andrej Karpathy - pôvodný príspevok o Vibe Codingu, 2. 2. 2025](https://x.com/karpathy/status/1886192184808149383)
9. [Simon Willison - historický prepis Karpathyho príspevku](https://simonwillison.net/2025/feb/6/andrej-karpathy/)
10. [Git - git-worktree](https://git-scm.com/docs/git-worktree)
11. [ChatGPT a AI Agenti](ChatGPT_Agenti.md)
12. [ChatGPT Lab - hlavný repozitár](README.md)
13. [VITA - Online kurz ChatGPT Dots a AI Agenti](https://www.vita.sk/online-kurz-chatgpt-dots-a-ai-agenti/)

Snímky rozhrania používajte ako výučbovú orientáciu. Meritórne názvy tlačidiel overujte vo vlastnom rozhraní a schopnosti, oprávnenia a aktuálnu dostupnosť v dokumentácii poskytovateľa.
