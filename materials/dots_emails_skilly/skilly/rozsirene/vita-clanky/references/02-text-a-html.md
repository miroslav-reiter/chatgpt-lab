# Štruktúra a štýl VITA

## Redakčná osnova
- H1 tvorí názov príspevku. Do HTML tela nevkladaj druhý H1 ani celý dokument HTML. Použi H2 pre celky a H3 iba pod najbližším príslušným H2. Bežné nadpisy bez otáznikov; otáznik nechaj pri skutočnej otázke v sekcii FAQ. Nevkladaj vodorovné oddeľovače ani ručne duplikovaný obsah článku.
- WordPress Zhrnutie je samostatný perex. Predveď problém, výsledok a konkrétnu situáciu. Over 4 až 5 viditeľných riadkov na bežnej širokej karte; na mobile nechaj prirodzené zalomenie. Nedosahuj šírku prázdnymi riadkami ani ručným zalamovaním.
- V tele postupuj od situácie a vstupov k jednotlivým krokom, očakávanému výsledku, chybám a kontrole. Vysvetli kroky, nenechaj len zoznam kliknutí. Rozsah buduj ďalšími použiteľnými príkladmi, nie opakovaním.
- Presné názvy záverečných H2: „Najčastejšie kladené otázky FAQ“, „Záver k téme [názov témy]“ a „Zdroje a ďalšie informácie“. Výzvu na ďalší krok daj do záveru. Zdroje uveď ako číslovaný zoznam: tučne organizácia a názov; samotná URL ako text. Potrebný praktický odkaz v tele môže byť klikateľný.

## Autorský jazyk
Píš po slovensky a vykaj. Vysvetli potrebnú skratku na prvom mieste, kde ju čitateľ používa. Daj prednosť slovám „dopyt“, „obrázok“ a „obhajoba“. Nepoužívaj en dash, vodorovné oddeľovače, umelé marketingové sľuby a výplň. Neprisudzuj reálnym ľuďom fiktívne skúsenosti. Čísla z príkladu nenazývaj benchmarkom. Kontroluj, či hovoríš o kurze alebo programe, a názvy nezamieňaj.

## Odkazy, CTA a ukážky
Hypertext v tele označ tvarom `<a href="URL"><strong>Opisný text</strong></a>`. Skontroluj názov, reálny cieľ, obsah a úroveň kurzu alebo programu. Nesľubuj, že učí techniku, ktorá v osnove nie je. Ružové tlačidlo #FF007E vycentruj a použi presný názov začínajúci „Online kurz“ alebo „Online program“. V šablóne s podporou krátkeho kódu použi tento nefunkčný vzor a pred vykreslením ho nahradíš overeným cieľom:

```text
[button href="OVERENA_VEREJNA_URL" class="button"]Online kurz [úplný overený názov][/button]
```

Stav „vykreslené“ patrí iba tlačidlu skutočne viditeľnému v náhľade. Nepripájaj fiktívne odkazy k živému študijnému programu.

Pri tabuľke použi sémantické `thead`, `tbody`, `th scope="col"`, šírku 100 %, biely text hlavičky na #6f63d6, 10 px odsadenie, striedanie #ffffff a #f4f4f4 a tučný prvý stĺpec. Vykreslenú kontrastnosť a šírku over na mobile. Kód nechaj kopírovateľný; v testovacom WordPresse použi správny jazyk Enlightera, vykreslené písmo 1,2 em a over vložený obsah bez čísiel riadkov. Rozlišuj vykreslený prvok od pôvodného skrytého HTML. Nemeň šablónu ani globálne CSS.
