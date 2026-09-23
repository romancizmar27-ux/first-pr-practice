# Kto je kto a kto čo rieši

Zdroj: riadiaci plán koordinátora v1.2 (22. 9. 2026), kapitola 2 a pravidlo D1, a tracker otvorených úloh (stav k 23. 9. 2026). Keď sa tím zmení, platí tracker a riadiaci plán. Tento súbor potom treba upraviť.

## Ľudia

Stĺpec **Vlastník** do fronty píš presne tak, ako je uvedený v tabuľke. Tracker iné hodnoty neprijme.

| Vlastník | Kto | Čo rieši | Kanál a citlivosť |
|---|---|---|---|
| `Roman` | Roman Čižmár, konateľ, roman@broers.sk | rozsah, cena, zmluvy, práce naviac, zľavy, spory, eskalácie, ľudia a odmeny. Rozhoduje, nerealizuje. | súkromne; sumy môže vidieť |
| `Kristína` | Kristínka (Kika) Stoláriková, kristina.stolarikova@broers.sk | zmluvy (ZoD), číslo zákazky do 3 dní, objednávky D-10/D-5, súpisy von, fakturačné podklady, faktúry (s Martinou), zádržné, odovzdanie, nábor, kontakty na partie | mail vždy s Romanom v kópii |
| `Fanny` | Fany (Františka) | rozpočty, výmery, súpisy partií, cenové ponuky (spracovanie), povolenie vstupu kamióna na Jasnú, nábytok export | mail, skupina BROERS STAVBY |
| `Ďoďo` | Ďoďo (Jozef), stavbyvedúci | Jasná, Emil Frey ABC II, menšie zákazky; za Janka (nie je v Telegrame) | **externý (DEFIRE)**: žiadne marže ani interné rozbory |
| `Zdeno` | Zdeno, stavbyvedúci | BDO (`2026-07_BDO_Offices`), Blumentál Intrum | **mail číta aj Janette**: nič dôverné mailom, len skupina bez súm |
| `Aďo` | Aďo (Adrián) | servis, ESET, facility, Nivy, Apollo, Vaculík, REGUS; **materiál a závozy pre všetky stavby**; obhliadky T-Com | Telegram, súkromne |
| `Janko` | Janko, technik Jasná (LC/Broers) | technické veci na Jasnej | nie je v Telegrame, úlohy idú cez Ďoďa (vlastník `Ďoďo`) |
| `Miloš` | Miloš, vedúci partie Jasná | súpisy partií, kto robí ktorý týždeň, počet ľudí, víkendy | nemá mail; skupina jasnasupisy |
| `Externý` | subdodávateľ alebo partia mimo tímu | keď úlohu reálne robí on | Roman mu píše sám |
| `PRIRADIŤ` | nevieš, kto to má robiť | koordinátor alebo Roman priradí | uveď dôvod v poznámke |

Martina (faktúry, POHODA, banka, zálohy) v zozname vlastníkov trackera nie je. Fakturačné úlohy dostáva `Kristína`, ako je to už v trackeri zvykom. Účtovníctvo je na ekonomka@broers.sk.

## Kto čo dostane (podľa témy)

| Téma v správe | Vlastník |
|---|---|
| termín na stavbe, nástup partie, technické otázky, profesie, KSP, fotky pred prácou | stavbyvedúci zákazky (tabuľka nižšie) |
| materiál, závoz, doprava, vyzdvihnutie, palety, sklad | `Aďo` (na Jasnej objednáva `Ďoďo`, povolenie vstupu kamióna rieši `Fanny`) |
| zmluva, objednávka od klienta, číslo zákazky, súpis na odoslanie, faktúra, záloha, zádržné, odovzdanie | `Kristína` |
| výkaz výmer, rozpočet, spracovanie cenovej ponuky, súpisy partií | `Fanny` |
| cena, rozsah, zmena, práca naviac, zľava, reklamácia s klientom, spor, peniaze po lehote | `Roman` (rozhodnutie) + v denníku typ `Rozhodnutie` alebo `Peniaze/cena` |
| nábor, nová partia, kontakt na partiu alebo remeselníka | `Kristína` |
| nový dopyt, odoslaná alebo schválená/neschválená CP, tender | fronta s `kam=register_ponuk` (vlastník `Roman` alebo `Fanny`) |
| etapa alebo deň D stavby (začiatok, dokončenie, odovzdanie) | fronta s `kam=etapy` + udalosť v kalendári |
| T-Com, SSI Group, Juraj Horazný (T-Com objekty) | skill `tcom-juraj-asistent` |
| odsúhlasená cenová ponuka → spustenie realizácie | skill `broers-zadanie-noveho-projektu` |
| rodina, súkromné | len Google kalendár, nič do trackera |

## Zákazky: presné názvy z trackera a stavbyvedúci

| Projekt (stĺpec „Projekt“) | Stavbyvedúci / vlastník bežných úloh | Poznámka |
|---|---|---|
| `Jasná` | Ďoďo (Janko cez Ďoďa, súpisy Miloš) | Centrum Jasná, Demänovská Dolina (~300 km z BA), klient L-Construction (LC), KD utorok |
| `2026-07_BDO_Offices` | Zdeno | BDO, Eurovea Central 3 (C3L6), KD štvrtok 10:00 |
| `Blumentál Intrum` | Zdeno | Oliver Korba (IO Partners) |
| `Emil Frey ABC II` | Ďoďo | HB Reavis, Apollo BC II blok D |
| `ESET servis` | Aďo | servis a facility ESET |
| `Apollo` | Aďo | HB Reavis FM |
| `382 AgLegal / ABC` | Aďo / Kristína | Hartl, Apollo BC V |
| `Nivy opravy`, `Nivy Tower` | Aďo | HB Reavis FM |
| `REGUS` | Aďo | koberce, Leporis (MRK) |
| `Vaculík` | Aďo | prečerpávačka |
| `Váš Lekár` | Roman | LAB28, Nivy Tower, reklamácia podlahy |
| `Pergola Horazný` | Aďo / Kristína | súkromný klient Juraj Horazný, Plánky, **nie T-Com** |
| `T-Com` | Aďo / Roman | cez skill `tcom-juraj-asistent` |
| `Bombay`, `Byt Dúbravka`, `Mariánka`, `Heavy Tools` | PRIRADIŤ / Roman | menšie zákazky |
| `Nábor a partie` | Kristína | |
| `Nábytok export` | Fanny | |
| `Interné` | podľa témy | vnútrofiremné veci |
| `Iné` | PRIRADIŤ | nová zákazka bez názvu (koordinátor ju pomenuje) |

Ak zákazku podľa správy nevieš určiť, použi `Iné` a do poznámky napíš, čo o nej vieš (adresa, klient). Novú zákazku sám nepomenúvaj.

## Súrne (HORÍ): stačí splniť jedno

Podľa riadiaceho plánu, kapitola 7.1:
1. termín do 3 pracovných dní a vec nie je hotová, alebo je 5 a viac dní po termíne;
2. partia alebo stavba stojí (chýba materiál, výťah, prístup, rozhodnutie);
3. bezpečnosť alebo hroziaca škoda (BOZP, voda, poškodenie);
4. klient čaká na našu odpoveď viac ako 5 pracovných dní;
5. peniaze: hotová práca bez súpisu viac ako 3 dni, súpis bez faktúry viac ako 2 pracovné dni, naša platba splatná do 2 dní bez skontrolovaného súpisu;
6. materiál: D-10 bez potvrdenej objednávky, závoz dnes alebo zajtra bez vlastníka alebo bez povolenia vstupu;
7. odovzdanie alebo KD do 3 dní bez podkladu;
8. Roman to označil ako súrne.

Súrne vecí je najviac 5 za deň, spolu s koordinátorom. Súrna vec dostane prioritu `URGENT`, termín ako dátum (nie „Ihneď“) a Romanovi hneď text do skupiny.

## Časy

- Tímu sa nepíše mimo 6:30–19:30 ani cez víkend (pravidlo Romana z 18. 9.). Text pripravíš, ale označíš ho „pošli ráno o 6:30“ alebo „pošli v pondelok“.
- Koordinátor beží po–pia o 6:45, denne o 18:55 a vo štvrtok o 16:15 plán týždňa. Schválené riadky fronty sa do trackera dostanú pri najbližšom behu.
