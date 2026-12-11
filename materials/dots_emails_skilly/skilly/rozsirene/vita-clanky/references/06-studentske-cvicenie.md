# Cvičenie: Opakované čísla objednávok

**Cieľ:** vytvoriť miničlánok s riešením, obrázkovým scenárom, SEO balíkom a overiteľným výstupom. Všetky údaje sú fiktívne. Nepoužívaj živý WordPress ani reálne zákaznícke dáta.

## Zadanie pre študenta
1. Skopíruj do lokálneho textového súboru nasledujúce CSV v UTF-8. Importuj ho do lokálneho Excelu a nastav oddeľovač bodkočiarku. Nepouži možnosť Odstrániť duplicity.
2. Pomocný stĺpec pomenuj „Počet výskytov“. Pre prvý dátový riadok vlož `=COUNTIF($A$2:$A$6;A2)` a rozšír vzorec na všetkých päť riadkov. Experimentuj iba s fiktívnym zošitom. Ak nastavenia Excelu vyžadujú iný oddeľovač vzorca či lokalizovaný názov funkcie, prevezmi znenie z aplikácie a odliš ho v článku.
3. Priprav nadpis, perex, základný súvislý návod, kontrolný výsledok, príklad chyby, krátke FAQ a záver. Dopíš 5 až 8 značiek, hlavnú frázu, 1 až 3 prirodzené synonymá, SEO názov a meta popis.
4. Vytvor tri cvičné obrázky: import CSV, vzorec s rozsahom a hotový filtrovaný výsledok. Pri každom doplň štyri metadátové polia. Ak nemáš Excel na vytvorenie autentického obrázka, napíš, že vizuály čakajú na doplnenie; nevytváraj falošný screenshot s tvrdením, že ide o pravé rozhranie.
5. Odovzdaj HTML tela, CSV, zoznam médií a kontrolný protokol. Pri nedostupnom WordPresse uveď obe analýzy Yoast ako neoverené a FileBird ako nepoužité.

```csv
ID objednávky;Suma EUR
OBJ-101;29
OBJ-104;59
OBJ-107;39
OBJ-104;12
OBJ-115;49
```

## Očakávaný výsledok
Poradie hodnôt je 1, 2, 1, 2, 1. Filter „Počet výskytov > 1“ zobrazí dva riadky s `OBJ-104`, spolu 71 EUR. Neznamená to automaticky chybný riadok: objednávka môže byť rozdelená na položky. Modelový článok preto rozlíši zistenie duplicity identifikátora od obchodného rozhodnutia o vymazaní záznamu.

## Kontrolné príklady
- Keď čitateľ rozšíri tabuľku o `OBJ-107;7`, pôvodný pevný rozsah ho nezachytí. V plnej verzii článku vysvetli rozšírenie rozsahu alebo použitie Excel tabuľky a kontrolu nového výsledku.
- Keď perex spĺňa päť riadkov iba v zdrojovom editore, ešte nie je overený. Skontroluj reálny náhľad karty.
- Keď sú všetky odkazy viditeľné, ale tlačidlo smeruje na nesúvisiaci kurz, brána neprešla. Na simuláciu môžeš ukázať neklikateľný zástupný vzor a označiť CTA ako neoverené.
- Bez živého náhľadu s krátkym cvičením nehlás 20 až 25 minút ani zelenú farbu. Takýto protokol má viac hodnoty než vymyslené „hotovo“.
