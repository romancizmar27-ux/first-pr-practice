# Zapisovateľ Broers — dohody z telefónu

Dohody z WhatsAppu, SMS a telefonátov sa doteraz nikde nezapisovali, preto ich koordinátor nevidel (riadiaci plán, kap. 16, diera č. 5). **Zapisovateľ** to rieši takto:

1. Na telefóne spravíš **screenshot** konverzácie alebo **skopíruješ správy** (prípadne len napíšeš „dohodol som sa s X, že…“).
2. Pošleš to do **Claude appky**.
3. Zapisovateľ:
   - **zapíše dohodu:** kto, čo, kde, kedy, za koľko, s doslovným citátom,
   - **dá termíny do kalendára:** Outlook + kópia v Google (bez pozvánok pre iných),
   - **rozdelí úlohy** správnym ľuďom (Ďoďo, Zdeno, Aďo, Kristínka, Fany…) cez frontu, ktorú koordinátor zapíše do trackera,
   - **uloží nové kontakty**,
   - **pripraví texty**, ktoré pošleš sám: správu do skupiny, písomné potvrdenie klientovi, urgenciu,
   - **vráti ti krátke zhrnutie**. Odpíšeš `ok`, `ok bez 2`, `2: <zmena>` alebo `zruš`.

Nikomu mimo firmy sám nepíše. Sumy nedáva do skupín a do trackera nezapisuje priamo.

## Ako ho zapnúť

**V Claude appke / na claude.ai** (odporúčané, funguje aj bez PC):
1. Stiahni [`dist/broers-zapisovatel.zip`](dist/broers-zapisovatel.zip).
2. Na claude.ai otvor Nastavenia → Capabilities (Skills) → nahraj zip. V Cowork môžeš aj napísať „ulož tento skill“ a priložiť zip.
3. Musia byť zapnuté konektory **Microsoft 365** (OneDrive a Outlook) a **Google Calendar**.

**V Claude Code** v tomto repozitári sa skill načíta sám z `.claude/skills/broers-zapisovatel/`.

**Koordinátor na PC:** aby koordinátor preberal úlohy z fronty do trackera, otvor okno Koordinátor a vlož mu [`koordinator/DOPLNOK_zapisovatel.md`](koordinator/DOPLNOK_zapisovatel.md) („zapracuj doplnok zapisovateľa“). Kým to neurobíš, úlohy sa zbierajú vo fronte a nič sa nestratí.

## Čo mu môžeš písať

| Napíšeš | Stane sa |
|---|---|
| screenshot / skopírované správy | zápis + kalendár + návrh úloh + zhrnutie |
| „dohodol som sa s Madajom, že príde vo štvrtok o 7:30“ | to isté bez screenshotu |
| `ok` · `ok bez 2` · `2: Aďo namiesto Ďoďa` · `zruš 2` | schváli, upraví alebo zruší body zo zhrnutia |
| „čo mám dohodnuté s Leporisom?“ | všetky dohody s ním: dátum, čo, stav |
| „čo je otvorené?“ / „kto mi dlhuje odpoveď?“ | otvorené veci podľa termínu, návrh urgencie |
| „prehľad týždňa“ | dohody tohto týždňa podľa zákaziek |
| „pripomeň mi v piatok zavolať Hartlovi“ | 15-minútová pripomienka v kalendári |
| „potvrď to písomne“ | návrh mailu alebo správy pre druhú stranu (pošleš sám) |

## Kam zapisuje (OneDrive → `Poznamky_Roman`)

| Súbor | Obsah |
|---|---|
| `Zapisovatel_dohody_RRRR-MM.md` | denník dohôd, jeden súbor na mesiac, najnovšie hore |
| `Zapisovatel_do_trackera.csv` | fronta úloh pre koordinátora (`návrh` → `schválené` → `zapísané`) |
| `Zapisovatel_kontakty.md` | kontakty zo správ |

## Čo je v repozitári

```
.claude/skills/broers-zapisovatel/
  SKILL.md                      postup zapisovateľa (čo robí, čo nikdy, povely)
  references/tim-a-smerovanie.md kto čo rieši, presné názvy zákaziek a vlastníkov z trackera, HORÍ
  references/formaty.md         formát denníka, fronty, kalendára, zhrnutia a textov
  scripts/datum.py              „v stredu o pol ôsmej“ → presný dátum od času správy
  sablony/                      prázdne súbory pre OneDrive
koordinator/DOPLNOK_zapisovatel.md  čo pribudne koordinátorovi na PC
nastroje/zabal_skill.py         zbalí skill do dist/broers-zapisovatel.zip
tests/                          testy (dátumy, aktuálnosť zipu)
```

## Pre vývoj

```
python -m unittest discover -s tests -v      # testy
python nastroje/zabal_skill.py               # po každej zmene skillu znova zbaliť zip
python .claude/skills/broers-zapisovatel/scripts/datum.py "budúcu stredu poobede" --od "2026-09-23 14:05"
```
