#!/usr/bin/env python3
"""Zapisovateľ Broers — prevod slovenských výrazov času na presný dátum.

Dátum sa vždy počíta od času SPRÁVY (--od), nie od dneška:
„zajtra“ napísané včera je dnes.

Príklady:
  python datum.py "zajtra o pol ôsmej" --od "2026-09-23 14:05"
  python datum.py "budúcu stredu poobede" --od 23.9.2026 --json
  python datum.py --kalendar --od 2026-09-23

Výstup vždy obsahuje deň v týždni, aby Roman chybu videl hneď.
Návratový kód: 0 = rozpoznané, 2 = nerozpoznané (spýtaj sa Romana).
"""
from __future__ import annotations

import argparse
import calendar
import json
import re
import sys
import unicodedata
from datetime import date, datetime, timedelta

DNI = ["pondelok", "utorok", "streda", "štvrtok", "piatok", "sobota", "nedeľa"]
DNI_SKR = ["po", "ut", "st", "št", "pi", "so", "ne"]

MESIACE = {
    "januara": 1, "februara": 2, "marca": 3, "aprila": 4, "maja": 5, "juna": 6,
    "jula": 7, "augusta": 8, "septembra": 9, "oktobra": 10, "novembra": 11, "decembra": 12,
}
# „o pol ôsmej“ = 7:30, „o siedmej“ = 7:00
RADOVE = {
    "jednej": 1, "druhej": 2, "tretej": 3, "stvrtej": 4, "piatej": 5, "siestej": 6,
    "siedmej": 7, "osmej": 8, "deviatej": 9, "desiatej": 10, "jedenastej": 11, "dvanastej": 12,
}
# „štvrť na osem“ = 7:15, „tri štvrte na osem“ = 7:45
CISLA = {
    "jeden": 1, "jednu": 1, "jedna": 1, "dva": 2, "dve": 2, "tri": 3, "styri": 4, "pat": 5,
    "sest": 6, "sedem": 7, "osem": 8, "devat": 9, "desat": 10, "jedenast": 11, "dvanast": 12,
    "strnast": 14,
}

DEN_TVARY = [
    r"pondel(?:ok|ka|ku)", r"utor(?:ok|ka|ku)", r"stred(?:a|u|e|y)", r"stvrt(?:ok|ka|ku)",
    r"piat(?:ok|ka|ku)", r"sobot(?:a|u|e|y)", r"nedel(?:a|u|e|i)",
]

# Časť dňa → odhadovaná hodina. Poradie je dôležité („po obede“ pred „obed“).
CAST_DNA = [
    (r"\b(?:poobede|popoludni|poobedi|po obede|popoludnie)\b", 14, "poobede", True),
    (r"\b(?:podvecer|navecer)\b", 17, "podvečer", True),
    (r"\b(?:vecer|vecerom|veceri)\b", 18, "večer", True),
    (r"\b(?:v noci|nocou)\b", 22, "v noci", False),
    (r"\b(?:rano|zrana|nadranom|rana)\b", 7, "ráno", False),
    (r"\b(?:doobeda|dopoludnia|predpoludnim|dopoludnie)\b", 9, "doobeda", False),
    (r"\b(?:na obed|napoludnie|cez obed|okolo obeda|obed)\b", 12, "obed", False),
]

DEN_RELATIVNE = [
    (r"\bpredvcerom\b", -2, "predvčerom"),
    (r"\bvcera\b", -1, "včera"),
    (r"\b(?:dnes|dneska|dnesok)\b", 0, "dnes"),
    (r"\bpozajtra\b", 2, "pozajtra"),
    (r"\bzajtra\b", 1, "zajtra"),
]

_CISLO = r"(\d+|" + "|".join(CISLA) + r"|par)"
RE_POSUN = re.compile(
    r"\b(o|za|do)\s+(?:" + _CISLO + r"\s+)?"
    r"(dni|den|dna|dnoch|tyzden|tyzdne|tyzdnov|tyzdna|mesiac|mesiace|mesiacov|mesiaca"
    r"|hodinu|hodiny|hodin|minut|minuty)\b"
)
RE_ISO = re.compile(r"\b(\d{4})-(\d{2})-(\d{2})\b")
RE_DATUM_MESIAC = re.compile(r"\b(\d{1,2})\s*\.?\s*(" + "|".join(MESIACE) + r")(?:\s+(\d{4}))?\b")
RE_DATUM = re.compile(r"\b(\d{1,2})\s*\.\s*(\d{1,2})\s*\.(?:\s*(\d{4}|\d{2})\b)?")
RE_DATUM_LOMKA = re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{4}|\d{2}))?\b")
RE_ROZSAH = re.compile(
    r"\bod\s+(\d{1,2})(?:[:.](\d{2}))?\s*(?:h|hod)?\s*(?:do|-|–)\s*(\d{1,2})(?:[:.](\d{2}))?\s*(?:h|hod)?\b"
)
RE_POL = re.compile(r"\bpol\s+(" + "|".join(RADOVE) + r")\b")
RE_STVRT = re.compile(r"\b(tri\s*stvrte|stvrt)\s+na\s+(\d{1,2}|" + "|".join(CISLA) + r")\b")
RE_RADOVA = re.compile(r"\b(?:o|okolo|do|od)\s+(" + "|".join(RADOVE) + r")\b")
RE_HODINA = re.compile(r"\b(o|okolo|cca|do|od)\s+(\d{1,2})(?:[:.](\d{2}))?\s*(?:h|hod|hodine|hodiny)?\b")
# holé „12.10“ môže byť aj dátum — bez predložky berieme len dvojbodku
RE_HODINA_HOLA = re.compile(r"\b(\d{1,2}):(\d{2})\b")


def normalizuj(text: str) -> str:
    t = unicodedata.normalize("NFKD", text.lower().replace(" ", " "))
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", t).strip()


def _posledna_nedela(rok: int, mesiac: int) -> date:
    d = date(rok, mesiac, calendar.monthrange(rok, mesiac)[1])
    return d - timedelta(days=(d.weekday() - 6) % 7)


def posun_utc(dt: datetime) -> str:
    """Posun Bratislavy voči UTC pre miestny čas (+01:00 zima, +02:00 leto)."""
    try:
        from zoneinfo import ZoneInfo

        off = dt.replace(tzinfo=ZoneInfo("Europe/Bratislava")).utcoffset()
        hodiny = int(off.total_seconds() // 3600)
    except Exception:  # bez tzdata: pravidlo EÚ (posledná nedeľa marca/októbra)
        leto_od = datetime.combine(_posledna_nedela(dt.year, 3), datetime.min.time()).replace(hour=2)
        leto_do = datetime.combine(_posledna_nedela(dt.year, 10), datetime.min.time()).replace(hour=3)
        hodiny = 2 if leto_od <= dt < leto_do else 1
    return f"+{hodiny:02d}:00"


def teraz() -> datetime:
    try:
        from zoneinfo import ZoneInfo

        return datetime.now(ZoneInfo("Europe/Bratislava")).replace(tzinfo=None, second=0, microsecond=0)
    except Exception:
        return datetime.now().replace(second=0, microsecond=0)


def nacitaj_od(hodnota: str | None) -> datetime:
    if not hodnota or hodnota.strip().lower() in ("teraz", "dnes"):
        return teraz()
    h = re.sub(r"\s+", " ", hodnota.strip().replace("T", " "))
    h = re.sub(r"(?<=\d)\.\s+(?=\d)", ".", h)  # „23. 9. 2026“ → „23.9.2026“
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d", "%d.%m.%Y %H:%M", "%d.%m.%Y"):
        try:
            return datetime.strptime(h, fmt)
        except ValueError:
            pass
    raise SystemExit(f"Nerozumiem --od: {hodnota!r} (použi napr. 2026-09-23 14:05)")


def fmt_den(d: date) -> str:
    return f"{DNI_SKR[d.weekday()]} {d.day}. {d.month}. {d.year}"


def _datum_alebo_none(rok: int, mesiac: int, den: int) -> date | None:
    try:
        return date(rok, mesiac, den)
    except ValueError:
        return None


def _dopln_rok(den: int, mesiac: int, rok: str | None, ref: date) -> date | None:
    if rok:
        r = int(rok)
        return _datum_alebo_none(r + 2000 if r < 100 else r, mesiac, den)
    d = _datum_alebo_none(ref.year, mesiac, den)
    if d and d < ref - timedelta(days=60):  # „5.1.“ napísané v decembri = budúci rok
        d = _datum_alebo_none(ref.year + 1, mesiac, den)
    return d


def _cislo(slovo: str | None) -> tuple[int, bool]:
    if slovo is None:
        return 1, False
    if slovo == "par":
        return 3, True
    if slovo.isdigit():
        return int(slovo), False
    return CISLA[slovo], False


def rozpoznaj(vyraz: str, od: datetime) -> dict | None:
    t = f" {normalizuj(vyraz)} "
    ref = od.date()
    nejasne: list[str] = []
    poznamky: list[str] = []
    odhad = False
    termin = False

    def zmaz(m: re.Match) -> None:
        nonlocal t
        t = t[: m.start()] + " " * (m.end() - m.start()) + t[m.end():]

    # 1) posun „o týždeň“, „za 3 dni“, „do 3 dní“, „o hodinu“
    posun_dni = None
    posun_min = None
    m = RE_POSUN.search(t)
    if m:
        predlozka, pocet_slovo, jednotka = m.groups()
        pocet, par = _cislo(pocet_slovo)
        odhad |= par
        if predlozka == "do":
            termin = True
        if jednotka.startswith(("den", "dn", "dni")):
            posun_dni = pocet
        elif jednotka.startswith("tyzd"):
            posun_dni = 7 * pocet
        elif jednotka.startswith("mesia"):
            posun_dni = 30 * pocet
            odhad = True
            poznamky.append("mesiac počítaný ako 30 dní")
        elif jednotka.startswith("hodin"):
            posun_min = 60 * pocet
        else:
            posun_min = pocet
        zmaz(m)

    # 2) presný dátum
    datum = None
    for rx in (RE_ISO, RE_DATUM_MESIAC, RE_DATUM, RE_DATUM_LOMKA):
        for m in rx.finditer(t):
            g = m.groups()
            if rx is RE_ISO:
                d = _datum_alebo_none(int(g[0]), int(g[1]), int(g[2]))
            elif rx is RE_DATUM_MESIAC:
                d = _dopln_rok(int(g[0]), MESIACE[g[1]], g[2], ref)
            else:
                d = _dopln_rok(int(g[0]), int(g[1]), g[2], ref)
            if d:
                datum = d
                zmaz(m)
                break
        if datum:
            break

    # 3) čas
    hod = minuta = None
    koniec = None
    m = RE_ROZSAH.search(t)
    if m:
        h1, m1, h2, m2 = m.groups()
        if int(h1) < 24 and int(h2) < 24:
            hod, minuta = int(h1), int(m1 or 0)
            koniec = (int(h2), int(m2 or 0))
            zmaz(m)
    if hod is None and (m := RE_POL.search(t)):
        hod, minuta = RADOVE[m.group(1)] - 1, 30
        zmaz(m)
    if hod is None and (m := RE_STVRT.search(t)):
        ciel = m.group(2)
        n = int(ciel) if ciel.isdigit() else CISLA[ciel]
        hod, minuta = n - 1, (45 if m.group(1).startswith("tri") else 15)
        zmaz(m)
    if hod is None and (m := RE_RADOVA.search(t)):
        hod, minuta = RADOVE[m.group(1)], 0
        termin |= m.group(0).startswith("do ")
        zmaz(m)
    if hod is None:
        for m in RE_HODINA.finditer(t):
            if int(m.group(2)) < 24 and int(m.group(3) or 0) < 60:
                hod, minuta = int(m.group(2)), int(m.group(3) or 0)
                termin |= m.group(1) == "do"
                zmaz(m)
                break
    if hod is None:
        for m in RE_HODINA_HOLA.finditer(t):
            if int(m.group(1)) < 24 and int(m.group(2)) < 60:
                hod, minuta = int(m.group(1)), int(m.group(2))
                zmaz(m)
                break

    # 4) časť dňa
    cast = None
    for rx, h, nazov, popoludnie in CAST_DNA:
        if re.search(rx, t):
            cast = (h, nazov, popoludnie)
            break
    if cast:
        h, nazov, popoludnie = cast
        if hod is None:
            hod, minuta = h, 0
            odhad = True
            poznamky.append(f"čas je odhad ({nazov} = {h}:00)")
        elif popoludnie and hod < 12:
            hod += 12
        elif nazov == "večer" and hod < 12:
            hod += 12
    elif hod is not None and 1 <= hod <= 5 and koniec is None:
        nejasne.append(f"„{hod}“ bez časti dňa — počítam {hod + 12}:{minuta:02d}; ak je to ráno, je to {hod}:{minuta:02d}")
        hod += 12
    if koniec and cast and cast[2] and koniec[0] < 12:
        koniec = (koniec[0] + 12, koniec[1])

    # 5) dnes / zajtra / pozajtra / včera
    rel = None
    for rx, posun, nazov in DEN_RELATIVNE:
        if re.search(rx, t):
            rel = (posun, nazov)
            t = re.sub(rx, " ", t)
            break

    # 6) deň v týždni
    den_tyzdna = None
    modifikator = None
    for i, tvar in enumerate(DEN_TVARY):
        m = re.search(r"\b" + tvar + r"\b", t)
        if m:
            den_tyzdna = i
            pred = t[max(0, m.start() - 30): m.start()]
            if re.search(r"\b(?:buduc\w*|dalsi\w*)\s+(?:(?:v|vo|na|do)\s+)?$", pred) or re.search(
                r"\b(?:buduci|dalsi) tyzden\b|\bbuduceho tyzdna\b|\bna buduci tyzden\b", t
            ):
                modifikator = "budúci"
            elif re.search(r"\b(?:tento|tuto|tato|toto|tohto|teraz v|teraz vo)\s+(?:(?:v|vo)\s+)?$", pred):
                modifikator = "tento"
            elif re.search(r"\bminul\w*\s+$", pred) or "minuly tyzden" in t:
                modifikator = "minulý"
            if re.search(r"\bdo\s+$", pred):
                termin = True
            break

    tyzden_pondelok = ref - timedelta(days=ref.weekday())

    def den_v_tyzdni(wd: int) -> date:
        if modifikator == "budúci":
            d = tyzden_pondelok + timedelta(days=7 + wd)
            najblizsi = ref + timedelta(days=((wd - ref.weekday()) % 7) or 7)
            if najblizsi != d:
                nejasne.append(f"„budúci {DNI[wd]}“ môže znamenať aj {fmt_den(najblizsi)} — over")
            return d
        if modifikator == "tento":
            d = tyzden_pondelok + timedelta(days=wd)
            if d < ref:
                nejasne.append(f"„tento {DNI[wd]}“ už bol ({fmt_den(d)}) — ide o minulosť?")
            return d
        if modifikator == "minulý":
            return tyzden_pondelok - timedelta(days=7) + timedelta(days=wd)
        delta = (wd - ref.weekday()) % 7
        if delta == 0:
            delta = 7
            nejasne.append(
                f"správa je zo dňa {DNI[wd]} — „{DNI[wd]}“ môže byť aj dnes ({fmt_den(ref)}); počítam o týždeň"
            )
        return ref + timedelta(days=delta)

    # 7) poskladanie dátumu
    d = None
    zdroj = None
    if datum:
        d, zdroj = datum, "dátum"
        if den_tyzdna is not None and datum.weekday() != den_tyzdna:
            nejasne.append(f"{datum.day}. {datum.month}. je {DNI[datum.weekday()]}, nie {DNI[den_tyzdna]} — over")
        if rel and ref + timedelta(days=rel[0]) != datum:
            nejasne.append(f"„{rel[1]}“ je {fmt_den(ref + timedelta(days=rel[0]))}, ale dátum je {fmt_den(datum)} — over")
    elif rel:
        d, zdroj = ref + timedelta(days=rel[0]), rel[1]
        if den_tyzdna is not None and d.weekday() != den_tyzdna:
            nejasne.append(f"„{rel[1]}“ je {DNI[d.weekday()]} {d.day}. {d.month}., nie {DNI[den_tyzdna]} — over")
    elif den_tyzdna is not None:
        d, zdroj = den_v_tyzdni(den_tyzdna), DNI[den_tyzdna]
    elif posun_dni is not None:
        d, zdroj = ref + timedelta(days=posun_dni), "posun"
    elif posun_min is not None:
        cas = od + timedelta(minutes=posun_min)
        d, hod, minuta, zdroj = cas.date(), cas.hour, cas.minute, "posun"
    elif re.search(r"\b(?:koniec|konci|konca)\s+(?:tohto\s+)?tyzdna\b", t):
        d = tyzden_pondelok + timedelta(days=4)
        if d < ref:
            d += timedelta(days=7)
        zdroj, odhad, termin = "koniec týždňa", True, True
        poznamky.append("koniec týždňa = piatok")
    elif re.search(r"\bzaciat\w*\s+(?:buduceho\s+)?tyzdna\b", t):
        d = tyzden_pondelok + timedelta(days=7)
        zdroj, odhad = "začiatok týždňa", True
        poznamky.append("začiatok týždňa = pondelok")
    elif re.search(r"\b(?:buduci|dalsi) tyzden\b|\bbuduceho tyzdna\b", t):
        d = tyzden_pondelok + timedelta(days=7)
        zdroj, odhad = "budúci týždeň", True
        nejasne.append("len „budúci týždeň“, deň neurčený — počítam pondelok")
    elif re.search(r"\bvikend\w*\b", t):
        d = ref + timedelta(days=(5 - ref.weekday()) % 7)
        zdroj, odhad = "víkend", True
        poznamky.append("víkend = sobota")
    elif re.search(r"\b(?:koniec|konci|konca)\s+(?:tohto\s+)?mesiaca\b", t):
        d = date(ref.year, ref.month, calendar.monthrange(ref.year, ref.month)[1])
        zdroj, termin = "koniec mesiaca", True
        if d.weekday() >= 5:
            prac = d - timedelta(days=d.weekday() - 4)
            poznamky.append(f"koniec mesiaca je {DNI[d.weekday()]} — posledný pracovný deň je {fmt_den(prac)}")
    elif re.search(r"\b(?:buduci|dalsi) mesiac\b|\bzaciat\w*\s+(?:buduceho\s+)?mesiaca\b", t):
        r, mes = (ref.year + 1, 1) if ref.month == 12 else (ref.year, ref.month + 1)
        d = date(r, mes, 1)
        zdroj, odhad = "budúci mesiac", True
        nejasne.append("len mesiac, deň neurčený — počítam 1. deň mesiaca")
    elif hod is not None:
        d, zdroj = ref, "len čas"
        if (hod, minuta) <= (od.hour, od.minute):
            nejasne.append(f"{hod}:{minuta:02d} bez dňa a správa je z {od.hour}:{od.minute:02d} — myslí sa zajtra?")

    if d is None:
        return None

    if posun_dni is not None and zdroj != "posun":  # „v piatok o týždeň“
        d += timedelta(days=posun_dni)
    if termin:
        poznamky.append("termín („do …“) — dokedy má byť hotové")

    rozdiel = (d - ref).days
    if rozdiel < 0:
        poznamky.append(f"dátum je v minulosti ({-rozdiel} d pred správou)")

    text = fmt_den(d)
    iso = d.isoformat()
    cas_txt = None
    koniec_txt = None
    if hod is not None:
        if hod > 23:
            hod -= 12
        cas_txt = f"{hod}:{minuta:02d}"
        text += f" o {cas_txt}"
        dt = datetime.combine(d, datetime.min.time()).replace(hour=hod, minute=minuta)
        iso = dt.strftime("%Y-%m-%dT%H:%M:00") + posun_utc(dt)
        if koniec:
            koniec_txt = f"{koniec[0]}:{koniec[1]:02d}"
            text += f"–{koniec_txt}"

    istota = "nejasne" if nejasne else ("odhad" if odhad else "presne")
    if hod is None:
        poznamky.append("čas neuvedený")

    return {
        "vstup": vyraz,
        "od": f"{fmt_den(ref)} {od.hour}:{od.minute:02d}",
        "datum": d.isoformat(),
        "cas": cas_txt,
        "koniec": koniec_txt,
        "den": DNI[d.weekday()],
        "text": text,
        "iso": iso,
        "dni_od_spravy": rozdiel,
        "termin": termin,
        "istota": istota,
        "nejasne": nejasne,
        "poznamky": poznamky,
        "podla": zdroj,
    }


def kalendar(od: datetime, dni: int = 14) -> str:
    riadky = []
    for i in range(-1, dni):
        d = od.date() + timedelta(days=i)
        znacka = {-1: "  ← včera", 0: "  ← deň správy", 1: "  ← zajtra"}.get(i, "")
        tyzden = f"  (týždeň {d.isocalendar()[1]})" if d.weekday() == 0 or i == -1 else ""
        riadky.append(f"{fmt_den(d)}{znacka}{tyzden}")
    return "\n".join(riadky)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description="Slovenský výraz času → presný dátum (od času správy).")
    p.add_argument("vyraz", nargs="?", help="napr. „zajtra o pol ôsmej“, „budúcu stredu“, „24.9. o 7:30“")
    p.add_argument("--od", help="čas správy, napr. „2026-09-23 14:05“ alebo „23.9.2026 14:05“ (predvolené: teraz)")
    p.add_argument("--json", action="store_true", help="výstup ako JSON")
    p.add_argument("--kalendar", action="store_true", help="vypíš 2 týždne od dňa správy s dňami v týždni")
    a = p.parse_args(argv)

    od = nacitaj_od(a.od)
    if a.kalendar:
        print(kalendar(od))
        if not a.vyraz:
            return 0
    if not a.vyraz:
        p.error("chýba výraz (alebo použi --kalendar)")

    v = rozpoznaj(a.vyraz, od)
    if v is None:
        if a.json:
            print(json.dumps({"vstup": a.vyraz, "chyba": "nerozpoznané"}, ensure_ascii=False))
        else:
            print(f"NEROZPOZNANÉ: „{a.vyraz}“ — spýtaj sa Romana na presný dátum.")
        return 2
    if a.json:
        print(json.dumps(v, ensure_ascii=False, indent=2))
    else:
        print(f"{v['text']}  [{v['istota']}]")
        print(f"ISO: {v['iso']}")
        print(f"od správy: {v['dni_od_spravy']:+d} d (správa: {v['od']})")
        for n in v["nejasne"]:
            print(f"! nejasné: {n}")
        for n in v["poznamky"]:
            print(f"- {n}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
