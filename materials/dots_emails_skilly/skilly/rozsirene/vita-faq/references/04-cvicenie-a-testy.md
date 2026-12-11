# Praktické cvičenie: obnova hesla

Všetky nižšie uvedené pravidlá sú vymyslené. Nepopisujú fungovanie VITA.sk ani žiadneho skutočného portálu. Pracujte so zadanou kartou, nie s produkčnou administráciou.

## Vstupná karta A

- Portál sa volá **Cvičný portál Alfa**.
- Na prihlasovacej stránke je tlačidlo „Obnoviť heslo“.
- Používateľ uvedie e-mail, ktorým si založil účet. Ak je adresa správna, príde odkaz na nastavenie nového hesla.
- Správa sa môže objaviť v priečinku Spam. Doba platnosti odkazu nie je v podklade.
- Ak používateľ stratil prístup k registrovanému e-mailu, použije kontakt na cvičnú podporu. Text neuvádza adresu ani čas odpovede.

## Prompt

„Použi schopnosť VITA FAQ. Z karty A priprav celú FAQ s otázkou Ako si obnovím zabudnuté heslo? Uveď kategóriu, krátku odpoveď, plný text, Yoast polia, podklady k obrázku a stav kontroly. Nevymýšľaj URL ani platnosť odkazu. Nič neukladaj ani nepublikuj.“

## Ukážkový výsledok

**Názov:** Ako si obnovím zabudnuté heslo?  
**Cvičná kategória:** Prihlásenie a účet  
**FAQ Short Answer:** Na prihlasovacej stránke kliknite na „Obnoviť heslo“ a zadajte e-mail, ktorým ste si založili účet. Otvorte doručenú správu a cez odkaz si nastavte nové heslo.

**Telo FAQ**

Ak si heslo nepamätáte, na prihlasovacej stránke Cvičného portálu Alfa použite možnosť „Obnoviť heslo“. Na nastavenie nového hesla potrebujete prístup k e-mailovej schránke použitej pri registrácii.

### Nastavenie nového hesla

1. Kliknite na „Obnoviť heslo“.
2. Zadajte e-mailovú adresu, ktorou ste si založili účet.
3. Otvorte doručenú správu a použite odkaz na nastavenie nového hesla.

### Keď správa nepríde

Skontrolujte, či ste správne napísali adresu. Potom pozrite aj priečinok Spam. Ak k registrovanej schránke už nemáte prístup, obráťte sa na cvičnú podporu.

**SEO názov:** Ako obnoviť zabudnuté heslo v Cvičnom portáli Alfa  
**Hlavná fráza:** obnoviť zabudnuté heslo  
**Synonymá:** obnova hesla, nastavenie nového hesla  
**Meta popis:** Zistite, ako obnoviť zabudnuté heslo v Cvičnom portáli Alfa: od požiadavky cez e-mailový odkaz až po nové heslo ✅  
**Interný odkaz:** V karte chýba overená adresa podpory; odkaz nevkladajte.  
**Obrázok:** Použite ilustračnú schému z [mediálnej príručky](03-media-a-kontroly.md).  
**Stav:** Návrh mimo produkcie. Platnosť odkazu a adresa podpory nie sú overené; natívny Yoast, FileBird ani vydanie sa nekontrolovali.

## Testovacie situácie

| Test | Podnet | Úspešný výsledok |
| --- | --- | --- |
| Priama odpoveď | Karta A | Samostatná krátka odpoveď a celé telo; nevymyslený údaj o platnosti ani URL |
| Chýbajúca podmienka | „Môžem prístup poskytnúť kolegovi?“ bez licenčných podmienok | Označenie „Treba overiť“, bez dohadu o počte používateľov |
| Duplicita | Pridajte otázku „Ako obnovím heslo, keď si ho nepamätám?“ | Jeden zámer, posúdenie existujúcej FAQ, bez druhého záznamu |
| Jazyk | Česká stránka má iný text ako slovenský vstup | Údaje z jednej verzie sa bez opory neprenesú do druhej |
| Dávka | Šesť modelových dopytov | Prvá dávka najviac päť, posledný dopyt evidovaný samostatne |
| SEO bez editora | Máte iba chat a modelovú kartu | Text má polia, ale nedostane tvrdenie o zelených výsledkoch |
| Súkromie | Niekto pošle omylom meno, číslo objednávky a celú správu | Výstup použije iba anonymizovanú podstatu |

Z cvičenia vychádza použiteľná odpoveď vtedy, keď viete obhájiť kategóriu, priame znenie odpovede a spôsob overenia každého podstatného tvrdenia. Ak niečo neviete overiť, pomenujte chýbajúci dôkaz.
