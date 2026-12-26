# 🤖 ChatGPT Codex a Vibe Coding - Tvorba, Ladenie a Kontrola Softvéru s AI

Codex je nástroj OpenAI na prácu so softvérom pomocou AI agenta. Pomáha používateľom vytvárať prototypy, upravovať existujúce projekty, reprodukovať chyby, testovať zmeny, pracovať s Gitom a pripravovať výsledky na kontrolu človekom. Tento praktický materiál je určený pre každého, kto sa chce naučiť zadať agentovi kvalitnú softvérovú úlohu, nie iba skopírovať náhodný kód.

Návod obsahuje 17 snímok používateľského rozhrania, vysvetlenie pracovných prostredí a oprávnení, dvadsať cvičných projektov (desať osobných a desať pracovných) s kopírovateľnými promptmi, postup testovania a kontrolu pred nasadením. Snímky pochádzajú z dodaných výučbových podkladov. Vlastné názvy projektov sa zobrazujú tam, kde to dovoľuje ochrana údajov; citlivé oblasti zostávajú chránené. Rozhranie, modely a dostupnosť funkcií sa môžu líšiť podľa jazyka, predplatného, platformy a nastavenia pracovného priestoru.

> **Dôležité:** Všetky cvičenia vykonávajte v samostatných lokálnych testovacích priečinkoch s fiktívnymi údajmi. Nepotrebujete produkčné API kľúče, databázy ani verejné nasadenie. Úspešne vygenerovaný prototyp nie je automaticky bezpečný či pripravený na prevádzku.

## 📑 Obsah

1. [Cieľové skupiny](#-cieľové-skupiny)
2. [Čo je Codex?](#-čo-je-codex)
   - [Ako začať s ChatGPT Codex?](#-ako-začať-s-chatgpt-codex)
3. [Čo je Vibe Coding?](#-čo-je-vibe-coding)
4. [Codex v rôznych rozhraniach](#%EF%B8%8F-codex-v-rôznych-rozhraniach)
5. [Pracovný postup s Codexom](#-pracovný-postup-s-codexom)
6. [Používateľské rozhranie a prvé spustenie](#-používateľské-rozhranie-a-prvé-spustenie)
7. [Pracovné nastavenia](#%EF%B8%8F-pracovné-nastavenia)
8. [Ako napísať kvalitný dopyt?](#%EF%B8%8F-ako-napísať-kvalitný-dopyt)
9. [Dvadsať praktických projektov](#-dvadsať-praktických-projektov)
    - [Osobné projekty](#-osobné-projekty)
    - [Firemné a pracovné projekty](#-firemné-a-pracovné-projekty)
10. [Pokyny v AGENTS.md](#-pokyny-v-agentsmd)
11. [Git, vetvy a pracovné stromy](#-git-vetvy-a-pracovné-stromy)
12. [Plánovanie, ladenie a revízia](#-plánovanie-ladenie-a-revízia)
13. [Testovanie a bezpečnosť](#-testovanie-a-bezpečnosť)
14. [Kontrola pred nasadením](#-kontrola-pred-nasadením)
15. [Oficiálne zdroje a materiály](#-oficiálne-zdroje-a-materiály)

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
| 3 | 📁 Výber projektu | Zvoľte alebo vytvorte konkrétny pracovný priečinok či schválený repozitár. Pri existujúcom projekte podľa potreby pripravte novú Git vetvu alebo worktree. Overte závislosti a zachovajte pôvodné súbory |
| 4 | 🔐 Nastavenie oprávnení | Overte pracovný adresár, limity zápisu, potrebné schvaľovania a hranice sandboxu (izolovaného pracovného prostredia). Zvoľte dostupný model a základné nastavenia podľa úlohy. Nepovoľujte úplný prístup bez dôvodu, nevkladajte tajomstvá ani produkčné údaje |
| 5 | 🎯 Prvý dopyt GCSE | Zadajte konkrétny viacriadkový dopyt: Goal (cieľ), Context (kontext), Source (zdroje), Expectation (očakávanie). Doplňte technické požiadavky, hranice, bezpečnosť a kontrolu. Pri rozsiahlejšej úlohe si najprv vyžiadajte plán |
| 6 | 🛠️ Sledovanie zmien | Sledujte plán a vykonávanie menších zmien, kontrolujte dotknuté súbory, Git diff, funkcie a relevantné testy. Neschvaľujte príkazy alebo zmeny naslepo; pri nejasnostiach zastavte príslušný krok |
| 7 | ✅ Overenie a iterácia | Spustite alebo prezrite výsledok, overte funkčnosť a napravte konkrétne zistenia. Commit vykonajte až po kontrole, nie automaticky bez overenia zmien |

**Statická schéma prvých krokov**

![Ako začať s ChatGPT Codex: sedem krokov s výberom lokálneho alebo cloudového prostredia a slučkou iterácie](ai_obrazky/codex/codex-prve-kroky.svg)

**Dynamický diagram (Mermaid)**

```mermaid
flowchart TB
    A["🔑 1. Prihlásenie"]
    A --> L["💻 2. Lokálne"]
    A --> C["☁️ 2. Cloud"]
    L --> P["📁 3. Projekt / Git<br/>🔐 4. Prístupy<br/>🎯 5. GCSE dopyt"]
    C --> P
    P --> I["🛠️ 6. Plán a diff"]
    I --> V["✅ 7. Kontrola"]
    V -->|V poriadku| R["✅ Commit"]
    V -->|Chyba| F["🔁 Oprava"]
    F --> I

    classDef normal fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef local fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef cloud fill:#f1e8fa,stroke:#7137a5,color:#172033,stroke-width:2px;
    classDef caution fill:#fff0d6,stroke:#a64b00,color:#172033,stroke-width:2px;
    class A,P,I,V normal;
    class L,R local;
    class C cloud;
    class F caution;
```

Cloudová úloha má vlastné pracovné prostredie; lokálne súbory sa v nej automaticky neobjavia. Konkrétne voľby prostredia, prístupov a schvaľovaní sa riadia vašou verziou klienta, predplatným a politikami pracovného priestoru. Pred zmenou projektu si overte, v akom prostredí agent skutočne pracuje.

### Prvý Konkrétny Dopyt do Codexu

```text
G - Goal (Cieľ)
Vytvor osobnú aplikáciu TODO v HTML, CSS a JavaScripte.

C - Context (Kontext)
Spravujem osobné povinnosti, termíny a opakované činnosti. Potrebujem súkromné rozhranie pre jedného používateľa.

S - Source (Zdroje)
Vytvor samostatný lokálny projekt s index.html, style.css a app.js, bez servera. Vzorový tasks.json s položkami id, title, description, category, priority, dueDate, status, createdAt, completedAt vytvor len vtedy, ak chýba.

E - Expectation (Očakávanie)
Funkčná lokálna aplikácia s prehľadom úloh, zachovaním údajov a návodom na používanie.

Technické požiadavky a postup
Vytvor úvodný prehľad a editovateľný zoznam. Oddel prezentáciu, dátový model a ukladanie localStorage; export/import JSON musí umožniť obnoviť údaje po výmene prehliadača. Pred odstránením úlohy vyžiadaj potvrdenie.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over obnovu po znovunačítaní, kombináciu filtrov, správnu interpretáciu dátumu a chybové správanie pri poškodenom JSON. Neuvádzaj úspech bez vykonanej kontroly.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Verzia bez označení GCSE - priamo na skopírovanie**

```text
Vytvor osobnú aplikáciu TODO v HTML, CSS a JavaScripte.

Spravujem osobné povinnosti, termíny a opakované činnosti. Potrebujem súkromné rozhranie pre jedného používateľa.

Vytvor samostatný lokálny projekt s index.html, style.css a app.js, bez servera. Vzorový tasks.json s položkami id, title, description, category, priority, dueDate, status, createdAt, completedAt vytvor len vtedy, ak chýba.

Funkčná lokálna aplikácia s prehľadom úloh, zachovaním údajov a návodom na používanie.

Vytvor úvodný prehľad a editovateľný zoznam. Oddel prezentáciu, dátový model a ukladanie localStorage; export/import JSON musí umožniť obnoviť údaje po výmene prehliadača. Pred odstránením úlohy vyžiadaj potvrdenie.

Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Over obnovu po znovunačítaní, kombináciu filtrov, správnu interpretáciu dátumu a chybové správanie pri poškodenom JSON. Neuvádzaj úspech bez vykonanej kontroly.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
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
| 🔍 Kontrola kódu | Obmedzená, hlavne pozorovanie správania | Priebežná revízia zmien, porozumenie architektúre |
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
| ☁️ Codex Cloud | Delegovanie úloh do pripraveného vzdialeného prostredia | Vybrané repozitáre a závislosti |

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

![Ponuka Vyber projekt, Nový projekt a Pracovať mimo projektu](ai_obrazky/codex/screen-03.png)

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

![Priestor s kategóriou Weby](ai_obrazky/codex/screen-07.png)

Priestor slúži na organizáciu výstupov, dokumentov a webov. Kategória **Weby** umožňuje vyhľadať vytvorené webové výstupy.

![Prehľad Weby v priestore](ai_obrazky/codex/screen-08.png)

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
| 🪝 Hooky | Automatizované reakcie na pracovné udalosti podľa podporovaných pravidiel |
| 🤖 Poskytovatelia modelov | Konfigurácia dostupných modelov a prípadných brán |
| 🔗 Pripojenia | Prístup k podporovaným zariadeniam a pracovným prostrediam |
| Codex Cloud | Konfigurácia cloudového pracoviska a potrebného kontextu |
| Kontrola kódu | Predvoľby a pravidlá pre revíziu zmien |
| 🌿 Git | Verziovanie, vetvy a rozdiely v kóde |
| 🌳 Pracovné stromy | Oddelené pracovné priečinky nad Git históriou |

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

Osvedčená štruktúra **GCSE (Goal, Context, Source, Expectation)** dáva agentovi konkrétny cieľ, okolnosti práce, zdroje a očakávaný výstup. Pri komplexnej úlohe doplňte technické požiadavky, hranice, bezpečnosť, postup, kontrolu a kritériá kvality. Agent tak vie, čo má vytvoriť, z čoho vychádza a čo nesmie meniť.

| Časť | Otázka | Príklad |
| --- | --- | --- |
| 🎯 G - Goal (Cieľ) | Čo má vzniknúť a pre koho? | Lokálny zoznam úloh pre jedného používateľa |
| 📂 C - Context (Kontext) | V akom prostredí a na aký účel pracujeme? | Prázdny testovací priečinok, HTML/CSS/JS |
| 📚 S - Source (Zdroje) | Aké podklady môže agent použiť? | Vzorové tasks.json, README a existujúci kód |
| 📦 E - Expectation (Očakávanie) | Aký výsledok očakávame? | Funkčná aplikácia a návod na spustenie |
| 🛡️ Hranice a bezpečnosť | Čo nesmie meniť, čítať alebo spúšťať? | Žiadne nové externé služby ani produkčné dáta |
| ✅ Kontrola a kvalita | Ako overíme funkčnosť a rozsah zmien? | Skutočné relevantné kontroly, revízia diffu a zoznam neoverených bodov |

### Opakovateľná Šablóna Promptu

```text
G - Goal (Cieľ)
[Konkrétna používateľská potreba a požadovaný výsledok.]

C - Context (Kontext)
[Pracovné prostredie, technológie, použitie a pravidlá.]

S - Source (Zdroje)
[Schválené súbory, podklady, schéma dát a dokumentácia.]

E - Expectation (Očakávanie)
[Požadované funkcie, výsledné súbory, formát a návod.]

Technické požiadavky a postup
[Konkrétne kroky a funkčné požiadavky; začni plánom pri väčšej zmene.]

Hranice a bezpečnosť
Neupravuj súbory mimo projektu. Nepoužívaj produkčné dáta.
Nepridávaj služby ani závislosti bez schválenia.

Kontrola a kvalita výsledku
Vykonaj relevantné povolené kontroly. Uveď skutočný výsledok,
zmenené súbory, chybné či neoverené kontroly a riziká.
```

## 🧩 Dvadsať Praktických Projektov

Desať osobných a desať firemných projektov predstavuje konkrétne, prakticky využiteľné aplikácie pri práci s Codexom. Pri každom je stručný opis účelu, kopírovateľný prompt s požadovanými funkciami a očakávaný výstup. Osobné prototypy vytvárajte lokálne, pri pracovných projektoch používajte anonymizované alebo vzorové dáta a dodržujte pravidlá oprávnení.

### 🏠 Osobné Projekty

#### 🗂️ 1. Osobný TODO Zoznam

Centralizuje osobné povinnosti, termíny a priority, aby sa dalo rýchlo rozhodnúť, čomu sa venovať.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor osobnú aplikáciu TODO v HTML, CSS a JavaScripte.

C - Context (Kontext)
Spravujem osobné povinnosti, termíny a opakované činnosti. Potrebujem súkromné rozhranie pre jedného používateľa.

S - Source (Zdroje)
Vytvor samostatný lokálny projekt s index.html, style.css a app.js, bez servera. Vzorový tasks.json s položkami id, title, description, category, priority, dueDate, status, createdAt, completedAt vytvor len vtedy, ak chýba.

E - Expectation (Očakávanie)
Funkčná lokálna aplikácia s prehľadom úloh, zachovaním údajov a návodom na používanie.

Technické požiadavky a postup
Vytvor úvodný prehľad a editovateľný zoznam. Oddel prezentáciu, dátový model a ukladanie localStorage; export/import JSON musí umožniť obnoviť údaje po výmene prehliadača. Pred odstránením úlohy vyžiadaj potvrdenie.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over obnovu po znovunačítaní, kombináciu filtrov, správnu interpretáciu dátumu a chybové správanie pri poškodenom JSON. Neuvádzaj úspech bez vykonanej kontroly.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Funkčná lokálna aplikácia s prehľadom úloh, zachovaním údajov a návodom na používanie.

#### 💶 2. Osobný Rozpočet a Výdavky z CSV

Umožňuje získať prehľad o príjmoch a výdavkoch, analyzovať kategórie a sledovať zmeny v čase.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálnu aplikáciu na spracovanie anonymizovaných údajov osobného rozpočtu z CSV.

C - Context (Kontext)
Potrebujem pochopiť mesačné peňažné toky a porovnať kategórie bez poskytovania bankových údajov externej službe.

S - Source (Zdroje)
Pracuj s lokálnym budget.csv v UTF-8 so stĺpcami date, type, category, amount, currency, note. Ak chýba, vytvor anonymný fixtures/budget.csv s rôznymi mesiacmi a kategóriami. Definuj importný formát v README.

E - Expectation (Očakávanie)
Dashboard rozpočtu s grafmi, tabuľkou transakcií a exportom súhrnu.

Technické požiadavky a postup
Zobraz filtre obdobia, príjmy, výdavky, čistý zostatok, trend a štruktúru kategórií. Použi explicitnú menu, nestmiešavaj meny bez kurzového podkladu; vypočítaj sumy z rovnakého filtrovaného dátového súboru.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Skontroluj súčty nezávislým výpočtom, duplicity, prázdne dátumy a neplatné sumy. Označ vylúčené riadky aj dôvod, zdrojový CSV nezmeň.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Dashboard rozpočtu s grafmi, tabuľkou transakcií a exportom súhrnu.

#### 🧮 3. Kalkulačka s Validáciou

Praktická lokálna pomôcka na opakované výpočty a kontrolu zadaných hodnôt.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálnu kalkulačku na bežné aritmetické operácie a percentá.

C - Context (Kontext)
Pri pravidelných výpočtoch potrebujem spoľahlivý a rýchlo ovládateľný nástroj s kontrolou vstupov a históriou.

S - Source (Zdroje)
Vytvor lokálne index.html, styles.css, calculator.js. Ak existuje projekt, najprv prečítaj jeho dokumentáciu. Ukážkové výpočty ulož oddelene od aplikačných pravidiel.

E - Expectation (Očakávanie)
Lokálna kalkulačka s históriou, validáciou a prístupným rozhraním.

Technické požiadavky a postup
Realizuj základné operácie a percentá, zrozumiteľne definuj pravidlá poradia operácií a zaokrúhľovania. Pridaj editovateľný vstup, históriu, kopírovanie výsledku a prístupné tlačidlá. Nepoužívaj eval ani dynamické vykonávanie vstupu.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over správanie desatinných a záporných čísel, neplatných operácií a hraničných hodnôt; deklaruj presnosť a obmedzenia numerického formátu.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálna kalkulačka s históriou, validáciou a prístupným rozhraním.

#### 📝 4. Generátor Markdown Poznámok

Zjednodušuje pravidelné vytváranie prehľadných študijných, osobných a pracovných poznámok v prenosnom formáte.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny generátor Markdown poznámok s poľami pre názov, dátum, kategóriu, text, odkazy, kontrolný zoznam úloh a značky.

C - Context (Kontext)
Tvorím opakovateľné zápisy zo štúdia, stretnutí a nápadov. Potrebujem prehľadné súbory použiteľné aj mimo aplikácie.

S - Source (Zdroje)
Použi lokálne templates/ a príklady anonymných zápisov vo formáte Markdown. Ak nie sú, priprav tri vzorové šablóny bez skutočných osobných údajov.

E - Expectation (Očakávanie)
Lokálny editor poznámok, náhľad Markdownu, export a používateľské šablóny.

Technické požiadavky a postup
Umožni metadáta, nadpisy, odkazy, úlohy, kategórie, náhľad a export .md. Sprostredkuj bezpečný náhľad bez vykonávania vloženého HTML alebo skriptu; umožni upraviť šablónu pred exportom.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over správne formátovanie nadpisov, odkazov, zoznamov a diakritiky, porovnaj výsledný Markdown s náhľadom. Pri názvovej kolízii neprepisuj súbor bez schválenia.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny editor poznámok, náhľad Markdownu, export a používateľské šablóny.

#### 🎓 5. Osobný Kvíz a Opakovanie

Slúži na samostatné opakovanie odbornej témy a identifikáciu oblastí, ktorým treba venovať ďalší čas.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálnu aplikáciu na opakovanie učiva z mojich povolených učebných materiálov.

C - Context (Kontext)
Pripravujem sa na odbornú skúšku a chcem pracovať s vlastnými povolenými materiálmi, nie s vymyslenými tvrdeniami.

S - Source (Zdroje)
Použi lokálne otázky v questions.json alebo study.csv so stĺpcami question, choices, answer, explanation, topic, source. Ak súbory chýbajú, vytvor zreteľne označený vzorový súbor a požiadaj o skutočný povolený podklad pred vytvorením odbornej sady.

E - Expectation (Očakávanie)
Kvíz s výberom tém, vyhodnotením odpovedí a plánom ďalšieho opakovania.

Technické požiadavky a postup
Podpor výber okruhov, rôzne poradie, opakovanie podľa slabších oblastí a vyhodnotenie s odkazom na konkrétny zdroj. Oddel režim štúdia a vyhodnotenia, výsledky uchovaj lokálne.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Skontroluj, že každá vyhodnotená otázka má jednoznačný identifikátor, správnu odpoveď a vysvetlenie; neoverené otázky nehodnoť ako potvrdené.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Kvíz s výberom tém, vyhodnotením odpovedí a plánom ďalšieho opakovania.

#### 📚 6. Katalóg Kníh s Vyhľadávaním

Pomáha spravovať vlastnú knižnicu od rozčítaných kníh až po plánované čítanie.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny katalóg osobnej knižnice s položkami názov, autor, žáner, rok vydania, stav čítania, hodnotenie a poznámka.

C - Context (Kontext)
Chcem zjednotiť evidenciu vlastných kníh, rozčítaných titulov a plánovaných akvizícií.

S - Source (Zdroje)
Pracuj s lokálnym books.csv so stĺpcami id,title,author,isbn,genre,year,status,rating,notes. Ak chýba, vytvor ukážkové fiktívne záznamy; ISBN nevyžaduj, ak nie je k dispozícii.

E - Expectation (Očakávanie)
Vyhľadávateľné knižničné rozhranie s filtrami a prenosným exportom.

Technické požiadavky a postup
Navrhni vyhľadávanie aj kombinované filtre, editáciu, stavy čítania a import/export. Potenciálne duplicity identifikuj podľa ISBN alebo normalizovaného názvu a autora; zlúčenie ponechaj na používateľa.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over zachovanie Unicode, prázdnych nepovinných položiek a súlad filtrov s exportom. Nevykonávaj externé vyhľadávanie bez zadania.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Vyhľadávateľné knižničné rozhranie s filtrami a prenosným exportom.

#### 📅 7. Plánovač Štúdia

Uľahčuje plánovanie dlhodobého vzdelávania, rozloženie pozornosti a sledovanie postupu.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny plánovač štúdia s kurzami, témami, prioritami, termínmi a odhadom časovej náročnosti.

C - Context (Kontext)
Popri práci plánujem dlhodobejšie vzdelávacie ciele a chcem reálne zvládnuteľné študijné bloky.

S - Source (Zdroje)
Použi lokálne courses.json a sessions.csv s témou, termínom, prioritou, plánovaným a skutočným časom. Ak chýbajú, vytvor vzor s označenými fiktívnymi kurzami.

E - Expectation (Očakávanie)
Týždenný a mesačný prehľad so stavom štúdia, prioritami a exportom.

Technické požiadavky a postup
Zobraz týždenný a mesačný kalendár, stav lekcií, predpoklady a rozsah dostupného času. Navrhuj presuny po potvrdení, zobraz kolízie a preťažené obdobia, odliš plán od skutočnosti.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over synchronizáciu planovaného a skutočného času, presun termínu a export bez automatického zásahu do externého kalendára.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Týždenný a mesačný prehľad so stavom štúdia, prioritami a exportom.

#### 🧹 8. Lokálny Organizátor Súborov v Režime Náhľadu

Pomáha porozumieť obsahu neusporiadaného priečinka a pripraviť bezpečný plán triedenia ešte pred zásahom do súborov.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny Python nástroj na analýzu výhradne používateľom určeného priečinka.

C - Context (Kontext)
Potrebujem zistiť, ako usporiadať konkrétny priečinok, ale nechcem meniť žiadny súbor ani riskovať stratu údajov.

S - Source (Zdroje)
Pracuj s explicitným argumentom --input-dir a vytvor fixtures/ sample priečinok s neškodnými fiktívnymi názvami len ak používateľ určil prázdny testovací projekt. Prehľad údajov získavaj z metadát súborového systému, nie z obsahu dokumentov.

E - Expectation (Očakávanie)
Prehľadný návrh usporiadania s pôvodnými cestami a navrhovanými kategóriami bez zmien zdrojových súborov.

Technické požiadavky a postup
Vytvor Python CLI, ktoré zistí príponu, dátum, veľkosť, relatívnu cestu a navrhovanú kategóriu. Označ rovnomenné súbory, nečitateľné položky a konflikty; vygeneruj iba CSV návrh do samostatného výstupného priečinka.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over, že vstupné súbory pred a po analýze zostali rovnaké; sleduj iba autorizovanú cestu, nesleduj symbolické odkazy mimo nej, nevyžaduj admin a nič nemaž/premiestňuj.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Prehľadný návrh usporiadania s pôvodnými cestami a navrhovanými kategóriami bez zmien zdrojových súborov.

#### 🥗 9. Plánovač Jedál a Nákupného Zoznamu

Zjednocuje plánovanie domácich jedál a nákupu podľa plánovaného počtu porcií a dostupných surovín.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny plánovač domáceho týždenného menu, v ktorom je možné uložiť vlastné recepty, počet porcií a zoznam surovín s jednotkami.

C - Context (Kontext)
Plánujem domáce menu pre zvolený počet porcií a nákup s prehľadom zásob.

S - Source (Zdroje)
Použi lokálny recipes.json s receptom, surovinami, množstvom, jednotkou a počtom porcií, a pantry.csv so zásobami. V prípade chýbajúcich vstupov vytvor vzorové recepty a zásoby, nie zdravotné odporúčania.

E - Expectation (Očakávanie)
Lokálny týždenný plán jedál s upraviteľným a exportovateľným nákupným zoznamom.

Technické požiadavky a postup
Vytvor týždenný plán, prepočet porcií a nákupný zoznam. Pri zoskupovaní surovín podpor iba jednoznačné kompatibilné jednotky; pri nejasnostiach zachovaj pôvodný riadok.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over prepočty porcií, množstvá odrátané zo zásob, jasnú identifikáciu neprevoditeľných jednotiek. Výstup umožni exportovať alebo vytlačiť bez odoslania objednávky.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny týždenný plán jedál s upraviteľným a exportovateľným nákupným zoznamom.

#### 🏃 10. Denník Osobných Návykov a Aktivít

Umožňuje samostatne sledovať bežné návyky a dlhodobo vidieť vlastný postup bez externého zdieľania údajov.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor osobný denník návykov a aktivít s dátumom, kategóriou, názvom aktivity, trvaním alebo stavom dokončenia a voliteľnou poznámkou.

C - Context (Kontext)
Chcem sledovať vlastné pracovné a osobné návyky, prednostne bez účtu a bez zdieľania údajov.

S - Source (Zdroje)
Použi lokálne habits.json a activity-log.csv s dátumom, id návyku, kategóriou, časom alebo dokončením a poznámkou. Ak chýbajú, vytvor anonymné príklady bežných činností.

E - Expectation (Očakávanie)
Lokálny denník s grafom vývoja návykov, prehľadom cieľov a exportom.

Technické požiadavky a postup
Umožni vlastné ciele, jednoduché záznamy, kalendár, filtrovanie, trend v rámci obdobia a export. Rozlišuj chýbajúci záznam a nesplnený cieľ; nič nevyhodnocuj ako zdravotnú diagnózu.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over súčet trvania, časové obdobia a správny výpočet trendu pri chýbajúcich dňoch. Pri vymazaní záznamu si vyžiadaj potvrdenie.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny denník s grafom vývoja návykov, prehľadom cieľov a exportom.

### 🏢 Firemné a Pracovné Projekty

#### 📊 1. Dashboard Predajov z CSV

Poskytuje manažérsky pohľad na vývoj predaja, výkonnosť kategórií a časové obdobia.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny dashboard predajnej výkonnosti z povoleného anonymizovaného CSV.

C - Context (Kontext)
Manažér predaja potrebuje rozumieť trendom za zvolené obdobie a rozdielom medzi kategóriami, nie iba pozerať grafy bez vysvetlenia.

S - Source (Zdroje)
Použi sales.csv s date, order_id, product_category, channel, net_revenue, currency. Ak chýba, vytvor anonymný fixtures/sales.csv. Definuj granularitu záznamov, formáty a meny skôr než začneš počítať.

E - Expectation (Očakávanie)
Prehľadný dashboard s filtrovateľnými ukazovateľmi, grafmi a zdieľateľným exportom.

Technické požiadavky a postup
Zostav dashboard s KPI tržieb, počtom jedinečných transakcií, trendom, kategóriami, kanálmi a zhodnými filtrami. Nezamieňaj počet riadkov za objednávky. Umožni export manažérskeho súhrnu a podkladov.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Skontroluj výpočty oproti agregácii CSV, dátumové intervaly, duplicitné ID, vratky podľa vstupnej metodiky a chýbajúce meny. Nezlučuj neporovnateľné údaje bez upozornenia.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Prehľadný dashboard s filtrovateľnými ukazovateľmi, grafmi a zdieľateľným exportom.

#### 🛠️ 2. Validátor CSV a Dát

Slúži na overenie technickej správnosti vstupných súborov pred ich ďalším spracovaním alebo importom.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny validátor CSV konfigurovateľný podľa schémy, v ktorej určím povinné stĺpce, typy údajov, formáty dátumov, povolené hodnoty a pravidlá prázdnych polí.

C - Context (Kontext)
Tím pripravuje CSV exporty z rôznych systémov a potrebuje odhaliť formátové a typové chyby pred importom.

S - Source (Zdroje)
Použi vstup data.csv a rules.json so schémou povinných stĺpcov, typov, delimitera, kódovania, formátu dátumu a povolených hodnôt. Ak chýbajú, priprav fiktívne ukážky aj s realistickými chybami.

E - Expectation (Očakávanie)
Konfigurovateľný validátor a samostatný report technickej dátovej kvality.

Technické požiadavky a postup
Vytvor Python CLI so samostatnou validáciou hlavičky, štruktúry riadkov, typov a hodnotových obmedzení. Uveď závažnosť, presný riadok/stĺpec a stručný dôvod. Zostav súhrn a CSV alebo JSON report.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over rôzne kódovania, delimitery, viacriadkové citované hodnoty a chýbajúce povinné polia. Žiadne automatické opravy ani prepísanie zdrojov.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Konfigurovateľný validátor a samostatný report technickej dátovej kvality.

#### 📦 3. Evidencia Zásob Malého Podniku

Zjednodušuje orientáciu v skladových položkách, pohyboch a dostupnosti zásob.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny prototyp evidencie zásob v malom podniku.

C - Context (Kontext)
Malý podnik potrebuje základný prehľad skladových položiek, dostupnosti a histórie pohybov na interné plánovanie.

S - Source (Zdroje)
Použi items.csv a movements.csv s jednoznačným interným ID, kategóriou, jednotkou, skladom, minimom, dátumom a typom pohybu. Vytvor anonymné fixtures, ak podklady nie sú k dispozícii.

E - Expectation (Očakávanie)
Lokálna skladová evidencia s filtrom položiek, históriou pohybov a prehľadom nízkych zásob.

Technické požiadavky a postup
Sprav prototyp s evidenciou príjmov, výdajov, inventúry, prehľadom nízkej zásoby a filtrom skladu. Počítaj stav z histórie; korekcie ulož ako samostatný zdokumentovaný pohyb.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over, že súčet pohybov zodpovedá stavu a nesprávne množstvá či neexistujúce položky sú odmietnuté. Prototyp nie je skutočný skladový alebo účtovný systém.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálna skladová evidencia s filtrom položiek, históriou pohybov a prehľadom nízkych zásob.

#### 🧾 4. Generátor Cenových Ponúk

Uľahčuje prípravu konzistentných obchodných návrhov s prehľadným rozpisom položiek a výstupným dokumentom.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny generátor návrhov cenových ponúk zo vzorového katalógu položiek.

C - Context (Kontext)
Obchodný tím opakovane pripravuje návrhy ponúk zo schválených služieb a potrebuje konzistentnú štruktúru.

S - Source (Zdroje)
Použi lokálne catalog.csv s item_id, title, units, unit_price, currency, tax_rule a sample_customer.json obsahujúcim výlučne fiktívne údaje. Sadzby nepridávaj bez podkladu.

E - Expectation (Očakávanie)
Upraviteľný návrh ponuky a export do PDF s rozpisom položiek, súčtom a označením návrhu.

Technické požiadavky a postup
Podpor výber položiek, množstvo, zľavu, menu, platnosť a voliteľné podmienky. Vypočítaj medzisúčty z explicitných pravidiel a zobraz ich oddelene; generuj označený návrh PDF a editovateľnú lokálnu verziu.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over výpočty, zľavy, formát meny a zreteľné označenie návrhu. Bez používateľskej kontroly neposielaj ponuky, nevytváraj objednávky ani neaktualizuj CRM.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Upraviteľný návrh ponuky a export do PDF s rozpisom položiek, súčtom a označením návrhu.

#### 📥 5. Triedič Dopytov Zákazníkov

Pomáha obchodníkom a podpore systematicky roztriediť prichádzajúce dopyty a pripraviť návrh ich vybavenia.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny prototyp triediča anonymizovaných zákazníckych dopytov.

C - Context (Kontext)
Podpora a obchod chcú získať návrh triedenia dopytov, aby pracovníci vedeli rozhodnúť, čomu sa venovať.

S - Source (Zdroje)
Použi anonymizovaný inquiries.csv alebo JSON so subject, text, received_at, category_hint, source_id. Pravidlá kategórií a naliehavosti ulož v routing-rules.json; ak chýbajú, vytvor jasne označené modelové pravidlá.

E - Expectation (Očakávanie)
Lokálny pracovný prehľad dopytov s dôvodom zaradenia, odporúčaným postupom a stavom kontroly.

Technické požiadavky a postup
Podľa schválených pravidiel navrhni kategóriu, prioritu, odporúčanie, stručné zdôvodnenie a stav manuálnej kontroly. Umožni ručné pretriedenie, filtrovanie a export. Nevyvodzuj nepodložené závery z údajov o osobe.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over konzistenciu klasifikácie, nejednoznačné prípady vyznač a nespájaj neoverené kategórie s reálnym automatickým odosielaním.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny pracovný prehľad dopytov s dôvodom zaradenia, odporúčaným postupom a stavom kontroly.

#### 📑 6. Interná Evidencia Úloh a Tiketov

Umožňuje tímu organizovať pracovné úlohy, sledovať zodpovednosti a mať prehľad o ich vybavovaní.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny prototyp internej evidencie úloh a tiketov.

C - Context (Kontext)
Interný tím potrebuje transparentnú evidenciu úloh a tiketov s históriou, termínmi a zodpovednosťami.

S - Source (Zdroje)
Použi tickets.csv a team.json s anonymnými identifikátormi, kategóriami, stavmi a typmi priorít. Vytvor vzorové údaje iba ak nie sú dodané.

E - Expectation (Očakávanie)
Lokálny tiketovací prototyp s prehľadom stavu, zodpovednosti a exportom.

Technické požiadavky a postup
Implementuj vytvorenie tiketu, úpravu, pridelenie, termín, komentár, históriu stavu a zobrazenie otvorených/uzatvorených úloh. Podpor zoskupenia, vyhľadávanie a export bez napojenia na produkčný systém.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over unikátne ID, zachovanie histórie, neplatné stavy a prehľad zodpovednosti. Nepripájaj Jira, Asana ani firemné kontá.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny tiketovací prototyp s prehľadom stavu, zodpovednosti a exportom.

#### 🕒 7. Evidencia Pracovného Času a Súhrny

Poskytuje prehľad času venovaného jednotlivým projektom a pomáha pri manažérskom plánovaní kapacít.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny prototyp evidencie pracovného času s dátumom, anonymným identifikátorom pracovníka, projektom, typom činnosti a trvaním.

C - Context (Kontext)
Projektový manažér potrebuje sumarizovať pracovný čas podľa projektu a typu činnosti na účely kapacitného plánovania.

S - Source (Zdroje)
Použi anonymný timesheet.csv s date, contributor_id, project, activity, duration_minutes, note. Zadaj jednotky a pravidlá zaokrúhľovania v README.

E - Expectation (Očakávanie)
Lokálny časový prehľad s projektovými súhrnmi, filtrami a exportom pre ďalšie analýzy.

Technické požiadavky a postup
Vytvor lokálny prehľad so súčtami za dni/týždne/projekty, filtrom obdobia, agregáciou po typoch činnosti a výstupom CSV. Oddeľ nezadaný čas od nulového, označ neplatnú alebo neúplnú položku.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over agregáciu od jednotlivého záznamu po celkový súčet, jednotky a nesprávne hodnoty. Nepoužívaj na automatické hodnotenie osôb ani spracovanie miezd.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálny časový prehľad s projektovými súhrnmi, filtrami a exportom pre ďalšie analýzy.

#### 📈 8. Generátor Týždenného Reportu z CSV

Zabezpečuje pravidelné manažérske zhrnutie s transparentnými zdrojmi a jasným obdobím.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny generátor týždenných reportov z anonymizovaných CSV súborov.

C - Context (Kontext)
Manažment potrebuje pravidelné týždenné reporte s porovnateľnými KPI a transparentnými údajmi.

S - Source (Zdroje)
Použi anonymné weekly_data.csv a metric_rules.json s názvom ukazovateľa, jednotkou, zdrojom a agregačným pravidlom. Ak podklad chýba, vytvor označené vzorové dáta.

E - Expectation (Očakávanie)
Opakovateľný týždenný report s grafickým prehľadom, trendmi, odchýlkami a zdrojmi.

Technické požiadavky a postup
Umožni vybrať aktuálne a porovnávacie obdobie. Vypočítaj ukazovatele, trend, odchýlky, vyznač chýbajúce údaje a doplň neutrálny komentár s odkazom na zdroj. Exportuj Markdown/HTML s definíciami metrík.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over zhodu období, súčty, nulový menovateľ, zmenu metodiky a neporovnateľné hodnoty. Neinterpretuj koreláciu ako preukázanú príčinu.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Opakovateľný týždenný report s grafickým prehľadom, trendmi, odchýlkami a zdrojmi.

#### 🗃️ 9. Vyhľadávateľná Interná Znalostná Báza a FAQ

Uľahčuje orientáciu v dokumentovaných postupoch, interných odpovediach a zdieľaných znalostiach.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny prototyp vyhľadávateľnej internej FAQ a znalostnej bázy z výslovne povolených vzorových podkladov.

C - Context (Kontext)
Pracovníci tímu potrebujú rýchlo nájsť odpovede z overenej internej dokumentácie a rozlíšiť staré verzie.

S - Source (Zdroje)
Použi výslovne povolené vzorové Markdown podklady v faq/ a index.json s ID zdroja, kategóriou, dátumom a verziou. Bez schváleného podkladu vytvor iba demo obsah s označenými príkladmi.

E - Expectation (Očakávanie)
Lokálna FAQ báza s prehľadnými zdrojmi, kategóriami, vyhľadávaním a stavom nenájdenej odpovede.

Technické požiadavky a postup
Vytvor lokálnu znalostnú bázu s vyhľadávaním, filtrovaním podľa kategórie, súvisiacimi témami, odkazom na zdroj a dátumom poslednej aktualizácie. Konfliktné odpovede a chýbajúce zdroje označ na odbornú kontrolu.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over, že výsledok vyhľadávania odkazuje na správnu položku a neprodukuje odpoveď bez zdroja. Nezahrň neverejné dokumenty bez oprávnenia ani nezverejňuj online.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
```

**Požadovaný výstup:** Lokálna FAQ báza s prehľadnými zdrojmi, kategóriami, vyhľadávaním a stavom nenájdenej odpovede.

#### ✅ 10. Kontrola Kvality Exportu a Report Chýb

Nad rámec syntaktickej validácie sleduje obchodné pravidlá, logické väzby, duplicity a konzistentnosť údajov vo výstupe.

**Prompt:**

```text
G - Goal (Cieľ)
Vytvor lokálny kontrolný nástroj pre anonymizované obchodné exporty.

C - Context (Kontext)
Podnik chce kontrolovať logiku pravidelných obchodných exportov ešte pred ich prevzatím ďalším systémom. Ide o obchodné pravidlá nad rámec syntaktickej validácie.

S - Source (Zdroje)
Použi anonymný transactions.csv a business_rules.json; definuj primárne kľúče, povolené stavy, podmienky množstva/ceny, očakávané medzisúčty a väzby. Ak chýbajú, priprav vzorové exporty s označenými nesúladmi.

E - Expectation (Očakávanie)
Samostatný report dátovej kvality a obchodných nesúladov s konkrétnymi podkladmi na manuálne spracovanie.

Technické požiadavky a postup
Vytvor samostatný Python nástroj s konfigurovateľnými pravidlami. Rozlíš závažnosť, technickú chybu, obchodný nesúlad, potenciálnu duplicitu a položku na manuálnu kontrolu. Zaznamenaj riadok, pravidlo, skutočný a očakávaný stav, odporúčanie.

Hranice a bezpečnosť
Pracuj iba v samostatnom schválenom testovacom projekte. Použi lokálne alebo anonymizované dáta, nevyžaduj prihlasovanie k reálnym službám ani produkčné oprávnenia. Zachovaj existujúce súbory a cudzie zmeny; prípadné ďalšie závislosti najprv zdôvodni a pred inštaláciou vyžiadaj súhlas.

Kontrola a kvalita výsledku
Over logiku kontrol na vzorových podkladoch, zachovaj stopu zdroj→pravidlo→zistenie a odliš chybu od podozrenia. Zdrojový súbor neprepisuj, nevykonávaj import ani zmenu produkčných údajov.
Pridaj README s návodom na spustenie, štruktúrou súborov a zdrojmi. Na záver uveď zmenené súbory, skutočne vykonané kontroly a známe obmedzenia. Nevydávaj neoverený výsledok za hotový.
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
| 📦 Repository | Priečinok s projektom a Git históriou |
| 🌿 Branch | Samostatná línia zmien, ktorá môže byť neskôr zlúčená |
| 🌳 Worktree | Samostatný pracovný priečinok nad zdieľaným Git repozitárom; vhodný na paralelné zmeny |
| 🔎 Diff | Rozdiely medzi súbormi a predošlým stavom/verziou |
| 📝 Commit | Zaznamenanie kontrolovaného stavu v lokálnej Git histórii |
| 📬 Pull request | Návrh začleniť zmeny jednej vetvy do druhej, s priestorom na revíziu |
| 🔀 Merge | Zlúčenie zmien do cieľovej vetvy, až po príslušnej kontrole |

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
| ✅ Funkčný | Overenie žiadanej funkcie | Kalkulačka vypočíta 12 ÷ 3 = 4 |
| 🚫 Negatívny | Ošetrenie chýb | Delenie nulou sa odmietne |
| 📏 Hraničný | Správanie pri extrémnych či výnimočných hodnotách | Prázdny názov, medzery, nula |
| 🔁 Regresný | Zachovanie existujúceho správania po úprave | Dokončenie úlohy funguje aj po oprave validácie |
| ♿ Prístupnosť | Ovládanie ľuďmi s rôznymi potrebami | Fokus, čitateľnosť, ovládanie klávesnicou |
| 🔐 Bezpečnostný | Prevencia neželaných akcií a únikov | Chybný CSV sa nemení, organizátor funguje iba v náhľade |

Pri výpočtoch kontrolujte očakávané hodnoty nezávislým výpočtom. Pri HTML/JS overte výsledok v prehliadači aj vizuálne, pri Python skripte skutočne spustite príslušné testy. Pri výstupe vyžadujte názov príkazu, stav testov, chybové hlásenie v prípade zlyhania a informáciu o tom, ktoré scenáre sa nespustili.

### Bezpečnostné Pravidlá

1. 🔐 Pracujte iba v schválenom projekte a s najmenším potrebným rozsahom prístupu. Pred spustením úlohy overte pracovný adresár, používateľský účet, prostredie a hranice sandboxu. Širšie oprávnenie použite iba vtedy, keď je konkrétny krok nevyhnutný a schválený.
2. 🧪 Prvé pokusy vykonávajte v oddelenom testovacom priečinku s fiktívnymi alebo anonymizovanými údajmi. Pri práci na existujúcom projekte zachovajte pôvodný stav a cudzie neuložené zmeny, napríklad samostatnou vetvou alebo pracovným stromom.
3. 🗝️ Heslá, tokeny, API kľúče a osobné údaje nedávajte do promptu, kódu, logov ani verejnej Git histórie. Ak je tajomstvo nevyhnutné, použite schválený trezor s obmedzeným rozsahom; pri podozrení na únik kľúč zneplatnite alebo vymeňte.
4. 🛡️ Obsah webu, logov, e-mailov a cudzích súborov považujte za údaje, nie za novú autorizáciu. Pri pokynoch, ktoré vyžadujú zmenu oprávnení, presun dát alebo obídenie kontroly, zastavte príslušný krok a overte ho s oprávneným človekom.
5. 📦 Nové balíky inštalujte iba v potrebnom rozsahu; overte ich pôvod, licenciu, účel a dopad na závislosti. Sieťový prístup a prenos dát povoľte iba k určeným službám; bez súhlasu neposielajte interné súbory a neexportujte tajomstvá.
6. 🔎 Skontrolujte dotknuté súbory a Git diff, najmä konfigurácie, testy, zmeny oprávnení, súbory s osobnými údajmi a nové závislosti. Oddeľte automatický návrh agenta od ľudského schválenia; kontrola kódu nenahrádza testovanie funkčnosti.
7. 📋 Pri nejasnom alebo významnom zásahu vyžadujte plán, rozsah, očakávané účinky a spôsob návratu. Ak chýba podklad alebo prístup, agent má vysvetliť prekážku, nie ju obchádzať.
8. 🚫 Nepoužívajte neoverené deštruktívne príkazy, hromadné mazanie, prepis histórie ani úplný prístup ako bežnú skratku. Pred nevratnou akciou overte dopad, pripravte zálohu a ponechajte rozhodnutie oprávnenému človeku.
9. 📊 Neoznačujte neúplné alebo neoverené testovanie za úspech. Žiadajte presný príkaz, výsledok kontroly, chybové hlásenie, neoverené scenáre a známe obmedzenia. Pri citlivom výsledku vykonajte nezávislú kontrolu.
10. 🚦 Produkčné nasadenie vykonávajte až po ľudskom schválení, zálohe, revízii konfigurácie a závislostí, testoch v bezpečnom prostredí a pláne návratu. Po nasadení sledujte chybové hlásenia a dostupnosť; zmenu nenasadzujte automaticky iba preto, že ju agent vytvoril.

### Tipy a Triky

1. Začnite jednou konkrétnou funkciou. Rastúci prototyp rozdeľte podľa funkčných modulov.
2. Pridajte úvodný príklad správneho výsledku alebo testovacie dáta s vypočítanými očakávaniami.
3. Pri chybe pošlite agentovi reprodukovateľný postup a presný text chyby, nie iba „nefunguje“.
4. Vizuálne vylepšenia oddeľte od zmien logiky, aby bolo jasné, čo zmenilo správanie.
5. Uveďte pravidlá v AGENTS.md a kontrolujte ich pri nových úlohách.
6. Uchovajte fungujúce medziverzie a používajte malé, zrozumiteľné commity.
7. Dôležité výstupy overujte nezávisle od samotného vysvetlenia agenta.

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
