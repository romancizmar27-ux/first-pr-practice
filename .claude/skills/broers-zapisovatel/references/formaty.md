# Formáty zapisovateľa

## 1. Denník: `Zapisovatel_dohody_RRRR-MM.md`

Nový blok patrí hore pod hlavičku, najnovšie navrchu. ID je `Z-RRRRMMDD-NN`, kde dátum je deň zápisu a NN je poradie v ten deň. Jedna konverzácia môže mať viac blokov, jeden za každú dohodu.

```markdown
### Z-20260923-01 · st 23. 9. 2026 · Jasná · Madaj (Woodcote)
- **Zdroj:** WhatsApp Madaj → Roman, st 23. 9. 14:05 (screenshot)
- **Typ:** Termín/stretnutie
- **Dohodnuté:** Madaj príde na Jasnú zmerať steny na Jupol; cenu pošle do piatku.
- **Citát:** „vo štvrtok o pol ôsmej som tam, cenu vám hodím do piatku“
- **Termín:** št 24. 9. 2026 7:30 (presne) · cena do pi 25. 9. (termín)
- **Kto koná:** Ďoďo (pustiť ho na stavbu) · Madaj (cena)
- **Suma:** —
- **Kalendár:** Outlook + Google ✅ „Jasná — Madaj meria steny (Woodcote)“ št 24. 9. 7:30
- **Fronta:** Z-20260923-01-a (návrh)
- **Stav:** otvorené
```

- **Typ:** `Termín/stretnutie` · `Úloha` · `Peniaze/cena` · `Rozhodnutie` · `Čaká sa na odpoveď` · `Kontakt` · `Info`
- **Stav:** `otvorené` · `čaká sa na odpoveď` · `hotovo` · `zrušené`. Pri zmene pridaj na koniec riadku „(DD. MM. …)“, napr. `hotovo (25. 9. Roman)`.
- **Suma:** presne podľa správy, s „bez DPH“, „s DPH“ alebo „DPH neuvedené“. Ak nie je istá, pridaj „zo screenu, over“.
- **Citát** je povinný pri sumách, termínoch a rozhodnutiach, a to doslova, aj s preklepmi.
- Ak záznam patrí T-Com asistentovi, stačí jeden riadok „→ T-Com asistent (TCom_Kniha_rozhodnuti)“.

## 2. Fronta pre koordinátora: `Zapisovatel_do_trackera.csv`

Oddeľovač je `;` (rovnako ako `_REGISTER_ponuk.csv`), kódovanie UTF-8, prvý riadok je hlavička. Hodnotu, v ktorej je `;` alebo úvodzovky, daj do úvodzoviek.

```
id;stav;kam;projekt;lokalita;uloha;status;priorita;termin;vlastnik;zdroj;praca_naviac;poznamka;cislo_v_trackeri
Z-20260923-01-a;návrh;tracker;Jasná;Maľby;Pustiť Madaja (Woodcote) na stavbu zmerať steny na Jupol, ukázať 2. a 3. NP;Nové;Bežná;24.09.2026;Ďoďo;WhatsApp Madaj 23.9.2026 (zapisovateľ);Nie;;
```

| Stĺpec | Hodnoty |
|---|---|
| `id` | ID záznamu z denníka + písmeno úlohy (`-a`, `-b` …) |
| `stav` | `návrh` (čaká na Romana) → `schválené` (po „ok“) → `zapísané` (koordinátor doplnil číslo) · `zamietnuté` |
| `kam` | `tracker` · `register_ponuk` · `etapy` |
| `projekt` | presný názov z trackera (`references/tim-a-smerovanie.md`) |
| `lokalita` | poschodie, miestnosť, objekt, ak je známy |
| `uloha` | jedna veta, čo treba urobiť; ak treba, pridaj „Prečo: …“. **Bez súm.** |
| `status` | `Nové` · `V riešení` · `Čaká na iných` · `Práce naviac – naceniť` |
| `priorita` | `URGENT` (iba HORÍ) · `Vysoká` · `Bežná` |
| `termin` | `DD.MM.RRRR` (bez dátumu to nie je úloha; „ihneď“ = dnes + 1 pracovný deň) |
| `vlastnik` | `Roman · Kristína · Fanny · Ďoďo · Zdeno · Aďo · Janko · Miloš · Externý · PRIRADIŤ` |
| `zdroj` | `WhatsApp <kto> D.M.RRRR (zapisovateľ)` / `SMS …` / `telefonát …` |
| `praca_naviac` | `Áno` / `Nie` |
| `poznamka` | pre koordinátora (napr. „Janko cez Ďoďa“, „nová zákazka — pomenovať“) |
| `cislo_v_trackeri` | vyplní koordinátor |

Pri `kam=register_ponuk` do `uloha` napíš: typ (dopyt / CP odoslaná / CP schválená / CP neschválená), klient, kontakt a ďalší krok. Sumu nepíš, tá je v denníku.

## 3. Kontakty: `Zapisovatel_kontakty.md`

```
| Meno | Firma | Telefón | Mail | Zákazka / čo robí | Zdroj | Pridané |
|---|---|---|---|---|---|---|
| Madaj | Woodcote | +421 9xx xxx xxx | | maľby, Jupol — Jasná | WhatsApp 23.9.2026 | 23.9.2026 |
```

Telefón píš v tvare `+421 9xx xxx xxx`. Ak kontakt už existuje, riadok iba doplň a novú kópiu nepridávaj.

## 4. Udalosť v kalendári

| Pole | Pravidlo |
|---|---|
| Názov | `<Zákazka> — <čo> (<s kým>)`, napr. `Jasná — Madaj meria steny (Woodcote)`. Pri úlohe začni slovesom: `BDO — overiť tlakovú skúšku kúrenia` |
| Čas | pásmo `Europe/Bratislava` |
| Dĺžka | stretnutie alebo obhliadka 60 min · KD 90 min · telefonát 15 min · celý deň na stavbe podľa správy (napr. 7:00–15:30) |
| Úloha bez stretnutia | 15 min o 7:30 v deň termínu (ak je obsadené, najbližších voľných 15 min do 9:30), stav **voľný** (Outlook `showAs: free`, Google `availability: AVAILABILITY_FREE`) |
| Stretnutie | stav **obsadený** |
| Miesto | adresa alebo objekt, ak je známy |
| Popis | pozri nižšie |
| Pripomienky (Google) | predvolené; ak je miesto ďaleko (Jasná, Mníchova Lehota, nad 60 km), `overrideReminders` 1 deň (1440) + 4 h (240) |
| Pozvaní | žiadni. Pozvánky idú iba po Romanovom „ok“. |

Popis:
```
Podklad: WhatsApp Madaj → Roman, 23. 9. 2026 14:05 (zapisovateľ Z-20260923-01).
Dohodnuté: Madaj príde zmerať steny na Jupol; cenu pošle do piatku 25. 9.
Kontakt: Madaj (Woodcote), +421 9xx xxx xxx.
```
Do kópie v Google na koniec pridaj: `Kópia z firemného kalendára (Outlook).`
Rodinné udalosti idú iba do Googlu (kalendár „Rodina“) bez tohto riadku.

## 5. Odpoveď Romanovi (najviac ~15 riadkov)

```
📝 Z-20260923-01 · WhatsApp Madaj (Woodcote), st 23. 9. 14:05
❓ Najprv: má mu Ďoďo ukázať len 2. a 3. NP, alebo aj apartmánový dom?
Dohoda: Madaj príde na Jasnú zmerať steny na Jupol, cenu pošle do pi 25. 9.
📅 Kalendár: št 24. 9. 7:30 Jasná — Madaj meria steny ✅ (Outlook + Google)
👷 Úlohy (čaká na tvoje ok):
 1. Ďoďo — pustiť Madaja na stavbu, ukázať 2. a 3. NP — do št 24. 9.
 2. Roman — skontrolovať cenu od Madaja — pi 25. 9.
💬 Text pre Ďoďa (pošleš sám / do skupiny Jasná): „…“
✍️ Písomne potvrdiť? Návrh pre Madaja: „…“
Odpíš: ok · ok bez 2 · 2: <zmena> · zruš
```

- Otázky patria navrch (❓) a sú najviac 3.
- Sumu ukáž iba v riadku „Dohoda“ (je to súkromný chat s Romanom), nikdy v texte pre skupinu.
- Ak nie je čo schvaľovať (iba info alebo kontakt), posledný riadok vynechaj.

## 6. Text pre člena tímu alebo pre skupinu (Roman pošle sám)

```
[Jasná] Pustiť Madaja (Woodcote) na stavbu — meria steny na Jupol, ukázať 2. a 3. NP.
Kto: Ďoďo · Dokedy: št 24. 9. 7:30
Prečo: bez merania nepríde cena a maľby od 3. 10. nie sú potvrdené.
Hotovo = napíš „hotovo“ (číslo úlohy pridelí tracker).
```
Súrne úlohy začínajú `🔴 SÚRNE`. Nikdy do nich nepíš sumy. Mimo 6:30–19:30 a cez víkend pridaj: „(pošli ráno o 6:30)“.

## 7. Písomné potvrdenie dohody pre druhú stranu (pravidlo D4)

```
Dobrý deň, pán <priezvisko>,

potvrdzujem, na čom sme sa dohodli <telefonicky / cez WhatsApp> dňa <D. M.>:
- rozsah: <čo presne>
- cena: <suma> € bez DPH (<práca naviac / v rámci zmluvy>)
- termín: <kedy>

Prosím o krátke potvrdenie odpoveďou. Ďakujem.

S pozdravom
Roman Čižmár
Broers, s.r.o.
```
Klientovi vykaj, ak Roman nepovie inak. Partiám a známym tykaj podľa toho, ako sa píšu v správe.

## 8. Urgencia („kto mi dlhuje odpoveď“)

```
Dobrý deň, pán <priezvisko>, pripomínam <čo> z <D. M.> — potrebujeme to do <dátum>, inak <dôsledok: posun termínu / nevieme objednať>. Ďakujem, Roman Čižmár
```
