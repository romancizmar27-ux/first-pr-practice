"""dist/broers-zapisovatel.zip musí sedieť so skillom (inak: python nastroje/zabal_skill.py)."""
import sys
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "nastroje"))

import zabal_skill  # noqa: E402


class ZipJeAktualny(unittest.TestCase):
    def test_zip_sedi_so_skillom(self):
        self.assertTrue(zabal_skill.CIEL.exists(), "chýba dist/broers-zapisovatel.zip — spusti nastroje/zabal_skill.py")
        with zipfile.ZipFile(zabal_skill.CIEL) as z:
            v_zipe = {n: z.read(n) for n in z.namelist()}
        self.assertEqual(v_zipe, dict(zabal_skill.obsah()), "zip je zastaraný — spusti nastroje/zabal_skill.py")

    def test_skill_ma_hlavicku(self):
        text = (zabal_skill.SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\nname: broers-zapisovatel\ndescription: "))


if __name__ == "__main__":
    unittest.main()
