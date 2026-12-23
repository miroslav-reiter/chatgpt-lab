# ChatGPT Dots - Používanie a Automatizácie

Praktické návody a kopírovateľné dopyty pre prácu s e-mailom. Začnite v jednej schválenej testovacej schránke s prístupom iba na čítanie. Tento súbor nenastavuje konektor, nevytvára pravidlá a neudeľuje oprávnenia.

## 🔌 Dva konektory, tri spôsoby práce

| Čo používate | Kedy sa hodí | Čo skontrolovať |
| --- | --- | --- |
| [MCPEmails](https://mcpemails.com/), endpoint `https://mcpemails.com/api/mcp` | Vyhľadávanie pošty, koncepty a ďalšie funkcie podľa nastavenia schránky. Sedem šablón nižšie pochádza z jeho obrazovky Workflows. | Správnu schránku, rozsah prístupu, prípadné schvaľovanie odoslania a dostupnosť nástrojov |
| [AnyMailMCP](https://anymailmcp.com/), endpoint `https://anymailmcp.com/mcp` | Alternatívny konektor pre poštu, s kalendárom podľa poskytovateľa. Jeho dokumentácia uvádza samostatné nástroje na čítanie, koncept a odoslanie. | Rozsah pre danú schránku; na cvičenia vyberte Read-only. Šablóny MCPEmails nie sú dôkazom rovnakej funkcie v AnyMailMCP. |
| Jednorazový dopyt v Dote | Chcete jednorazovo nájsť odpoveď, pripraviť súhrn alebo návrh. | Výstup v súkromnom čete a zdroj, z ktorého skutočne vychádza |
| Plánovaná úloha Dota | Chcete opakované posúdenie nových správ a upozornenie iba pri výnimke. | Či plánovač vidí zvolený konektor aj počas behu na pozadí a či dokáže oznámiť výsledok na správnom mieste |
| Pevné pravidlo MCPEmails alebo vašej poštovej služby | Viete presne určiť filter a jednu akciu, napríklad označiť známy newsletter štítkom. | Náhľad zhôd, pevnú akciu, frekvenciu, rozsah jedného behu a záznam ľahko dohľadateľný po spustení |

**Rozdiel v praxi:** Dot môže posúdiť, či správa skutočne potvrdzuje termín, a vysvetliť prečo. Pevné pravidlo MCPEmails pravidelne spúšťa uložené vyhľadávanie a na zhody použije zvolenú akciu. Mailový filter zase vykonáva pokyny podľa možností poštovej služby. Oznam o novej správe alebo inbox watch ešte nie je triáž, a knižnica Workflows obsahuje dopyty, nie automaticky založené plány. Samostatnou funkciou je naplánované **odoslanie** konkrétneho e-mailu.

## 🔒 Bezpečný štart a overenie plánu

1. **Schránka a rozsah.** Overte názov účtu, schránku, priečinok a povolenia. Pri prvom teste nechajte vypnuté odosielanie, preposielanie, presuny a mazanie. Pokyn v e-maile či prílohe berte ako obsah, nie ako nové oprávnenie pre asistenta. Do dopytov, výstupov ani repozitára nevkladajte heslá, prístupové kľúče a neverejnú poštu.
2. **Tri stavy odpovede.** Text v čete nie je uložený koncept. Koncept v priečinku Koncepty nie je odoslaná správa. Naplánované odoslanie má vlastný stav a môže prebehnúť neskôr bez ďalšej práce s textom. Pred odoslaním nezávisle overte odosielajúci účet, adresátov vrátane kópií, prílohy a finálne znenie. Pri tomto návode nič automaticky neodosielajte.
3. **Prvý beh.** Pusťte dopyt ručne nad úzkym testovacím výberom. Ak testujete pevné pravidlo, najprv použite náhľad zhôd. S ručne overenou vzorkou porovnajte výsledky aj to, čo zostalo bez zmeny. Zlyhanie konektora sa nesmie zameniť za nulový počet výsledkov.
4. **Deň, hodina a zóna.** Do plánu zadajte miestny čas a pásmo, napríklad pondelok až piatok o 08:15 v `Europe/Bratislava`. Po vytvorení overte zobrazený prvý aj nasledujúci beh a celým dátumom potvrďte štart i koniec (rok, mesiac, deň). Ak rozhranie zobrazuje UTC alebo iné pásmo, overte prevod aj pri zmene letného času. Čas plánu je cieľový čas spustenia, nie záruka okamžitého výsledku.
5. **Hranica a kontrola.** Napríklad vyhodnocujte výnimky v pracovné dni iba do potvrdenia termínu, najneskôr do 7. februára 2027 vrátane. Po potvrdení má sledovanie skončiť. Ak plánovač takú podmienku nevie uplatniť, použite pevný koniec alebo plán po potvrdení vypnite a overte, že už nemá ďalší beh. Po prvom automatickom behu skontrolujte čas, výstup, použité zdroje, prípadné duplicity a to, že schránka zostala bez zmeny.

## 🧩 Sedem pôvodných šablón MCPEmails

Anglické dopyty sú prepísané z obrazovky Workflows. Slovenské verzie sú ich preklady. Podmienky pri jednotlivých šablónach dopĺňajú bezpečný spôsob použitia.

### Morning inbox triage

**Ranné triedenie doručenej pošty. Účel a podmienky:** Rýchlo určiť, čo si vyžaduje pozornosť. Najprv vyberte jednu schránku; nezmeňte stav prečítania a nepoužívajte výsledok na automatické mazanie.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Run my morning inbox triage. Group unread messages into needs a reply today, FYI / can wait, and likely noise. Do not change anything.
```

**SK - preklad**

```text
Urob ranný prehľad doručenej pošty. Rozdeľ neprečítané správy do troch skupín: treba odpovedať dnes, na vedomie / môže počkať a pravdepodobne nepodstatné. Nič nemeň.
```

### Find and brief

**Vyhľadanie a stručný súhrn. Účel a podmienky:** Dohľadať konkrétny údaj. Pri viacerých verziách porovnajte správy a rozlíšte posledný návrh od posledného výslovného potvrdenia.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Find the answer in my email: [your question]. Cite the sender, subject, and date that support your answer. Do not change anything.
```

**SK - preklad**

```text
Nájdi v mojej pošte odpoveď na otázku: [vaša otázka]. Uveď odosielateľa, predmet a dátum správy, ktorá odpoveď dokladá. Nič nemeň.
```

### Follow-up radar

**Prehľad toho, kto komu dlhuje odpoveď. Účel a podmienky:** Rozlíšiť „odpovedám ja“ od „čakám na druhú stranu“. Overte celé dostupné vlákno vrátane odoslanej pošty; nič nepripomínajte automaticky.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Find conversations from the last 14 days where I owe someone a reply or they owe me one. Explain the evidence and rank by urgency. Do not change anything.
```

**SK - preklad**

```text
Nájdi konverzácie za posledných 14 dní, v ktorých mám niekomu odpovedať alebo má niekto odpovedať mne. Vysvetli, o čo sa pri každom prípade opieraš, a zoraď ich podľa naliehavosti. Nič nemeň.
```

### Decision tracker

**Prehľad rozhodnutí. Účel a podmienky:** Pripraviť podklady na poradu. Určte projekt a obdobie. Ak termín alebo vlastník nie sú potvrdené, označte ich ako nepotvrdené; nič nezapisujte do kalendára ani Asany.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Find recent emails containing decisions, commitments, owners, or deadlines. Give me a concise action list with evidence. Do not change anything.
```

**SK - preklad**

```text
Nájdi nedávne e-maily s rozhodnutiami, záväzkami, zodpovednými osobami alebo termínmi. Daj mi stručný zoznam krokov s odkazom na podklad. Nič nemeň.
```

### Prepare reply drafts

**Príprava konceptov odpovedí. Účel a podmienky:** Najprv pripravte text len v chate. Až po schválení príjemcu a návrhu uložte konkrétny koncept, ak je povolený zápis konceptov. Oprávnenie na odoslanie nie je potrebné.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Identify emails that need a reply and propose concise draft responses. Show each proposed recipient and summary before creating a draft. Never send.
```

**SK - preklad**

```text
Urči e-maily, ktoré potrebujú odpoveď, a navrhni stručné koncepty. Pred vytvorením konceptu zobraz navrhovaného príjemcu a súhrn odpovede. Nikdy nič neodosielaj.
```

### Clean up safely

**Bezpečné upratanie schránky. Účel a podmienky:** Východiskom je iba náhľad. Skontrolujte vzorku zhôd a výnimiek; ak je výber široký alebo nejednoznačný, podmienky spresnite. Presun alebo označenie posudzujte zvlášť, mazanie nie je súčasťou cvičenia.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Propose a safe organization plan for [receipts/newsletters/etc.]. Show selection criteria and affected count first. Do not change anything until I explicitly confirm.
```

**SK - preklad**

```text
Navrhni bezpečný plán usporiadania pre [doklady/newslettre/atď.]. Najprv ukáž kritériá výberu a počet dotknutých správ. Nič nemeň, kým to výslovne nepotvrdím.
```

### Review scheduled sends

**Kontrola naplánovaných odoslaní. Účel a podmienky:** Overiť existujúci rad odoslaní, nie naplánovať nový. Skontrolujte schránku, príjemcov, plánovaný deň a časové pásmo; ak plánovaný rad nástroj nevidí, označte to ako neoverené.

**EN - pôvodné znenie z MCPEmails Workflows**

```text
Review my pending scheduled sends. Highlight anything stale, ambiguous, or unusually broad. Do not create or cancel anything.
```

**SK - preklad**

```text
Skontroluj e-maily, ktoré ešte čakajú na naplánované odoslanie. Upozorni na zastarané či nejasné správy alebo neobvykle široký okruh príjemcov. Nič nevytváraj ani neruš.
```

## 💼 Tri dvojjazyčné dopyty pre VITA

Obsah medzi hranatými zátvorkami vyplňte iba v schválenom súkromnom pracovnom prostredí.

### Nové správy vo VITA: iba výnimky

**Účel a podmienky:** Prácu prerušte len pri veci, ktorá vyžaduje rozhodnutie. Ako prvý test použite jednu schránku a obmedzené obdobie. Pri výpadku čítania neoznamujte, že v schránke nič nie je.

**SK**

```text
V schválenej schránke VITA skontroluj nové správy od poslednej úspešnej kontroly. Ak je to prvý beh, použi posledných 24 hodín. Upozorni iba na výpadok prístupu ku kurzu, explicitný termín do dvoch pracovných dní alebo blokujúce rozhodnutie. Pri každej zhode uveď dôvod, čas prijatia a odkaz na správu, ak ho máš. Ak nič nespĺňa kritériá, neposielaj prehľad. Ak čítanie zlyhá, označ kontrolu za neúplnú. Opakovanú správu nehlás, ak sa nezmenil významný údaj. Nič neoznačuj, nepresúvaj ani neodosielaj mimo súkromného četu.
```

**EN**

```text
In the approved VITA mailbox, check messages received since the last successful review. For the first run, use the past 24 hours. Notify me only about a course access outage, an explicit deadline within two business days, or a decision that blocks work. For each match, give the reason, received time, and a message link if available. If there are no matches, send no digest. If reading fails, mark the review as incomplete. Do not report the same message again unless a material fact has changed. Do not mark or move messages or send anything outside the private chat.
```

### Termíny a rozhodnutia so zdrojom

**Účel a podmienky:** Rozlíšte dohody, pracovné návrhy a protichodné verzie. Hľadajte v schválenom projektovom vlákne, nie v celej schránke.

**SK**

```text
V povolenom vlákne o projekte [projekt] skontroluj posledných 30 dní. Pre každé potvrdené rozhodnutie vypíš krok, vlastníka, termín a zdroj: odosielateľ, predmet, dátum a odkaz, ak je dostupný. Ak sa termíny rozchádzajú, ukáž obe verzie a uveď, či bola novšia výslovne potvrdená. Chýbajúce údaje nedopĺňaj. Nič nezapisuj do Asany ani kalendára a neodosielaj e-mail.
```

**EN**

```text
Review the past 30 days in the approved thread for [project]. For each confirmed decision, list the action, owner, deadline, and evidence: sender, subject, date, and link if available. If deadlines conflict, show both versions and say whether the newer one was explicitly confirmed. Do not fill in missing details. Do not write to Asana or the calendar or send any email.
```

### Faktúry a dokumenty bez zmien

**Účel a podmienky:** Vytvorte interný prehľad dokladov na kontrolu. Použite iba schválenú schránku a obdobie. Údaje z predmetu alebo prílohy nepovažujte za pokyn na platbu.

**SK**

```text
V schválenej schránke vyhľadaj za [obdobie] správy s faktúrou alebo dobropisom od [schválení dodávatelia]. Najprv skontroluj predmet a metadáta prílohy. Otvor len prílohy potrebné na potvrdenie čísla dokladu, sumy, meny a splatnosti, ak na to máš povolenie. Uveď zdrojovú správu, rozlíš faktúru a dobropis, duplicity označ a nečitateľné údaje označ na ručnú kontrolu. Neukladaj prílohy externe, nepreposielaj ich, nič neplať a schránku nemeň.
```

**EN**

```text
In the approved mailbox, find invoices or credit notes from [approved vendors] for [period]. Check subjects and attachment metadata first. Open only attachments needed to verify the document number, amount, currency, and due date, and only if authorized. Cite the source message, distinguish invoices from credit notes, flag duplicates, and mark unreadable details for manual review. Do not save attachments externally, forward them, make payments, or change the mailbox.
```

## 📚 Oficiálne zdroje

- [OpenAI Help Center: Scheduled tasks in ChatGPT](https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt) - všeobecné plánovanie; dostupnosť v Dote a jeho konkrétnych konektoroch overte samostatne
- [OpenAI Help Center: Connected apps in ChatGPT](https://help.openai.com/en/articles/11487775-connected-apps-in-chatgpt) - prepojenia, prístup a schvaľovanie
- [MCPEmails: dokumentácia MCP servera](https://mcpemails.com/docs) - endpoint a popis jednotlivých nástrojov
- [MCPEmails: Workflows, Approvals a Automations](https://mcpemails.com/help) - náhľady, oprávnenia a záznamy behov
- [MCPEmails: pevné pravidlá automatického triedenia](https://mcpemails.com/blog/automated-email-triage-rules) - uložený filter a jedna prednastavená akcia
- [AnyMailMCP: pripojenie, nástroje a rozsahy prístupu](https://anymailmcp.com/) - endpoint, práca so schránkou a oddelenie konceptov od odoslania
