# 🧪 Testovacie vstupy - Slash Commands a pracovné režimy

Tieto dva CSV súbory obsahujú výhradne vytvorené testovacie dáta. Nie sú odvodené z objednávok, faktúr alebo údajov skutočných osôb. Uložte ich do testovacieho projektu alebo ich použite priamo v klone tohto repozitára. Zdroje sú read-only, výsledné reporty a aplikačný kód vytvárajte v samostatných súboroch. Samotné CSV neobsahujú aplikáciu, existujúce regresné testy ani meranie výkonu.

## Test importu objednávok

Súbor: [orders-import.csv](orders-import.csv)

Pravidlá cvičenia:

- Formát UTF-8, čiarka ako oddeľovač, desatinná bodka, dátum ISO 8601.
- Každý riadok musí mať päť hodnôt. Identifikátor objednávky, dátum a zákaznícka referencia sú povinné.
- Množstvo musí byť kladné celé číslo; jednotková cena musí byť nezáporné číslo s najviac dvoma desatinnými miestami.
- Pri opakovanom identifikátore sa zachová prvý platný riadok; ďalší sa označí ako duplicita.
- Neúplný alebo neplatný riadok sa nesmie automaticky dopĺňať ani odstraňovať zo zdrojového CSV. Report má uviesť číslo riadka (počítané od prvého dátového riadka bez hlavičky) a konkrétny dôvod zamietnutia.

| Kontrola | Očakávaný výsledok |
|---|---:|
| Všetky dátové riadky | 7 |
| Akceptované | 3 |
| Zamietnuté | 4 |
| Riadok 4 | Duplicita TEST-001 |
| Riadok 5 | Chýbajúca zákaznícka referencia |
| Riadok 6 | Neplatný typ množstva |
| Riadok 7 | Chýbajúca jednotková cena, neúplný riadok |
| Celková hodnota akceptovaných objednávok | 284,00 € |

Suma = 2 × 49,50 + 1 × 125,00 + 3 × 20,00. V reálnom projekte používajte testy existujúceho importéra a výstup označte za neoverený, ak importér ani testy nie sú k dispozícii.

## Report a dashboard

Súbor: [monthly-sales.csv](monthly-sales.csv)

Každý riadok predstavuje jednu samostatnú testovaciu objednávku. Sumy sú bez DPH. Stĺpec `gross_sales_eur` je predaj pred refundáciou, `refund_eur` je refundovaná suma, `cogs_eur` je náklad po zohľadnení prípadnej refundácie. V cvičení použite tieto vzorce:

- Počet objednávok = počet unikátnych `order_id`, vrátane plne refundovanej objednávky.
- Čisté tržby = súčet predaja mínus súčet refundácií.
- Hrubá marža v eurách = čisté tržby mínus náklady.
- Miera hrubej marže = hrubá marža v eurách / čisté tržby × 100; pri nulových tržbách údaj nie je definovaný.

| Ukazovateľ | Január 2026 | Február 2026 | Spolu |
|---|---:|---:|---:|
| Objednávky | 4 | 4 | 8 |
| Predaj pred refundáciami | 600 € | 750 € | 1 350 € |
| Refundácie | 120 € | 40 € | 160 € |
| Čisté tržby | 480 € | 710 € | 1 190 € |
| Náklady | 180 € | 240 € | 420 € |
| Hrubá marža | 300 € | 470 € | 770 € |
| Miera hrubej marže | 62,50 % | 66,20 % | 64,71 % |

Porovnanie výkonu reportu vyžaduje skutočnú existujúcu aplikáciu a rovnaké podmienky merania. Táto malá sada preveruje správnosť výpočtu; sama nestačí na realistické meranie výkonnosti. Pri výkonnostnom cvičení pripravte reprezentatívnu testovaciu záťaž oddelene od pôvodného CSV a zdokumentujte opakované merania. Počítajte a overujte sumy nezávisle od vizuálnej prezentácie.

[Späť na Slash Commands and Modes](../../Slash_Commands_and_Modes.md)
