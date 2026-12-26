# 🤖 ChatGPT Codex a Vibe Coding - Tvorba, Ladenie a Kontrola Softvéru s AI

Codex je nástroj OpenAI na prácu so softvérom pomocou AI agenta. Pomáha používateľom vytvárať prototypy, upravovať existujúce projekty, reprodukovať chyby, testovať zmeny, pracovať s Gitom a pripravovať výsledky na kontrolu človekom. Tento praktický materiál je určený pre každého, kto sa chce naučiť zadať agentovi kvalitnú softvérovú úlohu, nie iba skopírovať náhodný kód.

Návod obsahuje 17 snímok používateľského rozhrania, vysvetlenie pracovných prostredí a oprávnení, dvadsať cvičných projektov (desať osobných a desať pracovných) s kopírovateľnými promptmi, postup testovania a kontrolu pred nasadením. Snímky pochádzajú z dodaných výučbových podkladov; interné názvy a identifikačné údaje sú zakryté. Rozhranie, modely a dostupnosť funkcií sa môžu líšiť podľa jazyka, predplatného, platformy a nastavenia pracovného priestoru.

> **Dôležité:** Všetky cvičenia vykonávajte v samostatných lokálnych testovacích priečinkoch s fiktívnymi údajmi. Nepotrebujete produkčné API kľúče, databázy ani verejné nasadenie. Úspešne vygenerovaný prototyp nie je automaticky bezpečný či pripravený na prevádzku.

## 📑 Obsah

1. [Cieľové skupiny](#-cieľové-skupiny)
2. [Čo sa naučíme?](#-čo-sa-naučíme)
3. [Čo je Codex?](#-čo-je-codex)
   - [Ako začať s ChatGPT Codex?](#-ako-začať-s-chatgpt-codex)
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

## 🚀 Ako Začať s ChatGPT Codex?

Pri prvom použití Codexu si najprv vyberte jednoduchý, samostatný projekt a ujasnite si, kde sa majú kód a výsledné súbory nachádzať. Agent potrebuje správny pracovný kontext, konkrétne zadanie a primeraný rozsah prístupov. Nasledujúcich sedem krokov je odporúčaný pracovný postup nezávislý od toho, či používate desktopovú aplikáciu, CLI, IDE alebo podporované cloudové prostredie.

### Sedem Krokov od Prihlásenia po Výsledok

| N | Krok | Čo Treba Urobiť |
| ---: | --- | --- |
| 1 | 🔑 Prihlásenie | Prihláste sa do ChatGPT a v podporovanej aplikácii vyberte **Codex**; môžete využiť aj podporovaný CLI alebo IDE klient podľa oficiálneho návodu |
| 2 | 💻 Výber prostredia | Pri práci na vlastnom počítači zvoľte lokálny projekt alebo pracovný adresár v IDE/CLI. Pri cloudovej práci zvoľte dostupné vzdialené prostredie a výhradne schválený repozitár GitHub, ak ho úloha potrebuje |
| 3 | 📁 Príprava projektu | Vytvorte malý nový projekt alebo pracujte s kópiou, novou Git vetvou či pracovným stromom. Overte potrebné závislosti a zachovajte pôvodné súbory |
| 4 | 🔐 Nastavenie oprávnení | Overte pracovný adresár, minimálne potrebné prístupy, schvaľovania akcií a hranice sandboxu (izolovaného pracovného prostredia). Nepovoľujte širší prístup k osobným alebo produkčným údajom a nevkladajte tajomstvá |
| 5 | 🎯 Prvý dopyt | Formulujte konkrétny cieľ, potrebný kontext, vstupy, požadovaný výstup a obmedzenia. Pri rozsiahlejšej úlohe si najprv vyžiadajte plán |
| 6 | 🛠️ Vykonanie po krokoch | Realizujte menšie zmeny postupne, priebežne kontrolujte výstup, príkazy, dotknuté súbory a Git diff |
| 7 | ✅ Overenie a iterácia | Spustite alebo prezrite výsledok, overte funkčnosť a napravte konkrétne zistenia. Commit vykonajte až po kontrole, nie automaticky bez overenia zmien |

**Statická schéma prvých krokov**

![Ako začať s ChatGPT Codex: sedem krokov s výberom lokálneho alebo cloudového prostredia a slučkou iterácie](ai_obrazky/codex/codex-prve-kroky.svg)

**Dynamický diagram (Mermaid)**

```mermaid
flowchart TD
    A["🔑 1. Prihlásenie"] --> B{"2. Prostredie?"}
    B --> L["💻 Lokálny projekt"]
    B --> C["☁️ Cloud / GitHub"]
    L --> P["📁 3. Projekt"]
    C --> P
    P --> S["🔐 4. Oprávnenia"]
    S --> T["🎯 5. Prvý dopyt"]
    T --> I["🛠️ 6. Vykonanie"]
    I --> V["✅ 7. Overenie"]
    V --> D{"V poriadku?"}
    D -->|Áno| R["Výsledok / commit"]
    D -->|Nie| F["🔁 Oprava"]
    F --> I

    classDef normal fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef local fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef cloud fill:#f1e8fa,stroke:#7137a5,color:#172033,stroke-width:2px;
    classDef caution fill:#fff0d6,stroke:#a64b00,color:#172033,stroke-width:2px;
    class A,B,P,T,I,V,D normal;
    class L,R local;
    class C cloud;
    class S,F caution;
```

Cloudová úloha má vlastné pracovné prostredie; lokálne súbory sa v nej automaticky neobjavia. Konkrétne voľby prostredia, prístupov a schvaľovaní sa riadia vašou verziou klienta, predplatným a politikami pracovného priestoru. Pred zmenou projektu si overte, v akom prostredí agent skutočne pracuje.

### Prvý Konkrétny Dopyt do Codexu

```text
Vytvor v samostatnom lokálnom priečinku jednoduchý prehľad osobných
úloh v HTML, CSS a JavaScripte. Umožni zadávať priority a termíny,
filtrovať podľa stavu a ukladať údaje v prehliadači.
Pridaj návod na spustenie, skontroluj funkčnosť a zhrň zmenené súbory.
Nepoužívaj externé služby ani produkčné dáta.
```

**Očakávaný výstup:** nová lokálna aplikácia, príslušné zdrojové súbory, návod na spustenie a prehľad vykonaných kontrol. Pri ďalšom dopyte zadajte jednu konkrétnu zmenu, napríklad zlepšenie filtrovania alebo mobilného zobrazenia, a zachovajte už fungujúce časti.

**Oficiálne návody OpenAI:** [Using Codex with your ChatGPT plan](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan), [Codex environments](https://learn.chatgpt.com/docs/environments/modes), [Cloud environments](https://learn.chatgpt.com/docs/environments/cloud-environments), [Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees) a [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security).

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

Desať osobných a desať firemných projektov predstavuje konkrétne, prakticky využiteľné aplikácie pri práci s Codexom. Pri každom je stručný opis účelu, kopírovateľný prompt s požadovanými funkciami a očakávaný výstup. Osobné prototypy vytvárajte lokálne, pri pracovných projektoch používajte anonymizované alebo vzorové dáta a dodržujte pravidlá oprávnení.

### 🏠 Osobné Projekty

#### 🗂️ 1. Osobný TODO Zoznam

Centralizuje osobné povinnosti, termíny a priority, aby sa dalo rýchlo rozhodnúť, čomu sa venovať.

**Prompt:**

```text
Vytvor osobnú aplikáciu TODO v HTML, CSS a JavaScripte. Umožni pridávať, upravovať, dokončovať a odstraňovať úlohy, nastavovať priority, termíny a opakované kategórie. Zobraz prehľad rozpracovaných, odložených a dokončených úloh, vyhľadávanie a filtrovanie. Údaje ukladaj lokálne v prehliadači, pridaj možnosť exportovať ich do JSON. Rozhranie navrhni responzívne, ovládateľné klávesnicou a zrozumiteľne označ neplatný vstup. Nepripájaj externe dostupnú databázu ani účty.
```

**Požadovaný výstup:** Funkčná lokálna aplikácia s prehľadom úloh, zachovaním údajov a návodom na používanie.

#### 💶 2. Osobný Rozpočet a Výdavky z CSV

Umožňuje získať prehľad o príjmoch a výdavkoch, analyzovať kategórie a sledovať zmeny v čase.

**Prompt:**

```text
Vytvor lokálnu aplikáciu na spracovanie anonymizovaných údajov osobného rozpočtu z CSV. Podpor dátum, príjem alebo výdavok, kategóriu, sumu a poznámku. Zobraz mesačný prehľad príjmov, výdavkov, zostatku a podiel jednotlivých kategórií; pridaj filtrovanie obdobia a export súhrnu. Nejednoznačné alebo chybné údaje označ a nemeň zdrojový súbor. Rozlišuj čiastočný a úplný súhrn, nepoužívaj reálne bankové poverenia ani externé finančné služby.
```

**Požadovaný výstup:** Dashboard rozpočtu s grafmi, tabuľkou transakcií a exportom súhrnu.

#### 🧮 3. Kalkulačka s Validáciou

Praktická lokálna pomôcka na opakované výpočty a kontrolu zadaných hodnôt.

**Prompt:**

```text
Vytvor lokálnu kalkulačku na bežné aritmetické operácie a percentá. Podpor desatinné čísla, záporné hodnoty, zrozumiteľné zaokrúhľovanie a históriu výpočtov. Ošetri nečíselné a neúplné vstupy, delenie nulou a neplatné operácie. Nepoužívaj eval a neposielaj vstupy externým službám. Umožni ovládanie klávesnicou a jednoznačné kopírovanie výsledku.
```

**Požadovaný výstup:** Lokálna kalkulačka s históriou, validáciou a prístupným rozhraním.

#### 📝 4. Generátor Markdown Poznámok

Zjednodušuje pravidelné vytváranie prehľadných študijných, osobných a pracovných poznámok v prenosnom formáte.

**Prompt:**

```text
Vytvor lokálny generátor Markdown poznámok s poľami pre názov, dátum, kategóriu, text, odkazy, kontrolný zoznam úloh a značky. Zabezpeč zrozumiteľný náhľad výsledného dokumentu, možnosť kopírovania a uloženia ako nový súbor .md. Pridaj opakovateľné šablóny pre študijné poznámky, zápis zo stretnutia a evidenciu nápadov. Bez výslovného súhlasu neprepisuj existujúce súbory a neposielaj poznámky externe.
```

**Požadovaný výstup:** Lokálny editor poznámok, náhľad Markdownu, export a používateľské šablóny.

#### 🎓 5. Osobný Kvíz a Opakovanie

Slúži na samostatné opakovanie odbornej témy a identifikáciu oblastí, ktorým treba venovať ďalší čas.

**Prompt:**

```text
Vytvor lokálnu aplikáciu na opakovanie učiva z mojich povolených učebných materiálov. Umožni import otázok a odpovedí z JSON alebo CSV, kategórie a úrovne náročnosti, premenné poradie otázok a opakovaný pokus. Po dokončení zobraz správne odpovede s vysvetlením a prehľad nedostatočne zvládnutých oblastí. Otázky odvodzuj iba z dodaného obsahu a označ nejasné alebo neoverené odpovede. Nevyžaduj registráciu, nesprístupňuj materiály tretím stranám.
```

**Požadovaný výstup:** Kvíz s výberom tém, vyhodnotením odpovedí a plánom ďalšieho opakovania.

#### 📚 6. Katalóg Kníh s Vyhľadávaním

Pomáha spravovať vlastnú knižnicu od rozčítaných kníh až po plánované čítanie.

**Prompt:**

```text
Vytvor lokálny katalóg osobnej knižnice s položkami názov, autor, žáner, rok vydania, stav čítania, hodnotenie a poznámka. Pridaj vyhľadávanie podľa názvu alebo autora, filtrovanie podľa žánru a stavu, import a export z CSV a prehľad rozčítaných či plánovaných kníh. Odhaľ potenciálne duplicity bez automatického odstránenia. Všetky údaje udržuj v lokálnom úložisku bez povinného napojenia na externú databázu kníh.
```

**Požadovaný výstup:** Vyhľadávateľné knižničné rozhranie s filtrami a prenosným exportom.

#### 📅 7. Plánovač Štúdia

Uľahčuje plánovanie dlhodobého vzdelávania, rozloženie pozornosti a sledovanie postupu.

**Prompt:**

```text
Vytvor lokálny plánovač štúdia s kurzami, témami, prioritami, termínmi a odhadom časovej náročnosti. Podpor týždenný prehľad, sledovanie dokončených úloh, evidenciu skutočne stráveného času a možnosť presunúť nedokončené úlohy. Zobraz konflikty a preťažené dni, nerob automatické zmeny plánov bez používateľovho výberu. Nepripájaj sa k skutočnému kalendáru ani neodosielaj pozvánky.
```

**Požadovaný výstup:** Týždenný a mesačný prehľad so stavom štúdia, prioritami a exportom.

#### 🧹 8. Lokálny Organizátor Súborov v Režime Náhľadu

Pomáha porozumieť obsahu neusporiadaného priečinka a pripraviť bezpečný plán triedenia ešte pred zásahom do súborov.

**Prompt:**

```text
Vytvor lokálny Python nástroj na analýzu výhradne používateľom určeného priečinka. Priprav prehľad súborov podľa prípony, dátumu, veľkosti a navrhovanej kategórie; rovnomenné položky a nejednoznačné zaradenie osobitne označ. Vytvor iba náhľad a export návrhu do CSV. Nikdy automaticky nepresúvaj, nepremenuj, nemaž, nekopíruj ani neupravuj súbory; nesleduj symbolické odkazy mimo určeného priečinka. Nevyžaduj administrátorský prístup.
```

**Požadovaný výstup:** Prehľadný návrh usporiadania s pôvodnými cestami a navrhovanými kategóriami bez zmien zdrojových súborov.

#### 🥗 9. Plánovač Jedál a Nákupného Zoznamu

Zjednocuje plánovanie domácich jedál a nákupu podľa plánovaného počtu porcií a dostupných surovín.

**Prompt:**

```text
Vytvor lokálny plánovač domáceho týždenného menu, v ktorom je možné uložiť vlastné recepty, počet porcií a zoznam surovín s jednotkami. Podpor plánovanie jedál po dňoch, zmenu počtu porcií a zoskupenie rovnakých surovín do nákupného zoznamu. Umožni označiť suroviny, ktoré už máme doma, a uložiť alebo vytlačiť výsledný zoznam. Nekombinuj rozdielne jednotky bez bezpečného prevodu. Nepripájaj e-shop, nič neobjednávaj a nezobrazuj zdravotné či výživové odporúčania ako odborné rady.
```

**Požadovaný výstup:** Lokálny týždenný plán jedál s upraviteľným a exportovateľným nákupným zoznamom.

#### 🏃 10. Denník Osobných Návykov a Aktivít

Umožňuje samostatne sledovať bežné návyky a dlhodobo vidieť vlastný postup bez externého zdieľania údajov.

**Prompt:**

```text
Vytvor osobný denník návykov a aktivít s dátumom, kategóriou, názvom aktivity, trvaním alebo stavom dokončenia a voliteľnou poznámkou. Umožni nastaviť vlastné ciele, vyhľadávať a filtrovať záznamy, zobraziť týždenný a mesačný trend a exportovať údaje. Odmietni neplatné hodnoty a umožni používateľovi upravovať či odstrániť vlastný záznam. Nevyžaduj zdravotné údaje, registráciu ani odosielanie údajov mimo lokálneho prostredia.
```

**Požadovaný výstup:** Lokálny denník s grafom vývoja návykov, prehľadom cieľov a exportom.

### 🏢 Firemné a Pracovné Projekty

#### 📊 1. Dashboard Predajov z CSV

Poskytuje manažérsky pohľad na vývoj predaja, výkonnosť kategórií a časové obdobia.

**Prompt:**

```text
Vytvor lokálny dashboard predajnej výkonnosti z povoleného anonymizovaného CSV. Zobraz tržby, počet transakcií a rozdelenie podľa kategórie a obdobia, umožni filtrovať dátum, produktovú skupinu a predajný kanál, ak sú tieto údaje dostupné. Zabezpeč, že grafy a ukazovatele vychádzajú zo zhodného filtrovaného súboru. Vynechané alebo neplatné údaje transparentne uveď; nepoužívaj skutočné zákaznícke údaje ani externé služby. Pridaj export manažérskeho súhrnu.
```

**Požadovaný výstup:** Prehľadný dashboard s filtrovateľnými ukazovateľmi, grafmi a zdieľateľným exportom.

#### 🛠️ 2. Validátor CSV a Dát

Slúži na overenie technickej správnosti vstupných súborov pred ich ďalším spracovaním alebo importom.

**Prompt:**

```text
Vytvor lokálny validátor CSV konfigurovateľný podľa schémy, v ktorej určím povinné stĺpce, typy údajov, formáty dátumov, povolené hodnoty a pravidlá prázdnych polí. Skontroluj kódovanie, štruktúru riadkov a hodnoty, zaznamenaj typ a umiestnenie každého zistenia. Exportuj samostatný report s číslami riadkov, stĺpcami, dôvodmi a súhrnom zistení. Zdrojový súbor neprepisuj ani automaticky neopravuj. Neposielaj obsah externým službám.
```

**Požadovaný výstup:** Konfigurovateľný validátor a samostatný report technickej dátovej kvality.

#### 📦 3. Evidencia Zásob Malého Podniku

Zjednodušuje orientáciu v skladových položkách, pohyboch a dostupnosti zásob.

**Prompt:**

```text
Vytvor lokálny prototyp evidencie zásob v malom podniku. Každá položka má interné ID, názov, kategóriu, mernú jednotku, dostupný stav, minimálnu zásobu a voliteľné skladové umiestnenie. Podpor príjem, výdaj a históriu pohybov, prehľad nízkych zásob a export inventúry. Ošetri duplicitné identifikátory a neplatné množstvá. Použi anonymizované alebo vzorové dáta a nepripájaj skutočný skladový, účtovný či objednávkový systém.
```

**Požadovaný výstup:** Lokálna skladová evidencia s filtrom položiek, históriou pohybov a prehľadom nízkych zásob.

#### 🧾 4. Generátor Cenových Ponúk

Uľahčuje prípravu konzistentných obchodných návrhov s prehľadným rozpisom položiek a výstupným dokumentom.

**Prompt:**

```text
Vytvor lokálny generátor návrhov cenových ponúk zo vzorového katalógu položiek. Umožni zadať popis služby alebo produktu, množstvo, jednotkovú cenu, zľavu, menu a dohodnutú dobu platnosti. Výpočty zrozumiteľne zobraz, pri daniach vyžaduj výslovne zadané pravidlá a nevymýšľaj skutočné sadzby. Výstup označ ako návrh a umožni jeho uloženie do nového PDF. Nepoužívaj skutočné údaje zákazníkov ani ich nekontaktuj, neposielaj ponuky a nevytváraj objednávky.
```

**Požadovaný výstup:** Upraviteľný návrh ponuky a export do PDF s rozpisom položiek, súčtom a označením návrhu.

#### 📥 5. Triedič Dopytov Zákazníkov

Pomáha obchodníkom a podpore systematicky roztriediť prichádzajúce dopyty a pripraviť návrh ich vybavenia.

**Prompt:**

```text
Vytvor lokálny prototyp triediča anonymizovaných zákazníckych dopytov. Z dodaného zoznamu správ vyhodnoť ich tému, naliehavosť, požadovaný typ reakcie, navrhovaný postup a stručné zdôvodnenie. Podpor kategórie obchod, podpora, reklamácia, administratíva a ďalšie podľa dodaných pravidiel. Nejednoznačné prípady označ na ručnú kontrolu, nevymýšľaj chýbajúce údaje. Priprav filtrovanie, export a možnosť ručnej úpravy návrhu. Nepripájaj produkčnú e-mailovú schránku ani nič neodosielaj zákazníkom.
```

**Požadovaný výstup:** Lokálny pracovný prehľad dopytov s dôvodom zaradenia, odporúčaným postupom a stavom kontroly.

#### 📑 6. Interná Evidencia Úloh a Tiketov

Umožňuje tímu organizovať pracovné úlohy, sledovať zodpovednosti a mať prehľad o ich vybavovaní.

**Prompt:**

```text
Vytvor lokálny prototyp internej evidencie úloh a tiketov. Zahrň identifikátor, názov, popis, kategóriu, prioritu, zodpovednú osobu z anonymizovaného zoznamu, termín, stav a históriu zmien. Pridaj filtrovanie otvorených a uzatvorených tiketov, vyhľadávanie a prehľad preťaženia tímu. Zachovaj históriu, ošetri duplicitné ID a prázdne povinné údaje. Nepripájaj skutočný systém Jira, Asana alebo firemné kontá; pracuj s anonymizovanými či vzorovými dátami.
```

**Požadovaný výstup:** Lokálny tiketovací prototyp s prehľadom stavu, zodpovednosti a exportom.

#### 🕒 7. Evidencia Pracovného Času a Súhrny

Poskytuje prehľad času venovaného jednotlivým projektom a pomáha pri manažérskom plánovaní kapacít.

**Prompt:**

```text
Vytvor lokálny prototyp evidencie pracovného času s dátumom, anonymným identifikátorom pracovníka, projektom, typom činnosti a trvaním. Zobraz súčty po dňoch, týždňoch a projektoch, pridaj filtrovanie, export agregovaných hodnôt a označenie neúplných záznamov. Jasne uveď jednotky času a pravidlá výpočtu. Nepripájaj mzdový systém ani nepoužívaj skutočné personálne údaje. Údaje nepoužívaj na automatické hodnotenie osôb.
```

**Požadovaný výstup:** Lokálny časový prehľad s projektovými súhrnmi, filtrami a exportom pre ďalšie analýzy.

#### 📈 8. Generátor Týždenného Reportu z CSV

Zabezpečuje pravidelné manažérske zhrnutie s transparentnými zdrojmi a jasným obdobím.

**Prompt:**

```text
Vytvor lokálny generátor týždenných reportov z anonymizovaných CSV súborov. Podpor výber začiatku a konca obdobia, zoskupenie ukazovateľov podľa kategórie, porovnanie s predchádzajúcim obdobím, identifikáciu odchýlok a stručné zhrnutie. Pri chýbajúcich či neporovnateľných údajoch uveď obmedzenie a nevymýšľaj hodnoty. Každý ukazovateľ spoj so zdrojovým súborom, obdobím a použitým spôsobom výpočtu. Exportuj lokálny HTML alebo Markdown report bez zmeny originálnych dát.
```

**Požadovaný výstup:** Opakovateľný týždenný report s grafickým prehľadom, trendmi, odchýlkami a zdrojmi.

#### 🗃️ 9. Vyhľadávateľná Interná Znalostná Báza a FAQ

Uľahčuje orientáciu v dokumentovaných postupoch, interných odpovediach a zdieľaných znalostiach.

**Prompt:**

```text
Vytvor lokálny prototyp vyhľadávateľnej internej FAQ a znalostnej bázy z výslovne povolených vzorových podkladov. Každý záznam má otázku, schválenú odpoveď, kategóriu, značky, identifikátor zdroja a dátum poslednej aktualizácie. Pridaj vyhľadávanie, filtre a zobrazenie súvisiacich tém. Ak odpoveď v podkladoch chýba, jasne to uveď bez vymýšľania doplňujúcich faktov. Nepoužívaj neverejné firemné dokumenty bez oprávnenia, nepovoľuj externé zdieľanie ani verejné nasadenie.
```

**Požadovaný výstup:** Lokálna FAQ báza s prehľadnými zdrojmi, kategóriami, vyhľadávaním a stavom nenájdenej odpovede.

#### ✅ 10. Kontrola Kvality Exportu a Report Chýb

Nad rámec syntaktickej validácie sleduje obchodné pravidlá, logické väzby, duplicity a konzistentnosť údajov vo výstupe.

**Prompt:**

```text
Vytvor lokálny kontrolný nástroj pre anonymizované obchodné exporty. Umožni konfigurovať jedinečnosť identifikátorov podľa typu exportu, povolené stavy, logické vzťahy množstva a ceny, požadované medzisúčty a zhodu súhrnných údajov. Rozlišuj technickú chybu formátu, porušenie obchodného pravidla a podozrenie odôvodňujúce ručnú kontrolu. Priprav report s dotknutými riadkami, skutočnými a očakávanými hodnotami, závažnosťou a návrhom riešenia. Zdrojový export nemeň, nezapisuj do produkčného systému ani údaje neposielaj externe.
```

**Požadovaný výstup:** Samostatný report dátovej kvality a obchodných nesúladov s konkrétnymi podkladmi na manuálne spracovanie.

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
