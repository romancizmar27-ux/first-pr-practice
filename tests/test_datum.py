"""Testy pre .claude/skills/broers-zapisovatel/scripts/datum.py

Spustenie:  python -m unittest discover -s tests -v
"""
import sys
import unittest
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".claude/skills/broers-zapisovatel/scripts"))

import datum  # noqa: E402

# streda 23. 9. 2026 14:05
SPRAVA = datetime(2026, 9, 23, 14, 5)


def r(vyraz, od=SPRAVA):
    return datum.rozpoznaj(vyraz, od)


class RelativneDni(unittest.TestCase):
    def test_zajtra_pozajtra_vcera(self):
        self.assertEqual(r("zajtra")["datum"], "2026-09-24")
        self.assertEqual(r("pozajtra")["datum"], "2026-09-25")
        self.assertEqual(r("včera")["datum"], "2026-09-22")
        self.assertEqual(r("dnes")["datum"], "2026-09-23")

    def test_pocita_sa_od_casu_spravy_nie_od_dneska(self):
        # „zajtra“ napísané v pondelok 21. 9. je utorok 22. 9.
        self.assertEqual(r("zajtra", datetime(2026, 9, 21, 18, 0))["datum"], "2026-09-22")

    def test_bez_diakritiky(self):
        self.assertEqual(r("zajtra o pol osmej")["iso"], "2026-09-24T07:30:00+02:00")

    def test_posuny(self):
        self.assertEqual(r("o týždeň")["datum"], "2026-09-30")
        self.assertEqual(r("za 3 dni")["datum"], "2026-09-26")
        self.assertEqual(r("o dva týždne")["datum"], "2026-10-07")
        v = r("do 3 dní")
        self.assertEqual(v["datum"], "2026-09-26")
        self.assertTrue(v["termin"])
        self.assertEqual(r("za pár dní")["istota"], "odhad")

    def test_o_hodinu(self):
        self.assertEqual(r("o hodinu")["cas"], "15:05")


class DniVTyzdni(unittest.TestCase):
    def test_najblizsi_den(self):
        self.assertEqual(r("v piatok")["datum"], "2026-09-25")
        self.assertEqual(r("v pondelok")["datum"], "2026-09-28")

    def test_ten_isty_den_je_nejasny(self):
        v = r("v stredu")
        self.assertEqual(v["datum"], "2026-09-30")
        self.assertEqual(v["istota"], "nejasne")

    def test_buduci(self):
        v = r("budúcu stredu")
        self.assertEqual(v["datum"], "2026-09-30")
        self.assertEqual(v["nejasne"], [])
        # v pondelok 21. 9. je „budúca streda“ 30. 9., ale môže znamenať aj 23. 9.
        v = r("budúcu stredu", datetime(2026, 9, 21, 9, 0))
        self.assertEqual(v["datum"], "2026-09-30")
        self.assertEqual(v["istota"], "nejasne")
        self.assertEqual(r("budúci týždeň v utorok")["datum"], "2026-09-29")

    def test_tento(self):
        self.assertEqual(r("tento piatok")["datum"], "2026-09-25")
        self.assertEqual(r("tento pondelok")["istota"], "nejasne")  # už bol

    def test_do_piatku_je_termin(self):
        v = r("do piatku")
        self.assertEqual(v["datum"], "2026-09-25")
        self.assertTrue(v["termin"])

    def test_piatej_nie_je_piatok(self):
        v = r("zajtra o pol piatej")
        self.assertEqual(v["datum"], "2026-09-24")
        # 4:30 bez časti dňa → počíta 16:30 a pýta sa
        self.assertEqual(v["cas"], "16:30")
        self.assertEqual(v["istota"], "nejasne")


class PresnyDatum(unittest.TestCase):
    def test_formaty(self):
        for vyraz in ("24.9.", "24. 9.", "24.9.2026", "24. septembra", "2026-09-24", "24/9"):
            with self.subTest(vyraz=vyraz):
                self.assertEqual(r(vyraz)["datum"], "2026-09-24")

    def test_rok_sa_preklopi(self):
        self.assertEqual(r("5.1.", datetime(2026, 12, 20, 10, 0))["datum"], "2027-01-05")
        # nedávna minulosť ostáva v tomto roku
        self.assertEqual(r("15.9.")["datum"], "2026-09-15")

    def test_nesedi_den_v_tyzdni(self):
        v = r("v stredu 24.9.")
        self.assertEqual(v["datum"], "2026-09-24")
        self.assertEqual(v["istota"], "nejasne")
        self.assertIn("štvrtok", v["nejasne"][0])

    def test_nesedi_zajtra_a_den(self):
        self.assertEqual(r("zajtra v piatok")["istota"], "nejasne")

    def test_hola_bodka_nie_je_cas(self):
        self.assertIsNone(r("12.10"))


class Cas(unittest.TestCase):
    def test_pol_stvrt_tristvrte(self):
        self.assertEqual(r("zajtra o pol ôsmej")["cas"], "7:30")
        self.assertEqual(r("zajtra štvrť na osem")["cas"], "7:15")
        self.assertEqual(r("zajtra tri štvrte na osem")["cas"], "7:45")
        self.assertEqual(r("zajtra o siedmej")["cas"], "7:00")

    def test_cast_dna(self):
        self.assertEqual(r("zajtra večer o 7")["cas"], "19:00")
        self.assertEqual(r("v piatok poobede o 2")["cas"], "14:00")
        self.assertEqual(r("zajtra ráno o 6")["cas"], "6:00")
        v = r("zajtra ráno")
        self.assertEqual(v["cas"], "7:00")
        self.assertEqual(v["istota"], "odhad")

    def test_mala_hodina_bez_casti_dna(self):
        v = r("zajtra o 5")
        self.assertEqual(v["cas"], "17:00")
        self.assertEqual(v["istota"], "nejasne")

    def test_rozsah(self):
        v = r("zajtra od 7 do 15:30")
        self.assertEqual((v["cas"], v["koniec"]), ("7:00", "15:30"))

    def test_o_2_dni_nie_je_cas(self):
        v = r("o 2 dni")
        self.assertEqual(v["datum"], "2026-09-25")
        self.assertIsNone(v["cas"])

    def test_cas_bez_dna_uz_presiel(self):
        self.assertEqual(r("o 8:00")["istota"], "nejasne")

    def test_zimny_cas(self):
        self.assertEqual(r("2.11. o 7:00")["iso"], "2026-11-02T07:00:00+01:00")


class TyzdneAMesiace(unittest.TestCase):
    def test_frazy(self):
        self.assertEqual(r("koniec týždňa")["datum"], "2026-09-25")
        self.assertEqual(r("začiatkom budúceho týždňa")["datum"], "2026-09-28")
        self.assertEqual(r("budúci týždeň")["datum"], "2026-09-28")
        self.assertEqual(r("cez víkend")["datum"], "2026-09-26")
        self.assertEqual(r("do konca mesiaca")["datum"], "2026-09-30")

    def test_koniec_mesiaca_cez_vikend(self):
        v = r("koniec mesiaca", datetime(2026, 10, 5, 9, 0))  # 31. 10. 2026 je sobota
        self.assertEqual(v["datum"], "2026-10-31")
        self.assertTrue(any("pi 30. 10. 2026" in p for p in v["poznamky"]))


class Nerozpoznane(unittest.TestCase):
    def test_nic(self):
        self.assertIsNone(r("keď bude čas"))

    def test_navratovy_kod(self):
        self.assertEqual(datum.main(["nikdy", "--od", "2026-09-23 14:05"]), 2)
        self.assertEqual(datum.main(["zajtra", "--od", "23. 9. 2026 14:05"]), 0)


if __name__ == "__main__":
    unittest.main()
