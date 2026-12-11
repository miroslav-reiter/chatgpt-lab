---
name: notebook-lab-wordpress
description: Vytvára, testuje a odovzdáva lokálny prezentačný web alebo katalóg vo WordPresse podľa vzoru Notebook Lab. Použi pri zadaní na WordPress katalóg produktov bez nákupného procesu, prípadne keď treba existujúce demo preniesť na iný počítač. Nepouži ako postup pre e-shop ani na nasadenie na produkciu.
---

# Notebook Lab: lokálny katalóg vo WordPresse

## Zo zadania sprav testovateľný plán

Použi 5W + 1H a doplň rozhodnutia, ktoré ovplyvňujú prvú verziu. Neopakuj otázky, ktoré už zadanie zodpovedalo.

| Otázka | Rozhodnutie pre Notebook Lab |
|---|---|
| Who / For whom | Zákazník porovnáva notebooky. Správca mení modely v administrácii. |
| What | Slovenský prezentačný web: úvod, katalóg, detail modelu a kontakt. |
| Why / Which effect | Používateľ zúži ponuku podľa rozpočtu a parametrov a vie poslať dopyt. V deme sa tento krok iba simuluje. |
| When | Najprv funkčný katalóg, potom kontrola a prenosný export. |
| Where | Lokálny WordPress Playground, bez verejnej domény. |
| How / Which | WordPress, samostatná téma pre vzhľad a plugin pre dátový model katalógu. Pre jednoduchší web bez katalógu použi bežné stránky a bloky. |
| Whose / What if | Obsah spravuje majiteľ. Prázdny výsledok ponúkne reset filtrov. Ak sa demo otvára na inom počítači, importuj export do jeho prehliadača. |

Keď používateľ chce iba zadanie, vráť prompt alebo špecifikáciu, nie vytvorený web. Keď chce web vytvoriť, pokračuj implementáciou a overením, nie ďalším plánom na schválenie. Pred zásahom do existujúcej inštalácie over prostredie. Verejné nasadenie, DNS, analytika a odosielanie správ nie sú súčasťou lokálneho dema.

## Postav a naplň katalóg

1. **Oddeľ vzhľad od dát.** Pre Notebook Lab ulož modely ako vlastný typ obsahu v plugine, použiteľný aj po výmene témy. Kategórie spravuj ako taxonómiu. Cenu, RAM a SSD ukladaj ako čísla v jednotných jednotkách, nie ako formátovaný text. Menu, texty a vizuály ponechaj upraviteľné vo WordPresse.
2. **Pridaj fiktívne dáta.** Deväť modelov je vzor pre demo, nie povinný počet pre iné projekty. Použi tri kategórie, jedinečné názvy, ceny a parametre. Obrázky majú byť lokálne, s vecným ALT textom; nepripájaj skutočné kontakty, zákaznícke dáta ani produkčné kľúče. Ak používaš opakovateľný import, pri druhom spustení nesmie vytvoriť duplicity.
3. **Vytvor cestu návštevníka.** Úvod odkazuje na katalóg. Katalóg má vyhľadávanie, kategórie, maximálnu cenu, minimálnu RAM, zoradenie podľa ceny, počet výsledkov a reset. Kombinuj aktívne filtre logickým AND. Zoraďuj číselne. Detail zobrazuje cenu a parametre a odkazuje na dopyt s predvoleným modelom.
4. **Jasne označ demo formulár.** Over povinné polia a e-mail aj na serveri, použi ochranu formulára a bezpečne zobrazuj vstupy. Dopyt môže zobraziť testovacie potvrdenie, ale v deme sa neodosiela ani neukladá. Nepouži text „dopyt odoslaný“, ak iba simuluješ odoslanie.
5. **Nevytváraj nákupný proces.** Žiadny košík, pokladňa, platby, registrácia ani WooCommerce. Cena je orientačný údaj. CTA vedie na detail alebo dopyt, nie na kúpu.

## Skontroluj výsledok cez rozhranie

| Scenár | Čo musíš pozorovať |
|---|---|
| Prvé otvorenie | Úvod, navigácia, katalóg aj detail sa načítajú. Vzor má 9 modelov, funkčné obrázky a prepojenia. |
| Kategória a vyhľadávanie | Výsledky vyhovujú zvoleným kritériám; počítadlo sa zhoduje so zoznamom. |
| Kombinované filtre | Pre dáta z pôvodného Notebook Labu má rozpočet do 800 € a RAM od 16 GB vrátiť 4 modely; zostupne 799, 749, 729 a 649 €. Pri nových dátach vypočítaj očakávania nezávisle od rozhrania. |
| Žiadna zhoda a reset | Prázdny stav vysvetlí situáciu, reset obnoví celý pôvodný zoznam. |
| Detail a dopyt | Z detailu sa prenesie správny model. Neplatný e-mail a prázdna správa neprejdú ani na serveri. Platné údaje vyvolajú iba simulované potvrdenie. |
| Mobil a klávesnica | Pri šírke okolo 390 px nie je vodorovný posun; filtre aj formulár sa dajú ovládať klávesnicou a zameranie je viditeľné. |
| Úprava obsahu | V administrácii vytvor skúšobný model, nájdi ho v katalógu, odstráň len skúšobnú položku a over pôvodný počet. |
| Prenos dema | Importuj export v čistej lokálnej inštancii a znova over navigáciu, počet modelov a aspoň jeden detail. |

Pri existujúcom webe urob len kontroly primerané oprave. Zaznamenaj očakávaný a skutočný výsledok, prostredie, čo prešlo a čo nebolo možné overiť. Zdrojový kód ani úspešný import sám osebe nepreukazuje, že web funguje.

## Odovzdaj správny balík

- **Zdrojový ZIP:** téma, plugin, vzorové dáta a slovenský návod. Je určený na vývoj a inštaláciu, nie automaticky na obnovu celého Playgroundu.
- **Export WordPress Playground:** prenosná kópia s databázou a médiami pripravená na import ako celok. Na druhom zariadení použi lokálny import ZIPu; nerozbaľuj ho a nepoužívaj zdrojový ZIP namiesto exportu.
- **Lokálny odkaz:** po otvorení na cieľovom počítači over presnú adresu a prehliadačový profil. Odkaz na lokálne uloženú inštanciu nemusí fungovať na inom zariadení ani v inom profile. Ak bol overený len náhľad alebo ZIP, nevydávaj ho za otvorený web. Neposkytuj adresu vnoreného rámca ako vstupnú adresu.
- **Výsledok:** povedz, čo je skutočne otvorené, na ktorom zariadení a čo zostáva lokálne. Prilož balíky, ak boli súčasťou zadania, a uveď výsledky vykonaných testov. Nezverejňuj web bez samostatného pokynu.

## Prompt na vyskúšanie

> Vytvor Notebook Lab, slovenský lokálny WordPress katalóg fiktívneho predajcu notebookov. Návštevník si má porovnať 9 modelov na štúdium, prácu a hranie, vyfiltrovať ich podľa ceny a RAM a otvoriť detail. Vytvor úvod, katalóg, detail a kontakt. Ulož produkty v samostatnom plugine a vzhľad v téme. Pridaj fiktívne ceny, RAM, SSD, obrázky, vyhľadávanie a zoradenie. Dopyt z detailu má predvyplniť model a iba simulovať odoslanie; údaje neukladaj ani neposielaj. Bez košíka, platieb, prihlásenia a zverejnenia. Spusť demo lokálne, otestuj mobil, kombinované filtre, prázdny stav, detail a formulár. Odovzdaj zdrojový ZIP, samostatný export Playgroundu, slovenský návod a prehľad skutočne vykonaných testov.
