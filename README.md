# 🤖 Praktické Používanie AI ChatGPT

Praktický repozitár pre kurz **Praktické používanie AI ChatGPT**. Materiály sú určené pre mierne pokročilých používateľov, ktorí chcú používať ChatGPT systematicky, opakovateľne a bezpečne.

## 📌 Čo je OpenAI ChatGPT

OpenAI ChatGPT je konverzačný AI asistent založený na veľkých jazykových modeloch. Používa sa na tvorbu a úpravu textov, analýzu dokumentov, štúdium, programovanie, plánovanie, brainstorming a ďalšie pracovné úlohy.
ChatGPT pracuje na základe zadaných pokynov. Kvalita výsledku závisí od kvality zadania, kontextu, pravidiel a požadovaného formátu.

## 🔀 Základný pracovný postup

```text
SK: CIEĽ + KONTEXT + VSTUPY + PRAVIDLÁ + FORMÁT + KONTROLA 
EN: GOAL + CONTEXT + OUTPUTS + RULES + FORMAT + CHECK
```

## 🧩 Štyri vrstvy prispôsobenia ChatGPT

| Vrstva | Účel |
|---|---|
| Prompt | Jednorazová konkrétna úloha |
| Vlastné pokyny/inštrukcie | Trvalé pravidlá práce |
| Osobnosť a štýl | Spôsob komunikácie |
| Pamäť | Personalizácia naprieč konverzáciami |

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
| Ľavý bočný panel | Umožňuje prehľadávať čety a otvárať dostupné nástroje, aplikácie, modely GPT a projekty |
| Nový čet | Otvorí samostatnú konverzáciu. Hodí sa, keď meníte tému a nechcete pokračovať v otvorenom čete |
| Zoznam projektov | Zoskupuje súvisiace čety a sprístupňuje podklady a pokyny patriace k projektu |
| Pracovný priestor | Ukazuje, v ktorom osobnom alebo tímovom priestore pracujete. Pred vložením pracovného dokumentu si ho skontrolujte |
| Výber modelu | Umožňuje vybrať dostupnú možnosť podľa úlohy. Na snímke je Instant určený na bežné konverzácie a Thinking na zložitejšie zadania |
| Dočasný čet | Hodí sa, keď nechcete, aby sa konverzácia zobrazila v bežnej histórii. Nie je náhradou ochrany dôverných údajov |
| Uvítacia obrazovka | Zobrazí sa pred začatím konverzácie a vedie k vstupnému poľu |
| Vstupné pole | Slúži na zadanie pokynu. Podľa dostupnosti sa cez tlačidlo plus pridávajú prílohy; mikrofón je na diktovanie a samostatná ikona otvára hlasový režim |
| Spodná informačná lišta | Pripomína, že odpovede môžu obsahovať chyby. V pracovnom priestore môže uvádzať aj informáciu o spracovaní údajov danej organizácie |
| ChatGPT Exporter | Ovládanie vpravo patrí externému rozšíreniu prehliadača, nie štandardnému rozhraniu ChatGPT. Pred použitím skontrolujte jeho pôvod a oprávnenia |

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

## 🔒 Bezpečnosť a ochrana údajov ChatGPT

1. Nevkladáme heslá, prihlasovacie údaje, API kľúče
1. Je vypnuté zlepšovanie modelu pre všetkých (Profil > Ovládacie prvky údajov/Controls)
1. Anonymizujeme osobné údaje
1. Kontrolujeme dôležité výstupy
1. Pri citlivých úlohách používame vhodné nastavenia súkromia
1. Kontrolujeme si [používané relácie (sessions)](https://help.openai.com/en/articles/20001257-managing-active-sessions-in-chatgpt)
1. Používame [viacstupňové overenie (MFA)](https://help.openai.com/sk-sk/articles/7967234-enabling-or-disabling-multi-factor-authentication-mfa)
1. Kontroluejem režimu vývojára a [Content Security Policy (CSP) režim](https://developers.openai.com/apps-sdk/build/mcp-server#content-security-policy-csp)
1. Zvážime používanie [uzamknutého režimu (lockdown Mode)](https://help.openai.com/en/articles/20001061-lockdown-mode)
1. Priebežne kontroluje používané/nepoužívané nainštalované doplnky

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

| Kniha | Autor | Vydavateľstvo a rok | ISBN | Zameranie |
|---|---|---|---|---|
| [Practical Generative AI with ChatGPT, 2nd Edition](https://www.packtpub.com/en-us/product/practical-generative-ai-with-chatgpt-second-edition-9781836647850) | Valentina Alto | Packt, 2025 | `9781836647850` | prompt engineering, produktivita, vývoj, marketing, výskum, multimodalita, GPTs a OpenAI API |
| [ChatGPT For Dummies, 2nd Edition](https://www.oreilly.com/library/view/chatgpt-for-dummies/9781394314454/) | Pam Baker | Wiley / For Dummies, 2025 | `9781394314454` | základy ChatGPT, výber modelov, pokročilé promptovanie, multimédiá, overovanie a zodpovedné používanie |
| [The ChatGPT Revolution, 2nd Edition](https://www.oreilly.com/library/view/the-chatgpt-revolution/9781394283125/) | Donna McGeorge | Wiley, 2024 | `9781394283125` | praktické využitie ChatGPT v práci, domácnosti, produktivite a tvorbe promptov |
| [ChatGPT for Beginners: Features, Foundations, and Applications](https://link.springer.com/book/10.1007/978-1-4842-9804-6) | Eric Sarrion | Apress, 2023 | `9781484298046` | úvod do ChatGPT, princípy fungovania, praktické textové úlohy, komunikácia a limity |
| [Making ChatGPT Work for You](https://link.springer.com/book/10.1007/979-8-8688-1445-7) | Lydia Evelyn | Apress, 2025 | `9798868814440` | praktické používanie ChatGPT pre netechnických používateľov, dokumenty, obrázky, DALL-E, Sora a produktivita |
| [Developing Apps with GPT-4 and ChatGPT, 2nd Edition](https://www.oreilly.com/library/view/developing-apps-with/9781098168094/) | Olivier Caelen, Marie-Alice Blete | O'Reilly Media, 2024 | `9781098168094` | vývoj aplikácií v Pythone, OpenAI API, prompt engineering, RAG, fine-tuning, GPTs a asistenti |
| [Coding with ChatGPT and Other LLMs](https://www.packtpub.com/en-us/product/coding-with-chatgpt-and-other-llms-9781805125051) | Vincent Austin Hall | Packt, 2024 | `9781805125051` | generovanie, refaktoring, ladenie, optimalizácia a testovanie kódu pomocou ChatGPT a ďalších LLM |
| [Prompt Engineering for Generative AI](https://www.oreilly.com/library/view/prompt-engineering-for/9781098153427/) | James Phoenix, Mike Taylor | O'Reilly Media, 2024 | `9781098153427` | systematické navrhovanie promptov pre textové a obrazové modely, hodnotenie a automatizácia |
| [Prompt Engineering for LLMs](https://www.oreilly.com/library/view/prompt-engineering-for/9781098156145/) | John Berryman, Albert Ziegler | O'Reilly Media, 2024 | `9781098156145` | architektúra LLM, kontext, few-shot prompting, chain-of-thought, RAG, workflow a evaluácia |
| [What Are ChatGPT and Its Friends?](https://www.oreilly.com/library/view/what-are-chatgpt/9781098152604/) | Mike Loukides | O'Reilly Media, 2023 | `9781098152604` | stručný odborný prehľad fungovania, možností, nákladov, rizík a limitov ChatGPT |
| [Co-Intelligence: Living and Working with AI](https://www.penguinrandomhouse.com/books/741805/co-intelligence-by-ethan-mollick/) | Ethan Mollick | Portfolio, 2024 | `9780593716717` | praktická spolupráca človeka s generatívnou AI v práci, vzdelávaní a rozhodovaní |
