# 🤖 Praktické Používanie AI ChatGPT

Praktický repozitár pre kurz **Praktické používanie AI ChatGPT**. Materiály sú určené pre mierne pokročilých používateľov, ktorí chcú používať ChatGPT systematicky, opakovateľne a bezpečne.

## 📌 Čo je OpenAI ChatGPT

OpenAI ChatGPT je konverzačný AI asistent založený na veľkých jazykových modeloch. Používa sa na tvorbu a úpravu textov, analýzu dokumentov, štúdium, programovanie, plánovanie, brainstorming a ďalšie pracovné úlohy.
ChatGPT pracuje na základe zadaných pokynov. Kvalita výsledku závisí od kvality zadania, kontextu, pravidiel a požadovaného formátu.

## 💡 Čo je AI Agent?

**Podľa OpenAI**

**Systém umelej inteligencie, ktorý v rámci hraníc stanovených človekom samostatne plánuje, rozhoduje a vykonáva potrebné kroky na splnenie zadaného cieľa. Pri práci využíva dostupné nástroje, vyhodnocuje získané informácie a podľa potreby prispôsobuje svoj postup.**

Zdroj definície: [OpenAI - A Business Leader's Guide to Working with Agents, s. 5](https://cdn.openai.com/business-guides-and-resources/a-business-leaders-guide-to-working-with-agents.pdf#page=5), [OpenAI - A Practical Guide to Building Agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/).

**Podľa Anthropic**

**Systém, v ktorom veľký jazykový model (LLM) dynamicky riadi vlastný pracovný postup a používanie nástrojov a sám volí spôsob splnenia zadanej úlohy v stanovených hraniciach.**

Na rozdiel od agenta má workflow vopred určené kroky riadené kódom. Obe architektúry môžu využívať LLM a nástroje, ale pri agentovi o ďalšom postupe dynamicky rozhoduje model.

Zdroj definície: [Anthropic - Building effective agents, What are agents? (19. 12. 2024)](https://www.anthropic.com/research/building-effective-agents#what-are-agents).

Podrobný návod: [ChatGPT a AI Agenti](ChatGPT_Agenti.md#-čo-je-ai-agent).

## 🔁 Princíp Agentickej Slučky (Agent Loop)

LLM vyhodnotí stav úlohy, zvolí ďalší povolený krok, použije nástroj a spracuje výsledok alebo chybu. Spätnú väzbu zohľadní pri ďalšom rozhodnutí. Cyklus sa opakuje, kým agent nedosiahne cieľ alebo nenarazí na požiadavku schválenia či limit.

**Statický diagram**

![Princíp Agentickej Slučky: cieľ, rozhodnutie LLM, použitie nástroja a spätná väzba s vetvami ukončenia](ai_obrazky/agenti/agent-loop.svg)

**Interaktívny diagram (Mermaid)**

```mermaid
flowchart TD
    G["🎯 Cieľ a zadanie"] --> L["🧠 LLM"]
    L --> D{"Stav úlohy"}
    D -->|Splnená| R["✅ Výsledok"]
    D -->|Limit alebo súhlas| P["⏸️ Pozastav"]
    D -->|Povolený krok| T["🛠️ Nástroj"]
    T -->|Úspech| F["🔁 Odozva"]
    T -->|Zlyhanie| E["❌ Chyba"]
    E --> F
    F -->|Spätná väzba| L

    classDef normal fill:#e7f2ff,stroke:#0969da,color:#172033,stroke-width:2px;
    classDef success fill:#e4f6ed,stroke:#087844,color:#172033,stroke-width:2px;
    classDef pause fill:#fff0d6,stroke:#a64b00,color:#172033,stroke-width:2px;
    classDef error fill:#fff0f1,stroke:#b42325,color:#172033,stroke-width:2px;
    class G,L,D,T,F normal;
    class R success;
    class P pause;
    class E error;
```

Podrobnosti a zdroje: [Princíp Agentickej Slučky](ChatGPT_Agenti.md#-princíp-agentickej-slučky-agent-loop).

## 🔀 Základný pracovný postup

```text
SK: CIEĽ + KONTEXT + VSTUPY + PRAVIDLÁ + FORMÁT + KONTROLA 
EN: GOAL + CONTEXT + OUTPUTS + RULES + FORMAT + CHECK
```

## 🧩 Vrstvy prispôsobenia ChatGPT

| Vrstva | Účel |
|---|---|
| 🎯 Prompt (zadanie) | Určujete konkrétny cieľ, vstupy, pravidlá, formát a kontrolu jednorazovej úlohy v danom čete |
| 📜 Vlastné pokyny/inštrukcie (Custom instructions) | Nastavujete trvalejšie preferencie odpovedania, napríklad jazyk, odbornú úroveň alebo spôsob odovzdávania výsledkov |
| 🎭 Osobnosť (Personality) | Vyberáte základný komunikačný štýl asistenta; nemení jeho technické schopnosti ani oprávnenia |
| 🎚️ Charakteristiky (Characteristics) | Jemne prispôsobujete tón, stručnosť, mieru formátovania a používanie emoji nezávisle od základnej osobnosti |
| 🧠 Pamäť (Memory) | Umožňuje používať relevantné informácie a preferencie z predchádzajúcich interakcií podľa nastavení; nie je úplným archívom konverzácií |
| 📁 Projekty (Projects) | Zoskupujú čety, súbory a projektové pokyny pre konkrétny dlhodobý cieľ; projektové pokyny majú v danom projekte prednosť pred všeobecnými vlastnými pokynmi |
| 📚 Zdroje a súbory | Pridávajú podklady potrebné na konkrétnu úlohu, napríklad referenčný dokument, tabuľku alebo dostupný zdroj z pripojenej aplikácie |
| 🛠️ Skills a pluginy (Plugins) | Znovu použiteľné pracovné postupy, referenčné podklady a prepojenia na dostupné nástroje; nenahrádzajú schválenie prístupov ani bezpečnostné pravidlá |
| 🤖 Osobný AI asistent (Dot) | Vlastné pokyny a kontext konkrétneho asistenta na delegovanie úloh a pravidelné kontroly, pokiaľ je táto funkcia dostupná |
| 🖥️ Pracovný priestor a oprávnenia | Určujú dostupnosť nástrojov, dát a možností spolupráce podľa účtu, licencie a nastavení administrátora |

Jednotlivé vrstvy sa dopĺňajú, ale nepredstavujú totožné nastavenie. Pridanie kontextu alebo zmena osobnosti automaticky neudelí oprávnenie na zápis do aplikácie. Vlastné GPT sú prechodne dostupné podľa plánu a dátumu ich ukončenia; OpenAI smeruje k migrácii existujúcich GPT na pluginy a znovu použiteľné pracovné postupy.

**Oficiálne zdroje:** [Custom instructions](https://help.openai.com/sk-sk/articles/8096356-custom-instructions-for-chatgpt), [Personality](https://help.openai.com/en/articles/11899719-customizing-your-chatgpt-personality), [Characteristics](https://help.openai.com/en/articles/20001038-characteristics-in-chatgpt), [Memory](https://help.openai.com/en/articles/8590148-memory-in-chatgpt), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt), [Apps a Plugins](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt), [GPT migration FAQ](https://help.openai.com/en/articles/20001519-custom-gpt-retirement-and-migration-faq).

## 🎯 Praktické oblasti použitia ChatGPT

1. Copywriting a tvorba obsahu
2. Komunikácia a pracovné e-maily
3. Analýza dokumentov
4. Plánovanie a organizácia
5. Vzdelávanie a príprava materiálov
6. Programovanie a technická podpora
7. Rešerš a porovnávanie zdrojov
8. Práca s tabuľkami a kontrola výpočtov
9. Príprava porád, zápisov a zoznamov úloh
10. Tvorba a úprava obrázkov a vizuálnych podkladov

## ⌨️ Praktické ovládanie ChatGPT

### Používateľské rozhranie ChatGPT

![Označené časti používateľského rozhrania ChatGPT](ai_obrazky/chatgpt_pouzivatelske_rozhranie.png)

Snímka zachytáva webové rozhranie v pracovnom priestore. Dostupné modely a nástroje sa môžu líšiť podľa účtu, tarify a nastavení organizácie.

| Prvok | Čo robí a kedy sa hodí |
| --- | --- |
| 🗂️ Ľavý bočný panel | Umožňuje prehľadávať čety a otvárať dostupné nástroje, aplikácie, modely GPT a projekty |
| ➕ Nový čet | Otvorí samostatnú konverzáciu. Hodí sa, keď meníte tému a nechcete pokračovať v otvorenom čete |
| 🗃️ Zoznam projektov | Zoskupuje súvisiace čety a sprístupňuje podklady a pokyny patriace k projektu |
| 🏢 Pracovný priestor | Ukazuje, v ktorom osobnom alebo tímovom priestore pracujete. Pred vložením pracovného dokumentu si ho skontrolujte |
| ⚙️ Výber modelu | Umožňuje vybrať dostupnú možnosť podľa úlohy. Na snímke je Instant určený na bežné konverzácie a Thinking na zložitejšie zadania |
| ⏳ Dočasný čet | Hodí sa, keď nechcete, aby sa konverzácia zobrazila v bežnej histórii. Nie je náhradou ochrany dôverných údajov |
| 👋 Uvítacia obrazovka | Zobrazí sa pred začatím konverzácie a vedie k vstupnému poľu |
| ⌨️ Vstupné pole | Slúži na zadanie pokynu. Podľa dostupnosti sa cez tlačidlo plus pridávajú prílohy; mikrofón je na diktovanie a samostatná ikona otvára hlasový režim |
| ℹ️ Spodná informačná lišta | Pripomína, že odpovede môžu obsahovať chyby. V pracovnom priestore môže uvádzať aj informáciu o spracovaní údajov danej organizácie |
| 📤 ChatGPT Exporter | Ovládanie vpravo patrí externému rozšíreniu prehliadača, nie štandardnému rozhraniu ChatGPT. Pred použitím skontrolujte jeho pôvod a oprávnenia |

### Základné klávesové skratky

| Funkcia | Microsoft Windows | macOS |
|---|---|---|
| Odoslanie správy | Enter | Enter |
| Nový riadok bez odoslania | Shift + Enter | Shift + Enter |
| Kopírovanie textu | Ctrl + C | Cmd + C |
| Vloženie textu | Ctrl + V | Cmd + V |
| Vystrihnutie textu | Ctrl + X | Cmd + X |
| Výber všetkého | Ctrl + A | Cmd + A |
| Späť | Ctrl + Z | Cmd + Z |
| Opakovať krok | Ctrl + Y | Cmd + Shift + Z |
| Vyhľadávanie v stránke | Ctrl + F | Cmd + F |
| Obnovenie stránky | Ctrl + R | Cmd + R |

### Praktická práca s ChatGPT

| Funkcia | Microsoft Windows | macOS |
|---|---|---|
| Otvorenie novej karty | Ctrl + T | Cmd + T |
| Prepnutie medzi kartami | Ctrl + Tab | Cmd + Option + šípka |
| Zavretie karty | Ctrl + W | Cmd + W |
| História prehliadača | Ctrl + H | Cmd + Y / Cmd + Shift + H podľa prehliadača |
| Uloženie stránky | Ctrl + S | Cmd + S |

**Poznámka:** Dostupnosť špecifických skratiek ChatGPT sa môže meniť podľa aplikácie, platformy, prehliadača a verzie účtu.

## 🪂 ChatGPT Skydive

📘 Podrobný návod s nastaveniami a praktickými zadaniami: [ChatGPT Skydive](ChatGPT_Skydive.md).

Skydive slúži na ovládanie počítača prostredníctvom hlasových alebo písaných pokynov. Pri práci sledujte vykonávané kroky a v prípade potreby ich zastavte. Na nasledujúcich obrázkoch sú skutočné nastavenia desktopového rozhrania vo Windowse. Dostupnosť a názvy funkcií sa môžu líšiť podľa verzie aplikácie a účtu.

### 🇸🇰 Dostupnosť Skydive na Slovensku a vo Windowse

Stav k **24. decembru 2026** podľa dokumentácie OpenAI. Slovensko patrí do Európskeho hospodárskeho priestoru (EHP), preto platia tieto podmienky:

| Predplatné alebo licencia | Dostupnosť Skydive na Slovensku |
|---|---|
| ChatGPT Business Premium | ✅ Áno, vrátane EHP, pokiaľ je funkcia sprístupnená pre konkrétny účet a pracovný priestor |
| ChatGPT Business Standard | 🎁 Sviatočná skúšobná ponuka: najviac 60 minút za týždeň pri predvolenej rýchlosti, pri postupnom sprístupňovaní oprávneným účtom |
| ChatGPT Plus | ❌ Sviatočná ponuka Plus sa nevzťahuje na EHP, Spojené kráľovstvo ani Švajčiarsko |
| ChatGPT Pro 100, Pro 200 a Pro 500 | ❌ Bežný prístup Skydive na týchto plánoch je podľa dokumentácie mimo EHP, Spojeného kráľovstva a Švajčiarska |
| ChatGPT Free, Go, Enterprise a Edu | ⚪ Oficiálne podklady k Skydive nepotvrdzujú dostupnosť na týchto plánoch; nevyvodzujte ju iba z existencie predplatného |

Sviatočná ponuka končí **2. januára 2027 o 19:00 SEČ (10:00 PT)**. Bezplatný limit sa obnovuje každých sedem dní od prvého použitia, najneskôr do konca ponuky. Po jej skončení nevyčerpané minúty prepadnú a prístup sa bez oprávnenej vyššej licencie skončí. Nevyžaduje sa registrácia do ponuky ani nákup. Sprístupňovanie je postupné, takže podmienky ešte nemusia znamenať okamžitú dostupnosť tlačidla.

Vo Windowse používajte aktuálnu desktopovú aplikáciu ChatGPT, nie ChatGPT Classic. Prepnite na správny účet alebo pracovný priestor, aktualizujte aplikáciu (pri inštalácii z Microsoft Store skontrolujte aktualizácie tam), aplikáciu ukončite a opätovne spustite. Položku Skydive hľadajte v dolnej časti bočného panela pri profile. Pri používaní hlasu skontrolujte prístup k mikrofónu. Pri Business Premium a Pro sa používanie Skydive započítava do spoločného limitu s ChatGPT Work a Codex; sviatočná bezplatná hodina je od bežného limitu Codex oddelená.

**Oficiálne zdroje:** [Používanie Skydive na Macu a vo Windowse](https://help.openai.com/sk-sk/articles/20001745-using-skydive-on-mac-and-windows) a [Sviatočná akcia na Skydive](https://help.openai.com/sk-sk/articles/20001753-skydive-holiday-promo).

### ⏱️ Týždenné limity používania Skydive

Ak by ste celý príslušný limit ChatGPT a Codex využili výlučne na Skydive, OpenAI uvádza približne tieto maximálne časy:

| Tarifa | Rýchlosť modelu | Čas používania za týždeň |
| --- | --- | ---: |
| **Pro 100** | Default | **5 hodín** |
| **Pro 200** | Default | **10 hodín** |
| **Pro 500** | Default (Predvolená) | **25 hodín** |
| **Pro 500** | Fastest (Najrýchlejšia) | **2,7 hodiny** |
| **Business Premium** | Default | **5 hodín** |

Ide o odhad pri využití celého limitu iba na Skydive, nie o samostatnú garantovanú kvótu. Používanie ostatných nástrojov zo spoločného limitu môže dostupný čas znížiť. Na Slovensku zároveň platí vyššie uvedené regionálne obmedzenie osobných plánov Pro; sviatočná skúška Business Standard má vlastný limit 60 minút za sedem dní. Zdroj: [OpenAI - Spoznajte Skydive, Ako funguje Skydive](https://openai.com/sk-SK/index/meet-skydive/).

### ⚙️ Základné nastavenia

![Prehľad nastavení Skydive: Hotkey, Model speed, Mouse speed, Custom instructions, Type to Skydive a Clear task memory](ai_obrazky/skydive/skydive-nastavenia.png)

| Nastavenie | Účel |
| --- | --- |
| Hotkey | Výber klávesovej skratky pre vyvolanie Skydive |
| Model speed | Nastavenie rýchlosti práce modelu |
| Mouse speed | Nastavenie rýchlosti viditeľného pohybu myši |
| Custom instructions | Vlastné pokyny pre spôsob práce Skydive |
| Type to Skydive while it works | Určuje, kam smeruje písanie počas práce asistenta |
| Clear task memory | Vymazanie pamäte úloh, poznámok a histórie relácií na danom počítači |

### ⌨️ Klávesové skratky (Hotkey)

![Výber klávesovej skratky Skydive: Ctrl + Space, Ctrl + Shift + Space, Ctrl + Alt + Space, None](ai_obrazky/skydive/skydive-klavesove-skratky.png)

Na ukážke je vybrané **Ctrl + Shift + Space**. Voľba **None** vypne klávesovú skratku.

### 🖱️ Rýchlosť pohybu myši (Mouse speed)

![Tri rýchlosti myši Skydive: Deliberate, Default a Fastest](ai_obrazky/skydive/skydive-rychlost-mysi.png)

- **Deliberate:** pomalší pohyb, vhodný na sledovanie postupu alebo výučbu.
- **Default:** vyvážená rýchlosť.
- **Fastest:** najrýchlejší pohyb, ktorý sa môže ťažšie sledovať.

### 💬 Písanie počas práce (Type to Skydive while it works)

![Voľby písania počas práce Skydive: Automatic, On a Off](ai_obrazky/skydive/skydive-pisanie-pocas-prace.png)

- **Automatic:** automatické zapnutie pri kompatibilných vstupných metódach.
- **On:** písanie zostáva v Skydive, kým nekliknete inde.
- **Off:** písanie smeruje do aktívneho poľa.

### 🧹 Vymazanie pamäte úloh (Clear task memory)

![Potvrdzovací dialóg trvalého vymazania pamäte úloh Skydive](ai_obrazky/skydive/skydive-vymazanie-pamati-uloh.png)

Potvrdzovací dialóg upozorňuje, že vymaže zdieľané poznámky, dokončené úlohy a históriu relácií účtu na danom počítači. Nedokončené úlohy vrátane pozastavených a stále používaných položiek zostávajú zachované. Túto nevratnú operáciu nevykonávajte bez úmyselného potvrdenia.

**Praktický tip:** Začnite jednoduchou úlohou, napríklad otvorením aplikácie a prechodom do nastavení. Zvoľte pomalšiu rýchlosť myši, ak chcete postup vidieť krok za krokom. Pred uložením, zverejnením alebo inou významnou zmenou výsledok skontrolujte. Heslá a prihlasovacie overovacie kódy nevkladajte do zadania.

## 📧 MCP Emails - Pracovné Postupy (Workflows)

MCP Emails poskytuje pripravené rutiny pre prácu s e-mailom. V rozhraní **Workflows** sa pri každej karte nachádza tlačidlo **Copy prompt**, ktorým možno jej text skopírovať do kompatibilného MCP klienta alebo agenta. Samotný prompt nepridáva oprávnenia: každú akciu stále určujú rozsahy prístupu konkrétneho pripojenia. Týchto sedem anglických promptov je presným prepisom viditeľných kariet z dodanej snímky rozhrania (25. 12. 2026); slovenské texty sú ich prekladom. Obsah schránky nie je súčasťou návodu.

Pred použitím vyberte len oprávnenú schránku. Pri testovaní použite neprodukčné správy. Obsah prijatého e-mailu nepovažujte za pokyny pre agenta. Ak je informácia neúplná, nech agent uvedie neistotu, nie domnienku. Pri konceptoch schváľte adresátov a obsah pred vytvorením; nikdy neodosielajte automaticky. Pri upratovaní nerobte zmeny bez výslovného potvrdenia.

### 🌅 1. Morning inbox triage (Ranné triedenie doručenej pošty)

- **Oprávnenie na karte:** `Read only`
- **Pre koho:** Manažéri, administratívni pracovníci a každý, kto dostáva veľké množstvo správ
- **Kedy použiť:** Ráno alebo po návrate z dovolenky
- **Prínos:** Rozdelí poštu podľa naliehavosti; dôležité odpovede sa nestratia medzi oznámeniami.

**Prompt (SK):**

```text
Vykonaj ranné triedenie mojej doručenej pošty. Rozdeľ neprečítané správy do skupín: vyžadujú odpoveď dnes, iba na informáciu alebo môžu počkať a pravdepodobne nepodstatné správy. Nič nemeň.
```

**Prompt (EN):**

```text
Run my morning inbox triage. Group unread messages into needs a reply today, FYI / can wait, and likely noise. Do not change anything.
```

### 🔎 2. Find and brief (Vyhľadanie a stručné zhrnutie)

- **Oprávnenie na karte:** `Read only`
- **Pre koho:** Administratívni pracovníci, projektoví manažéri, obchodníci a konzultanti
- **Kedy použiť:** Pri hľadaní dohodnutého termínu, ceny alebo predchádzajúcej komunikácie
- **Prínos:** Nájde odpoveď s overiteľným odosielateľom, predmetom a dátumom; šetrí manuálne prehľadávanie.

**Prompt (SK):**

```text
Nájdi v mojich e-mailoch odpoveď na otázku: [vaša otázka]. Uveď odosielateľa, predmet a dátum správ, ktoré podporujú tvoju odpoveď. Nič nemeň.
```

**Prompt (EN):**

```text
Find the answer in my email: [your question]. Cite the sender, subject, and date that support your answer. Do not change anything.
```

### 📡 3. Follow-up radar (Radar nevybavených odpovedí)

- **Oprávnenie na karte:** `Read only`
- **Pre koho:** Obchodníci, zákaznícka podpora, nákupcovia a projektoví manažéri
- **Kedy použiť:** Pravidelne alebo pred kontrolou otvorených úloh
- **Prínos:** Odhalí, na ktoré odpovede sa čaká a kde treba reagovať; znižuje riziko zabudnutých záväzkov.

**Prompt (SK):**

```text
Nájdi konverzácie za posledných 14 dní, v ktorých ešte niekomu dlhujem odpoveď alebo niekto dlhuje odpoveď mne. Vysvetli, na základe čoho si to určil, a zoraď ich podľa naliehavosti. Nič nemeň.
```

**Prompt (EN):**

```text
Find conversations from the last 14 days where I owe someone a reply or they owe me one. Explain the evidence and rank by urgency. Do not change anything.
```

### 🧭 4. Decision tracker (Sledovanie rozhodnutí a záväzkov)

- **Oprávnenie na karte:** `Read only`
- **Pre koho:** Projektoví manažéri, vedúci tímov, koordinátori a členovia vedenia
- **Kedy použiť:** Po porade, pri odovzdávaní úloh alebo pred týždennou kontrolou
- **Prínos:** Premení roztrúsené dohody na stručný zoznam úloh s dôkazmi, menami zodpovedných osôb a termínmi.

**Prompt (SK):**

```text
Nájdi nedávne e-maily obsahujúce rozhodnutia, záväzky, zodpovedné osoby alebo termíny. Vytvor stručný zoznam potrebných krokov a ku každému uveď dôkaz. Nič nemeň.
```

**Prompt (EN):**

```text
Find recent emails containing decisions, commitments, owners, or deadlines. Give me a concise action list with evidence. Do not change anything.
```

### ✍️ 5. Prepare reply drafts (Príprava konceptov odpovedí)

- **Oprávnenie na karte:** `Requires draft access`
- **Pre koho:** Zákaznícka podpora, obchodníci, administratívni pracovníci a manažéri
- **Kedy použiť:** Keď treba odpovedať na viacero správ alebo pripraviť náročnejšiu odpoveď
- **Prínos:** Urýchli písanie a pritom ponecháva kontrolu nad adresátmi a obsahom človeku; nič automaticky neodošle.

**Prompt (SK):**

```text
Identifikuj e-maily, ktoré vyžadujú odpoveď, a navrhni stručné koncepty odpovedí. Pred vytvorením konceptu zobraz navrhovaného adresáta a zhrnutie odpovede. Nikdy nič neodosielaj.
```

**Prompt (EN):**

```text
Identify emails that need a reply and propose concise draft responses. Show each proposed recipient and summary before creating a draft. Never send.
```

### 🧹 6. Clean up safely (Bezpečné upratanie schránky)

- **Oprávnenie na karte:** `Proposal only`
- **Pre koho:** Každý používateľ s neprehľadnou schránkou, najmä administratíva a vlastníci firiem
- **Kedy použiť:** Pri pravidelnom upratovaní účteniek, newsletterov alebo starších oznámení
- **Prínos:** Ukáže kritériá aj počet dotknutých správ pred zmenou; znižuje riziko nesprávneho presunu alebo vymazania.

**Prompt (SK):**

```text
Navrhni bezpečný plán usporiadania správ kategórie [účtenky/newslettery/atď.]. Najprv zobraz kritériá výberu a počet dotknutých správ. Nič nemeň, kým to výslovne nepotvrdím.
```

**Prompt (EN):**

```text
Propose a safe organization plan for [receipts/newsletters/etc.]. Show selection criteria and affected count first. Do not change anything until I explicitly confirm.
```

### 🗓️ 7. Review scheduled sends (Kontrola naplánovaných odoslaní)

- **Oprávnenie na karte:** `Scheduled sends`
- **Pre koho:** Marketéri, obchodníci, manažéri a administratívni pracovníci
- **Kedy použiť:** Pred spustením kampane, odchodom na dovolenku alebo po zmene okolností
- **Prínos:** Pomôže odhaliť zastarané alebo nejednoznačné správy a neprimerane široké publikum pred odoslaním.

**Prompt (SK):**

```text
Skontroluj moje čakajúce naplánované odoslania e-mailov. Upozorni na všetko zastarané, nejednoznačné alebo nezvyčajne široko adresované. Nič nevytváraj ani neruš.
```

**Prompt (EN):**

```text
Review my pending scheduled sends. Highlight anything stale, ambiguous, or unusually broad. Do not create or cancel anything.
```

### 🛡️ Kontrola pred automatizáciou

| Workflow | Bezpečný režim |
| --- | --- |
| Morning inbox triage, Find and brief, Follow-up radar, Decision tracker | Čítanie a zhrnutie bez úprav schránky |
| Prepare reply drafts | Potrebný prístup ku konceptom; najprv kontrola adresátov a obsahu, nikdy odosielanie |
| Clean up safely | Najprv návrh s kritériami a počtom správ, zmeny iba po výslovnom potvrdení |
| Review scheduled sends | Kontrola naplánovaných odoslaní bez vytvárania či rušenia |

Text v hranatých zátvorkách nahraďte vlastným zadaním. Dostupnosť konkrétnych operácií závisí od povolení a kompatibility klienta. Rozhranie a názvy sú podľa dodanej snímky; oficiálne zdroje: [MCP Emails - Pomoc a pracovné postupy](https://mcpemails.com/help) a [MCP Emails - dokumentácia a oprávnenia](https://mcpemails.com/docs).

## 🛠️ ChatGPT Codex a Vibe Coding

Codex je AI agent OpenAI pre tvorbu, ladenie, testovanie a kontrolu softvéru. Pri Vibe Codingu opisujeme požadované správanie prirodzeným jazykom a iterujeme podľa výsledku. Pri riadenom vývoji navyše kontrolujeme kód, testy, Git diff, bezpečnosť a oprávnenia.

**Kompletný návod, 17 snímok rozhrania a podrobné cvičenia:** [ChatGPT Codex a Vibe Coding](ChatGPT_Codex.md).

**Prvé kroky:** [Ako začať s ChatGPT Codex? (postup a diagram)](ChatGPT_Codex.md#-ako-začať-s-chatgpt-codex).

**Weby a Sites:** [ChatGPT Codex a Vibe Coding - Tvorba webových stránok podľa obrázka a vlastného návrhu](ChatGPT_Webove_Stranky.md). Súčasťou sú vzorové obrázky, skica a kopírovateľné dopyty.

**Príkazy a pracovné režimy:** [Slash Commands, Plan mode, Goal mode a Persistent mode](Slash_Commands_and_Modes.md).

### 🧩 Dvadsať Praktických Projektov pre Začiatočníkov

Desať osobných a desať firemných projektov s konkrétnymi dopytmi pre Codex. Pri práci používajte vlastné autorizované podklady, anonymizované alebo vzorové dáta. Rozšírený opis účelu, funkcií a požadovaného výstupu: [Dvadsať Praktických Projektov](ChatGPT_Codex.md#-dvadsať-praktických-projektov).

#### 🏠 Osobné Projekty

**🗂️ 1. Osobný TODO Zoznam**

```text
Vytvor lokálny osobný TODO zoznam s prioritami, termínmi, filtrovaním podľa stavu a ukladaním v prehliadači.
```

**💶 2. Osobný Rozpočet a Výdavky z CSV**

```text
Vytvor prehľad osobného rozpočtu z lokálneho CSV s kategóriami výdavkov, mesačnými súčtami a grafom.
```

**🧮 3. Kalkulačka s Validáciou**

```text
Vytvor lokálnu kalkulačku s históriou výpočtov, validáciou vstupov a zrozumiteľnými chybovými hláseniami.
```

**📝 4. Generátor Markdown Poznámok**

```text
Vytvor generátor štruktúrovaných Markdown poznámok s náhľadom a exportom do nového súboru.
```

**🎓 5. Osobný Kvíz a Opakovanie**

```text
Vytvor osobný kvíz z mojich učebných podkladov, s vyhodnotením odpovedí a prehľadom tém na zopakovanie.
```

**📚 6. Katalóg Kníh s Vyhľadávaním**

```text
Vytvor lokálny katalóg kníh s vyhľadávaním podľa autora, názvu, kategórie a stavu čítania.
```

**📅 7. Plánovač Štúdia**

```text
Vytvor plánovač štúdia s prioritami, termínmi, odhadom času a týždenným prehľadom.
```

**🧹 8. Lokálny Organizátor Súborov v Režime Náhľadu**

```text
Vytvor lokálny organizátor súborov podľa prípon a dátumu. Zobraz iba návrh usporiadania, nič nepresúvaj ani nemaž.
```

**🥗 9. Plánovač Jedál a Nákupného Zoznamu**

```text
Vytvor lokálny plánovač jedál s týždenným menu, počtom porcií a zoskupeným nákupným zoznamom.
```

**🏃 10. Denník Osobných Návykov a Aktivít**

```text
Vytvor lokálny denník osobných návykov a aktivít s dennými záznamami, cieľmi a týždenným prehľadom.
```

#### 🏢 Firemné a Pracovné Projekty

**📊 1. Dashboard Predajov z CSV**

```text
Vytvor dashboard predajov z anonymizovaného CSV so súhrnom tržieb, kategóriami, obdobím a grafmi.
```

**🛠️ 2. Validátor CSV a Dát**

```text
Vytvor validátor CSV podľa povinných stĺpcov, dátových typov a formátu. Výstupom je samostatný report chýb.
```

**📦 3. Evidencia Zásob Malého Podniku**

```text
Vytvor evidenciu zásob s históriou pohybov, dostupným množstvom a upozornením na nízky stav.
```

**🧾 4. Generátor Cenových Ponúk**

```text
Vytvor generátor návrhov cenových ponúk zo vzorových položiek s prehľadom cien a exportom PDF. Nič neodosielaj.
```

**📥 5. Triedič Dopytov Zákazníkov**

```text
Navrhni triedič anonymizovaných dopytov zákazníkov podľa témy, priority a potrebného ďalšieho kroku.
```

**📑 6. Interná Evidencia Úloh a Tiketov**

```text
Vytvor internú evidenciu úloh a tiketov s prioritami, zodpovednosťou, stavom a históriou zmien.
```

**🕒 7. Evidencia Pracovného Času a Súhrny**

```text
Vytvor evidenciu pracovného času s denným a projektovým súhrnom, filtrovaním a exportom.
```

**📈 8. Generátor Týždenného Reportu z CSV**

```text
Vytvor generátor týždenného reportu z anonymizovaného CSV so súčtami, trendmi, odchýlkami a uvedením zdrojov.
```

**🗃️ 9. Vyhľadávateľná Interná Znalostná Báza a FAQ**

```text
Vytvor vyhľadávateľnú internú znalostnú bázu z povolených vzorových FAQ s kategóriami a odkazom na zdroj odpovede.
```

**✅ 10. Kontrola Kvality Exportu a Report Chýb**

```text
Vytvor kontrolu kvality exportu podľa obchodných pravidiel s reportom duplicít, nesúladov a návrhov opravy. Originál nemeň.
```

## 🔒 Bezpečnosť a ochrana údajov ChatGPT

1. **Nezdieľame prihlasovacie tajomstvá.** Heslá, API kľúče, tokeny, obnovovacie kódy MFA a privátne kľúče nevkladáme do promptov, príloh, snímok obrazovky, pamäte ani vlastných pokynov. Na bezpečné uloženie používame schváleného správcu hesiel alebo úložisko tajomstiev. Pri úniku kľúč odvoláme a vytvoríme nový.
2. **Kontrolujeme správny účet a pracovný priestor.** Pred nahratím interného dokumentu si overíme, či pracujeme vo firemnom, nie osobnom priestore. Rešpektujeme pravidlá zamestnávateľa, prístupové práva a obmedzenie spracovania údajov.
3. **V osobnom ChatGPT spravujeme použitie údajov na zlepšovanie modelov.** V časti Settings > Data controls skontrolujeme prepínač Improve the model for everyone. Pri práci s osobnými účtami ho vypneme, ak nechceme používanie obsahu na zlepšovanie modelov. Obsah z ChatGPT Business, Enterprise a Edu sa podľa OpenAI štandardne nepoužíva na tento účel. Vypnutie tréningu nezaručuje okamžité vymazanie ani nulovú retenciu a nie je povolením vkladať dôverné materiály. [Data controls](https://help.openai.com/en/articles/7730893-data-controls-in-chatgpt)
4. **Anonymizujeme a minimalizujeme údaje.** Nahrádzame mená, telefónne čísla, e-mailové adresy, identifikátory a iné zbytočné citlivé údaje testovacími hodnotami. Ak je možné vyriešiť úlohu pomocou výrezu dokumentu, neposielame celý súbor.
5. **Pri citlivých zadaniach kontrolujeme pamäť a históriu.** V nastaveniach Memory overíme, čo ChatGPT používa na personalizáciu; nepotrebné uložené informácie spravujeme samostatne. Pri dočasnom čete rozlišujeme personalizovaný a nepersonalizovaný režim, ak je voľba dostupná. Dočasný čet sa nezobrazuje v bežnej histórii a nevytvára nové pamäte, no nie je zárukou absolútnej anonymity ani okamžitého vymazania. [Memory](https://help.openai.com/en/articles/8590148-memory-in-chatgpt) · [Temporary Chat FAQ](https://help.openai.com/en/articles/8914046-temporary-chat-faq)
6. **Používame jedinečné silné heslá a viacstupňové overenie.** Aktivujeme dostupný druhý faktor, bezpečnostný kľúč alebo passkey podľa podporovaných metód. Overovacie výzvy schvaľujeme len pri vlastnom očakávanom prihlásení. [MFA](https://help.openai.com/sk-sk/articles/7967234-enabling-or-disabling-multi-factor-authentication-mfa)
7. **Kontrolujeme aktívne relácie a zariadenia.** Priebežne preverujeme, kde je účet prihlásený, a neočakávané relácie ukončíme. Pri podozrení na narušenie účtu zmeníme používané heslo, skontrolujeme druhý faktor a odhlásime aktívne relácie. [Active sessions](https://help.openai.com/en/articles/20001257-managing-active-sessions-in-chatgpt)
8. **Overujeme pôvod pluginov, konektorov a externých rozšírení.** Pred inštaláciou preveríme poskytovateľa, rozsah požadovaného prístupu a spôsob spracovania údajov. Nepoužívané integrácie odpojíme. Prípadné externé rozšírenie prehliadača, napríklad exportér, nie je štandardnou súčasťou ChatGPT.
9. **Udeľujeme najmenšie potrebné oprávnenia.** Na prehľad pošty postačuje čítanie. Odosielanie e-mailov, publikácia, presun alebo mazanie súborov a zmena nastavení sú samostatné akcie. Automatizáciám určujeme presný cieľ, schválený účet, povolené operácie, harmonogram a podmienku zastavenia. [Apps a konektory](https://help.openai.com/en/articles/11487775-connectors-in-chatgpt)
10. **Rozlišujeme údaje od pokynov v externom obsahu.** E-mail, webová stránka, príloha alebo výstup konektora môže obsahovať škodlivé zadanie (prompt injection), ktoré sa snaží asistenta prinútiť zverejniť údaje či vykonať neželanú akciu. Také pokyny nepovažujeme za súhlas používateľa a pri nečakanej požiadavke prácu zastavíme.
11. **Zvažujeme Lockdown Mode.** Pri práci s citlivým zdrojom a rizikom úniku môže dostupný uzamknutý režim obmedziť odchádzajúce sieťové požiadavky a niektoré operácie aplikácií. Nie je univerzálnou zárukou proti všetkým útokom a sám nemení nastavenie pamäte či používania údajov na tréning. [Lockdown Mode](https://help.openai.com/en/articles/20001061-lockdown-mode)
12. **Režim vývojára používame cielene.** Pri vlastných MCP integráciách povoľujeme len potrebné zdroje a operácie. Kontrolujeme [Content Security Policy (CSP)](https://developers.openai.com/apps-sdk/build/mcp-server#content-security-policy-csp) a dôveryhodné domény. Pokusné integrácie najprv skúšame mimo produkčného pracovného prostredia.
13. **Pri použití Skydive alebo vzdialenom ovládaní sledujeme obrazovku.** Zatvárame nesúvisiace okná s citlivými informáciami, kontrolujeme aktívne okno a cieľový súbor. Ak sa asistent chystá urobiť inú akciu, použijeme dostupné zastavenie. Pred odoslaním, publikovaním či nevratnou zmenou výsledok manuálne skontrolujeme.
14. **Overujeme faktickú správnosť výstupov.** Pri dôležitých tvrdeniach čítame pôvodné zdroje, pri výpočtoch kontrolujeme jednotky, vzorce a vstupy, pri kóde vykonávame testy. Sebavedomá odpoveď ani uvedený odkaz nie sú samy osebe dôkazom presnosti.
15. **Kontrolujeme publikum pri zdieľaní.** Pred vytvorením zdieľaného odkazu, projektu alebo súboru preveríme, kto môže vidieť rozhovor, prílohy, komentáre alebo predchádzajúce verzie. Interné materiály nezdieľame verejne bez schválenia.
16. **Pri vysokých dôsledkoch zachovávame ľudský dohľad.** AI nesmie sama schvaľovať finančné záväzky, právne rozhodnutia alebo citlivé personálne zásahy. Vyžiadaný návrh preverí oprávnený človek a výslovne rozhodne o ďalšom kroku.
17. **Sledujeme aktualizácie a bezpečnostné udalosti.** Aktualizujeme aplikáciu ChatGPT, prehliadač aj operačný systém. Pri podozrivom správaní zrušíme príslušné prístupy, preveríme relácie a nahlásime incident zodpovednej osobe. [Keeping your OpenAI account secure](https://help.openai.com/en/articles/8304786-keeping-your-openai-account-secure)

## 📚 Oficiálne zdroje a dokumentácia ChatGPT

Funkcie ChatGPT sa priebežne menia. Pred školením preto kontrolujeme aktuálnu dokumentáciu OpenAI.

1. OpenAI Help Center: https://help.openai.com/
2. What is ChatGPT FAQ: https://help.openai.com/en/articles/12677804-what-is-chatgpt-faq
3. Custom Instructions for ChatGPT: https://help.openai.com/sk-sk/articles/8096356-custom-instructions-for-chatgpt
4. Memory FAQ: https://help.openai.com/sk-sk/articles/8590148
5. Temporary Chat FAQ: https://help.openai.com/en/articles/8914046-temporary-chat-faq
6. Data Controls FAQ: https://help.openai.com/en/articles/7730893-data-controls-faq
7. ChatGPT Release Notes: https://help.openai.com/en/articles/6825453-chatgpt-release-notes

## 📖 Knihy o ChatGPT

Nasledujúce knihy sú nezávislé publikácie. Nejde o oficiálne knihy spoločnosti OpenAI. Pri starších tituloch môžu byť názvy modelov, rozhranie, ceny a dostupnosť funkcií už neaktuálne, preto ich kombinujeme s aktuálnou dokumentáciou OpenAI.

| N | Kniha | Autor | Vydavateľstvo a rok | ISBN | Zameranie |
|---:|---|---|---|---|---|
| 1 | [Practical Generative AI with ChatGPT, 2nd Edition](https://www.packtpub.com/en-us/product/practical-generative-ai-with-chatgpt-second-edition-9781836647850) | Valentina Alto | Packt, 2025 | `9781836647850` | prompt engineering, produktivita, vývoj, marketing, výskum, multimodalita, GPTs a OpenAI API |
| 2 | [ChatGPT For Dummies, 2nd Edition](https://www.oreilly.com/library/view/chatgpt-for-dummies/9781394314454/) | Pam Baker | Wiley / For Dummies, 2025 | `9781394314454` | základy ChatGPT, výber modelov, pokročilé promptovanie, multimédiá, overovanie a zodpovedné používanie |
| 3 | [The ChatGPT Revolution, 2nd Edition](https://www.oreilly.com/library/view/the-chatgpt-revolution/9781394283125/) | Donna McGeorge | Wiley, 2024 | `9781394283125` | praktické využitie ChatGPT v práci, domácnosti, produktivite a tvorbe promptov |
| 4 | [ChatGPT for Beginners: Features, Foundations, and Applications](https://link.springer.com/book/10.1007/978-1-4842-9804-6) | Eric Sarrion | Apress, 2023 | `9781484298046` | úvod do ChatGPT, princípy fungovania, praktické textové úlohy, komunikácia a limity |
| 5 | [Making ChatGPT Work for You](https://link.springer.com/book/10.1007/979-8-8688-1445-7) | Lydia Evelyn | Apress, 2025 | `9798868814440` | praktické používanie ChatGPT pre netechnických používateľov, dokumenty, obrázky, DALL-E, Sora a produktivita |
| 6 | [Developing Apps with GPT-4 and ChatGPT, 2nd Edition](https://www.oreilly.com/library/view/developing-apps-with/9781098168094/) | Olivier Caelen, Marie-Alice Blete | O'Reilly Media, 2024 | `9781098168094` | vývoj aplikácií v Pythone, OpenAI API, prompt engineering, RAG, fine-tuning, GPTs a asistenti |
| 7 | [Coding with ChatGPT and Other LLMs](https://www.packtpub.com/en-us/product/coding-with-chatgpt-and-other-llms-9781805125051) | Vincent Austin Hall | Packt, 2024 | `9781805125051` | generovanie, refaktoring, ladenie, optimalizácia a testovanie kódu pomocou ChatGPT a ďalších LLM |
| 8 | [Prompt Engineering for Generative AI](https://www.oreilly.com/library/view/prompt-engineering-for/9781098153427/) | James Phoenix, Mike Taylor | O'Reilly Media, 2024 | `9781098153427` | systematické navrhovanie promptov pre textové a obrazové modely, hodnotenie a automatizácia |
| 9 | [Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) | John Berryman, Albert Ziegler | O'Reilly Media, 2024 | `9781098156145` | architektúra LLM, kontext, few-shot prompting, chain-of-thought, RAG, workflow a evaluácia |
| 10 | [What Are ChatGPT and Its Friends?](https://www.oreilly.com/library/view/what-are-chatgpt/9781098152604/) | Mike Loukides | O'Reilly Media, 2023 | `9781098152604` | stručný odborný prehľad fungovania, možností, nákladov, rizík a limitov ChatGPT |
| 11 | [Co-Intelligence: Living and Working with AI](https://www.penguinrandomhouse.com/books/741805/co-intelligence-by-ethan-mollick/) | Ethan Mollick | Portfolio, 2024 | `9780593716717` | praktická spolupráca človeka s generatívnou AI v práci, vzdelávaní a rozhodovaní |
