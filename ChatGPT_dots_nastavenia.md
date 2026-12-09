# ⚙️ ChatGPT Dots: Nastavenia, hlas a automatizácie

Praktická príručka k nastaveniam funkcie **Dot** v ChatGPT. Ukazuje, ktoré nastavenia patria k účtu a ktoré ku konkrétnemu asistentovi, ako používať hlas a Appshots a ako pripraviť prvú automatizáciu. Ak si chcete postupy rovno vyskúšať, otvorte [praktické cvičenia a prompty](./ChatGPT_dots_cvi%C4%8Denia.md).

## 🗺️ Obsah

1. [Kde začať](#kde-zacat)
2. [Pokyny a ich pôsobnosť](#pokyny)
3. [Tón a Writing Style](#writing-style)
4. [Pamäť a prístupy](#pamat)
5. [Hlas, Appshots a skratky](#hlas)
6. [Samostatná e-mailová adresa](#email)
7. [Prvá automatizácia](#automatizacia)
8. [Kontrola nastavenia](#kontrola)
9. [Zdroje oficiálne návody](#zdroje)

<a name="kde-zacat"></a>

## 🧭 Kde začať

1. V ChatGPT otvorte konverzáciu s asistentom a kliknite na jeho meno. Dostupné položky sa môžu líšiť medzi webom, počítačom a mobilom.
2. V menu **Prispôsobiť** hľadajte nastavenia vzhľadu, správania alebo kontaktných údajov. Na mobile pri položke **Správanie** vyberte kartu s menom asistenta, ak sa zobrazí viac kariet.
3. Všeobecné nastavenia účtu, napríklad pamäť alebo výber hlasu v podporovanom klientovi, hľadajte v nastaveniach ChatGPT.
4. Najprv overte jednu zmenu na jednoduchom zadaní. Ak si nastavíte stručnosť, položte tú istú otázku pred zmenou aj po nej a porovnajte výsledok.

<a name="pokyny"></a>

## 📝 Pokyny a ich pôsobnosť

| Kde | Na čo to slúži | Príklad |
| --- | --- | --- |
| Vlastné pokyny ChatGPT | Všeobecné preferencie pre konverzácie v ChatGPT | Odpovedaj po slovensky a najprv uveď výsledok |
| Pokyny pre Dot | Opakovateľný pracovný postup konkrétneho asistenta | Pri kontrole dokumentu uveď stranu a presné miesto chyby |
| Pravidlá schvaľovania, ak sú dostupné | Kedy je pri konkrétnom type akcie potrebné potvrdenie | Pred úpravou zdieľaného súboru si vyžiadaj súhlas |

**Sú pokyny ChatGPT nadradené pokynom pre Dot?** OpenAI opisuje tieto nastavenia ako oddelené a v návode pre ne neuvádza poradie nadradenosti. Ak chcete určitú preferenciu aj pri práci s asistentom, zapíšte ju aj do jeho pokynov. Rozpor odstráňte priamo zo zadania: namiesto kombinácie „len jedna veta“ a „vypíš všetky zistenia“ použite „Začni výsledkom v jednej vete, potom vypíš všetky zistenia.“ Pokyn na čítanie alebo písanie návrhu sám o sebe nepovoľuje odoslanie, publikovanie ani inú externú akciu.

### 📋 Päť pravidiel na skopírovanie

1. **Porady:** „Pri zhrnutí porady uveď rozhodnutie, zodpovednú osobu a termín.“
2. **Chýbajúce údaje:** „Ak čas alebo suma v podkladoch chýbajú, označ ich ako nepotvrdené.“
3. **Ponuky:** „Pri porovnaní ponúk ukáž celkovú cenu aj všetky povinné poplatky.“
4. **Komunikácia:** „E-mail zákazníkovi priprav ako návrh. Počkaj na môj pokyn na odoslanie.“
5. **Pravidelné kontroly:** „Pri týždennej kontrole mi napíš len pri zmene termínu alebo podmienok.“

<a name="writing-style"></a>

## ✍️ Tón a Writing Style

Ručné nastavenia tónu menia napríklad mieru formálnosti, srdečnosti alebo použitie emoji. **Writing Style** v ChatGPT Work pomáha vytvoriť návrh, ktorý znie ako vy: využíva vaše vlastné ukážky z dostupných pripojených aplikácií, napríklad z e-mailov alebo dokumentov.

1. Otvorte [nastavenie štýlu písania v ChatGPT Work](https://learn.chatgpt.com/docs/personalize#match-your-writing-style-in-work).
2. Vyberte a pripojte vhodnú aplikáciu. Na firemnom účte zvoľte iba zdroj, ktorý smiete použiť.
3. Potvrďte **Use writing style**. Samotné pripojenie aplikácie nastavenie nedokončí.
4. V ChatGPT Work dajte vytvoriť návrh a porovnajte ho s verziou bez tejto funkcie. Kontrolujte, že štýl sa zmenil, ale fakty a požiadavky zostali rovnaké.

~~~text
Napíš v mojom štýle krátky návrh e-mailu zákazníkovi. Potvrď presun stretnutia na utorok o 10:00. Termín nemeň a nič neodosielaj.
~~~

<a name="pamat"></a>

## 🧠 Pamäť a prístupy

- V nastaveniach **Pamäť** alebo **Prispôsobenie** si pozrite, čo ponúka prehľad a správa pamäte ChatGPT. Nie je to úplný zoznam všetkého, čo asistent používa ako kontext pri práci.
- Vypnutie pamäte ChatGPT zastaví prísun **nových** spomienok z chatov a súborov ChatGPT do funkcie Dot. Samo osebe nevypne vlastnú pamäť funkcie Dot ani nezmaže, čo si môže pamätať z priamych rozhovorov. [Ako funguje pamäť v ChatGPT](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)
- Pripojte len zdroje, ktoré úloha potrebuje. Na kontrolu kalendára netreba pripojiť poštu. Pri naplánovanej kontrole overte, či bude zdroj dostupný aj v čase jej vykonania.
- Podrobné pracovné pravidlá ukladajte do dokumentu s jasnou verziou. Pri dôležitej úlohe pridajte odkaz na správnu verziu priamo do zadania.

<a name="hlas"></a>

## 🎙️ Hlas, Appshots a skratky

**Diktovanie** vloží text, ktorý skontrolujete pred odoslaním. **Hovor** umožňuje dostať odpoveď zvukom. V podporovanom počítačovom klientovi hľadajte výber hlasu v **Nastavenia ChatGPT → Hlas**. Jazyk, tempo a stručnosť môžete určiť aj ústne na začiatku hovoru.

~~~text
Odpovedaj mi len hlasom, po slovensky a najviac tromi vetami. Neposielaj mi samostatnú správu do četu. Ak termín nepadol, povedz, že ešte nie je určený.
~~~

Týmto pokynom sa nemení automatický prepis hovoru.

**Appshot** priloží snímku aktívneho okna. Pri podporovaných aplikáciách môže obsahovať aj sprístupnený text. Pred odoslaním overte, že ste zachytili správne okno a nezdieľate údaje, ktoré do zadania nepatria.

| Čo chcete urobiť | Predvolená skratka na počítači |
| --- | --- |
| Otvoriť nastavenia na Windowse | Ctrl + , |
| Zobraziť klávesové skratky na Windowse | Ctrl + / |
| Priložiť Appshot na Windowse | Ľavý Alt a pravý Alt naraz |
| Priložiť Appshot na Macu | Ľavý ⌘ a pravý ⌘ (Command) naraz |

Ide o skratky aplikácie ChatGPT. Ak nefungujú, overte ich v ponuke skratiek a v nastaveniach Appshots.

<a name="email"></a>

## 📧 Samostatná e-mailová adresa

Ak túto funkciu máte, môžete v profile asistenta cez **Prispôsobiť → Kontaktné údaje → E-mail** nastaviť samostatnú adresu. Môžete na ňu poslať zadanie, preposlať vlákno či priložiť súbor. Zriadenie adresy nesprístupní zvyšok vašej schránky v Gmaile ani v Outlooku. Zadajte úlohu z e-mailovej adresy účtu ChatGPT, ktorý vlastní asistenta.

**Príklad:** Prepošlite fiktívny dopyt iba na samostatnú adresu, bez ďalších ľudí v poliach **Komu** alebo **Kópia**, a dopíšte: „Zhrň dopyt a priprav mi návrh odpovede. Zákazníkovi nič neposielaj.“ Ak do pôvodnej správy pridáte zákazníka ako skutočného adresáta, pri odpovedi môže byť zahrnutý aj on. Ľudia uvedení iba v citovanom texte sa tým nestávajú príjemcami.

<a name="automatizacia"></a>

## ⏱️ Prvá automatizácia

Začnite jednou kontrolou verejného zdroja, pri ktorej asistent iba pripraví výsledok. Zadajte presný zdroj, miestny čas alebo časové pásmo, frekvenciu, podmienku upozornenia a koniec sledovania.

~~~text
Každú stredu o 15:00 v časovom pásme Europe/Bratislava skontroluj verejné oznamy na https://isvd.iedu.sk/. Pošli mi do tohto četu len novú alebo zmenenú informáciu o termíne prihlasovania. Uveď, čo sa zmenilo, dátum a priamy odkaz. Bez zmeny neposielaj správu. Ak zdroj dvakrát po sebe neotvoríš, upozorni ma. Po štyroch kontrolách úlohu ukonči. Nič nezverejňuj ani neodosielaj mimo četu.
~~~

V prehľade **Scheduled** si overte čas nasledujúceho behu. Tam úlohu upravíte aj pozastavíte. Pri prvom výsledku otvorte uvedený zdroj a skontrolujte, či podporuje tvrdenie. Nedostupný zdroj a skutočný výsledok „bez zmeny“ sú dva rôzne stavy.

<a name="kontrola"></a>

## ✅ Kontrola nastavenia

- [ ] Pokyny pre ChatGPT a pre Dot mám zapísané na správnom mieste.
- [ ] Moje pravidlá hovoria, čo má asistent urobiť pri chýbajúcom údaji.
- [ ] Pripojil som len aplikácie potrebné pre danú úlohu.
- [ ] Pred odoslaním Appshotu som skontroloval náhľad.
- [ ] Pri samostatnej e-mailovej adrese som si overil príjemcov odpovede.
- [ ] Automatizácia má zdroj, časové pásmo, podmienku upozornenia a koniec.
- [ ] Viem, kde overiť výsledok a kde automatizáciu pozastaviť.

<a name="zdroje"></a>

## 📚 Zdroje oficiálne návody

1. [Prvé kroky s funkciou Dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
2. [Pokyny a ovládanie funkcie Dot](https://learn.chatgpt.com/docs/dots/controls)
3. [Writing Style v ChatGPT Work](https://learn.chatgpt.com/docs/personalize#match-your-writing-style-in-work)
4. [Pamäť v ChatGPT](https://help.openai.com/en/articles/8590148-memory-in-chatgpt)
5. [Súkromie a bezpečnosť Dots](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
6. [Hovory a komunikačné kanály](https://learn.chatgpt.com/docs/dots/channels)
7. [Appshots](https://learn.chatgpt.com/docs/appshots) a [klávesové skratky](https://learn.chatgpt.com/docs/app/commands)
8. [Samostatná e-mailová adresa](https://help.openai.com/en/articles/20001732-set-up-and-use-your-dots-email)
9. [Naplánované úlohy v ChatGPT](https://help.openai.com/en/articles/10291617-tasks-in-chatgpt)
