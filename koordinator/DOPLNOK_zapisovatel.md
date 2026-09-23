# Doplnok pre koordinátora: zapisovateľ (dohody z telefónu)

**Pre koho:** okno „Koordinátor“ na Romanovom PC a Claude úlohy `koordinator-rano`, `koordinator-vecer`, `koordinator-plan-tyzdna` a ranný beh Knihy rozhodnutí.
**Stav:** NÁVRH. Platí až po Romanovom „doplnok ok“, potom ho zapíš do riadiaceho plánu (kap. 3.3, 3.6, 16/5) a do `PRAVIDLA_PRE_OKNA.md` (pravidlo 7, kto čo robí).
**Ako ho použiť:** Roman otvorí okno Koordinátor a napíše „zapracuj doplnok zapisovateľa“ + vloží tento text.

## Prečo

Riadiaci plán, kap. 16, diera č. 5: *„Koordinátor nevidí polovicu firmy. WhatsApp a telefón (Romanov hlavný kanál s klientmi) nie sú zachytené; rozhodnutia z hovorov sa strácajú.“*
Zapisovateľ je skill v Claude appke (`broers-zapisovatel`), nezávislý od PC. Roman mu z telefónu pošle screenshot alebo skopírovanú správu a zapisovateľ:
- zapíše dohodu do `Poznamky_Roman\Zapisovatel_dohody_RRRR-MM.md`,
- založí termíny v Outlooku a kópiu v Google kalendári,
- úlohy pre ľudí zaradí do fronty `Poznamky_Roman\Zapisovatel_do_trackera.csv` (stĺpce trackera, stav `návrh` → po Romanovom „ok“ `schválené`),
- nové kontakty zapíše do `Poznamky_Roman\Zapisovatel_kontakty.md`.

Do trackera, do Knihy rozhodnutí ani do registra ponúk zapisovateľ **nezapisuje**. To ostáva na koordinátorovi, ktorý to robí so zálohou.

## Čo pribudne koordinátorovi

### 1. Fronta do trackera (ráno 6:45 a večer 18:55)
1. Načítaj `Zapisovatel_do_trackera.csv` (UTF-8, oddeľovač `;`).
2. Riadky so `stav=schválené`:
   - `kam=tracker` → pridaj do `tracker-otvorenych-uloh.xlsx`. Pred zápisom sprav zálohu `_zaloha_tracker_<dátum>_pred-zapisovatel.xlsx`, zapisuj cez openpyxl a po zápise over, že sa súbor dá načítať. Stĺpce prevezmi 1:1 (Projekt, Lokalita/Objekt, Úloha, Status, Priorita, Termín, Vlastník, Zdroj, Práca naviac). Potom spusti `zadanie_porady.py`, číslo N zapíš do `cislo_v_trackeri` a `stav` zmeň na `zapísané`.
   - `kam=register_ponuk` → riadok v `Projekty\_REGISTER_ponuk.csv` (typ, klient, kontakt, ďalší krok; sumu doplň z denníka podľa `id`), potom `stav=zapísané`.
   - `kam=etapy` → `~\.broers\koordinator\etapy.csv`, potom `stav=zapísané`.
3. `Priorita=URGENT` sa riadi kap. 7 (max 5 súrnych za deň spolu s koordinátorovými). Ak už je limit plný, riadok ide do panelu ako „čaká na Romana: súrne nad limit“.
4. Riadky so `stav=návrh` staršie ako 2 pracovné dni daj do panelu, sekcia „Čaká na teba“, ako „Zapisovateľ: N úloh čaká na ok“ (pripomeň najviac raz denne).
5. Vlastník, ktorého tracker nepozná → `PRIRADIŤ` + poznámka.
6. CSV zapisuj späť celé (UTF-8, `;`) a iba stĺpce `stav` a `cislo_v_trackeri`. Ostatné stĺpce patria zapisovateľovi.

### 2. Riadiaci panel (ráno) a večerná bilancia
- V sekcii „Telegram“ alebo pod ňou pribudne riadok **„Z telefónu (zapisovateľ)“**: počet nových dohôd za posledný deň, počet otvorených a záznamy `čaká sa na odpoveď` staršie ako 3 pracovné dni (kto, čo, odkedy).
- Večer ⚠️, ak záznam typu `Peniaze/cena` alebo `práca naviac` nemá písomné potvrdenie (pravidlo D4).

### 3. Kniha rozhodnutí (ranný beh 5:30)
Pridaj zdroj `Poznamky_Roman\Zapisovatel_dohody_RRRR-MM.md` (aktuálny mesiac, pri prvom behu v mesiaci aj minulý): záznamy s typom `Rozhodnutie` a `Peniaze/cena` od posledného behu. Zdroj v knihe: „zapisovateľ Z-…“.

### 4. Plán týždňa (štvrtok)
- Sekcia „Klient a komunikácia“: čo sme cez telefón sľúbili tento týždeň (záznamy z denníka po zákazkách).
- Kniha návykov: návyk N20 doplniť o „WhatsApp/SMS dohoda → screenshot zapisovateľovi v Claude appke do 1 hodiny“. Meranie: počet záznamov v denníku za týždeň vs. počet zmienok „dohodol som…“ v Telegrame.

### 5. Čo koordinátor NErobí (pravidlo 7, nerob prácu dvakrát)
- Nezakladá kalendár pre záznamy, ktoré majú v denníku `Kalendár: … ✅`.
- Nemení denník zapisovateľa. Stav záznamu mení iba zapisovateľ na Romanov povel.
- Screenshoty z WhatsAppu, ktoré prídu Telegram botovi, rieši ako doteraz (zber). Ak ide o dohodu, pošle ju Romanovi s poznámkou „pošli zapisovateľovi“ a sám ju nezapisuje.

## Riadok do riadiaceho plánu, kap. 16 (po „doplnok ok“)
| 5 | … | … | **Zapisovateľ zavedený DD. MM. 2026** (skill `broers-zapisovatel` v Claude appke; fronta `Zapisovatel_do_trackera.csv` → tracker cez koordinátora) | Roman, koordinátor | 1 |
