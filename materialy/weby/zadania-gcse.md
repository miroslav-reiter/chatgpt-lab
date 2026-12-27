# 🧩 Praktické zadania GCSE: Tvorba webových stránok

Všetky materiály sú originálne vzorové návrhy s testovacími údajmi. Nepublikujte výsledky bez výslovného schválenia. Stiahnite si podklady a priložte ich k vybranému dopytu.

## 1. Osobné portfólio podľa obrázka

[Referenčný obrázok](referencia-portfolio.png) · [Texty](podklady-webu.md) · [Katalóg projektov](katalog-projektov.json)

```text
G - Goal: Vytvor v Sites prezentačný web pre osobné odborné portfólio, aby potenciálny klient rýchlo našiel projekty a kontakt. Hlavná akcia je otvorenie detailu projektu alebo kontaktného odkazu.

C - Context: Používatelia budú najčastejšie na mobilnom telefóne a notebooku. Web má byť v slovenčine, prehľadný, s čitateľným textom a bez prihlasovania. V prvej verzii nepoužívaj databázu ani externé analytické služby.

S - Source: Použi priložený vlastný obrázok ako vizuálnu referenciu. Zachovaj z neho hierarchiu, kompozíciu, farby a rozmiestnenie; nepreberaj text alebo značky, ktoré som neschválil. Texty a projekty čerpaj len z dodaných podkladov; chýbajúce označ ako vzorové.

E - Expectation: Vytvor navigáciu, hlavnú úvodnú sekciu, prehľad projektov, stručný profesijný profil a kontakt. Každý odkaz nech vedie na správny cieľ. Over dve mobilné šírky a desktop, navigáciu klávesnicou, alternatívne texty obrázkov a zrozumiteľný prázdny stav. Ulož verziu bez nasadenia a uveď otvorené otázky; nič nezdieľaj ani nepublikuj bez môjho súhlasu.
```

**Kontrola:** Overte pravdivé odkazy zo vstupov, správne poradie sekcií, mobil, kontakt bez odoslania a prístupnosť. Výsledkom je nepublikovaný funkčný náhľad.

## 2. Firemná služba podľa vlastného návrhu

[Referenčný obrázok](referencia-firemna-sluzba.png) · [Skica](skica-webu.png) · [Texty a FAQ](podklady-webu.md)

```text
G - Goal: Navrhni web pre testovaciu servisnú spoločnosť, ktorý predstaví rozsah troch služieb a návštevníka privedie k schválenému kontaktnému odkazu.

C - Context: Web bude určený pre dospelých záujemcov o službu, ktorí stránku často otvárajú na mobile. Použi prehľadný moderný dizajn, slovenský jazyk a jednu hlavnú výzvu na kontakt. Nepoužívaj marketingové tvrdenia, ktoré nemám podložené.

S - Source: Vychádzaj z mojej vlastnej papierovej skice. Použi iba schválené texty, fotografie a dodanú paletu; chýbajúce údaje nahraď jasne označenými testovacími položkami.

E - Expectation: Vytvor navigáciu, úvod, tri služby, krátke FAQ a kontaktnú sekciu s funkčným odkazom. Nepoužívaj formulár ani databázu v tejto fáze. Over mobilné rozloženie, prístupnosť klávesnicou a zhodu obsahu s podkladmi. Ulož návrh na kontrolu, nepublikuj ani neodosielaj žiadne dopyty.
```

**Kontrola:** Porovnajte vizuálnu hierarchiu a CTA s referenciou a skontrolujte FAQ, navigáciu, mobilný vzhľad a testovací kontakt. Nevytvárajte zber údajov ani reálne objednávky.

## 3. Lokálny katalóg projektov s filtrom

[Skica PNG](skica-webu.png) · [Skica SVG](skica-webu.svg) · [Testovacie dáta](katalog-projektov.json)

```text
G - Goal: Vytvor lokálnu webovú aplikáciu na prezeranie vlastných pracovných alebo študijných projektov, aby som mohol filtrovať záznamy podľa kategórie a nájsť odkazy na podklady.

C - Context: Pracuj iba v samostatnom testovacom priečinku. Použi čisté HTML, CSS a JavaScript bez servera, databázy, externého CDN a bez prihlasovania. Používateľ má aplikáciu otvoriť v prehliadači na počítači aj na mobile.

S - Source: Použi priloženú skicu alebo vlastný screenshot ako vizuálnu referenciu. Použi presne štyri záznamy z priloženého katalog-projektov.json. Zachovaj ID, názvy, popisy, kategórie a schválené odkazy; nevytváraj náhradné záznamy.

E - Expectation: Priprav súbory index.html, styles.css a app.js, stručné README s návodom na otvorenie. Zobraz názov, popis, kategóriu a bezpečný odkaz pri každom projekte. Katalóg musí fungovať po otvorení index.html v desktopovom prehliadači aj bez servera. Pri tvorbe načítaj priložený JSON a jeho dáta vlož do app.js; za behu nepoužívaj fetch ani import JSON. Pridaj filtrovanie a zrozumiteľný prázdny stav, keď žiadny projekt nevyhovuje. Over: 4 karty po otvorení, 2 po výbere Webový dizajn (projekt-001 a projekt-003), 4 po zrušení filtra. Over aj mobilné rozloženie, klávesnicu a funkčné odkazy. Vypíš zmenené súbory a výsledky kontrol; nedotýkaj sa iných projektov a nič nepublikuj.
```

**Kontrola:** Odovzdajte lokálne súbory a návod na spustenie. Overte všetky štyri záznamy, filtrovanie, prázdny stav, zrušenie filtra, funkčné odkazy, klávesnicu a mobilné zobrazenie. Nezverejňujte projekt.
