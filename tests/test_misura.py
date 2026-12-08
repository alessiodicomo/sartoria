"""Test di sartoria: lo script di misura trova i difetti noti e lascia in pace una pagina pulita."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
SCRIPT = RADICE / "skills" / "sartoria" / "scripts" / "misura.py"
sys.path.insert(0, str(SCRIPT.parent))

import misura  # noqa: E402


def lancia(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args], capture_output=True, text=True)


class Misura(unittest.TestCase):
    def test_prima_ha_strappi_ed_esce_con_errore(self):
        r = lancia(str(RADICE / "esempi" / "prima.html"), "--json")
        self.assertEqual(r.returncode, 1)
        dati = json.loads(r.stdout)
        livelli = [s[0] for s in dati["segnali"]]
        self.assertIn("strappo", livelli)
        testi = " ".join(s[1] for s in dati["segnali"])
        for atteso in ("focus tolto", "contrasto", "senza alt", "gradiente", "emoji"):
            self.assertIn(atteso, testi)

    def test_dopo_e_pulita(self):
        r = lancia(str(RADICE / "esempi" / "dopo.html"), "--json")
        self.assertEqual(r.returncode, 0, r.stdout)
        self.assertEqual(json.loads(r.stdout)["segnali"], [])

    def test_griglia(self):
        self.assertFalse(misura.fuori(8))
        self.assertFalse(misura.fuori(6))    # mezzo passo ammesso sotto i 12px
        self.assertTrue(misura.fuori(7))
        self.assertTrue(misura.fuori(14))    # sopra i 12px solo multipli di 4
        self.assertFalse(misura.fuori(2))

    def test_contrasto_wcag(self):
        self.assertAlmostEqual(misura.contrasto("#000000", "#ffffff"), 21.0, places=1)
        self.assertLess(misura.contrasto("#ffffff", "#facc15"), 1.6)

    def test_colori_normalizzati(self):
        self.assertEqual(misura.normalizza_colore("#FFF"), "#ffffff")
        self.assertEqual(misura.normalizza_colore("oklch(0.985  0 0)"), "oklch(0.985 0 0)")

    def test_cartamodello(self):
        r = lancia(str(RADICE / "esempi" / "dopo.html"), "--cartamodello")
        self.assertIn("# DESIGN.md", r.stdout)
        self.assertIn("#fbf7f0", r.stdout)


if __name__ == "__main__":
    unittest.main()
