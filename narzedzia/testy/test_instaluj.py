"""Testy instalatora i profilu: wszystko w udawanym katalogu domowym (`--dom`), prawdziwy dom nietknięty."""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

NARZEDZIA = Path(__file__).resolve().parent.parent
INSTALUJ = NARZEDZIA / "instaluj.py"
ODPOWIEDZI = ("jezyk: pl\npoziom: poczatkujacy\nzwracanie: Ala\nsamodzielnosc: sam\n"
              "subskrypcja: {dostawca: claude, plan: pro}\ngithub: ala-test\n")


def instaluj(dom: Path, *args: str, stdin: str = "") -> subprocess.CompletedProcess:
    env = {k: v for k, v in os.environ.items() if k != "CYBERIADA_DOM"}
    return subprocess.run([sys.executable, "-X", "utf8", str(INSTALUJ), "--dom", str(dom), *args], input=stdin,
                          capture_output=True, text=True, encoding="utf-8", env=env)


class TestInstaluj(unittest.TestCase):
    def setUp(self) -> None:
        self._t = tempfile.TemporaryDirectory()
        self.addCleanup(self._t.cleanup)
        self.tmp = Path(self._t.name)
        self.dom = self.tmp / "dom"
        self.odp = self.tmp / "odp.yaml"
        self.odp.write_text(ODPOWIEDZI, encoding="utf-8")

    def sprawdz_uklad(self) -> None:
        p = self.dom / ".cyberiada"
        for n in ("profil.yaml", "preferencje.md", "projekty.yaml"):
            self.assertTrue((p / n).is_file(), n)
        rules = self.dom / ".claude" / "rules"
        self.assertTrue(rules.is_dir() and not os.path.islink(rules))
        self.assertTrue(os.path.samefile(rules / "baza.md", NARZEDZIA.parent / "zasady" / "baza.md"))
        self.assertTrue(os.path.samefile(rules / "preferencje.md", p / "preferencje.md"))
        self.assertTrue((self.dom / ".claude" / "cyberiada" / "narzedzia" / "instaluj.py").is_file())

    def test_odpowiedzi_z_pliku_i_ponowne_uruchomienie(self) -> None:
        w = instaluj(self.dom, "--odpowiedzi", str(self.odp))
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        self.sprawdz_uklad()
        profil = (self.dom / ".cyberiada" / "profil.yaml").read_text(encoding="utf-8")
        self.assertIn("github: ala-test", profil)
        self.assertIn("plan: pro", profil)
        self.assertIn("Zwracaj się do właściciela: Ala", (self.dom / ".cyberiada" / "preferencje.md").read_text(encoding="utf-8"))
        # drugi raz: nie pyta (pusty stdin), nic się nie psuje, sprawdzanie na zielono
        w = instaluj(self.dom)
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        self.assertIn("bez pytań", w.stdout)
        w = instaluj(self.dom, "--sprawdz")
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)

    def test_formularz_ze_stdin(self) -> None:
        # język, poziom, zwracanie, samodzielność, dostawca (1 = Claude), plan (4 = Team), github
        w = instaluj(self.dom, stdin="1\n3\nProfesor\n1\n1\n4\nnauczyciel\n")
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        self.sprawdz_uklad()
        profil = (self.dom / ".cyberiada" / "profil.yaml").read_text(encoding="utf-8")
        for fragment in ("jezyk: pl", "poziom: zaawansowany", "zwracanie: Profesor", "samodzielnosc: pyta",
                         "plan: team", "github: nauczyciel"):
            self.assertIn(fragment, profil)
        self.assertEqual(instaluj(self.dom, "--sprawdz").returncode, 0)

    def test_formularz_enter_daje_domyslne(self) -> None:
        w = instaluj(self.dom, stdin="")
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        profil = (self.dom / ".cyberiada" / "profil.yaml").read_text(encoding="utf-8")
        for fragment in ("jezyk: rozmowca", "poziom: sredni", "zwracanie: szef", "samodzielnosc: zwykle", "plan: max20"):
            self.assertIn(fragment, profil)

    def test_profil_ponownie_ma_poprzednie_odpowiedzi_jako_domyslne(self) -> None:
        instaluj(self.dom, "--odpowiedzi", str(self.odp))
        w = instaluj(self.dom, "--profil", stdin="")
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        profil = (self.dom / ".cyberiada" / "profil.yaml").read_text(encoding="utf-8")
        self.assertIn("zwracanie: Ala", profil)
        self.assertIn("poziom: poczatkujacy", profil)

    @unittest.skipUnless(os.name == "nt", "stare dowiązanie rules to junction z Windows")
    def test_migracja_ze_starym_ukladem(self) -> None:
        zrodlo = self.tmp / "stare-repo"
        (zrodlo / "zasady").mkdir(parents=True)
        (zrodlo / "zasady" / "preferencje.md").write_text("# Moje preferencje\n", encoding="utf-8")
        (zrodlo / "zasady" / "baza.md").write_text("baza\n", encoding="utf-8")
        (zrodlo / "projekty.yaml").write_text("projekty:\n  x: {sciezka: x}\n", encoding="utf-8")
        (zrodlo / "skrzynka.md").write_text("pomysły\n", encoding="utf-8")
        (self.dom / ".claude").mkdir(parents=True)
        subprocess.run(["cmd", "/c", "mklink", "/J", str(self.dom / ".claude" / "rules"), str(zrodlo / "zasady")],
                       check=True, capture_output=True)
        w = instaluj(self.dom, "--zrodlo", str(zrodlo), "--odpowiedzi", str(self.odp))
        self.assertEqual(w.returncode, 0, w.stdout + w.stderr)
        p = self.dom / ".cyberiada"
        self.assertEqual((p / "preferencje.md").read_text(encoding="utf-8"), "# Moje preferencje\n")
        self.assertIn("x:", (p / "projekty.yaml").read_text(encoding="utf-8"))
        self.assertEqual((p / "skrzynka.md").read_text(encoding="utf-8"), "pomysły\n")
        rules = self.dom / ".claude" / "rules"
        self.assertTrue(rules.is_dir() and not os.path.isjunction(rules))
        self.assertEqual(sorted(x.name for x in rules.iterdir()), ["baza.md", "preferencje.md"])
        # pliki starego repo nietknięte
        self.assertTrue((zrodlo / "zasady" / "preferencje.md").is_file())
        self.assertTrue((zrodlo / "zasady" / "baza.md").is_file())
        # migracja nie nadpisuje ręcznych preferencji przy kolejnym uruchomieniu
        self.assertEqual(instaluj(self.dom, "--zrodlo", str(zrodlo), "--sprawdz").returncode, 0)


class TestWspolne(unittest.TestCase):
    def test_pusty_rejestr_gdy_brak_pliku(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "CYBERIADA_DOM": d}
            kod = ("import sys; sys.path.insert(0, r'%s'); import wspolne; "
                   "print(wspolne.rejestr(), wspolne.projekty(), wspolne.adres_dziennika(), wspolne.polecenie_commit())"
                   % NARZEDZIA)
            w = subprocess.run([sys.executable, "-X", "utf8", "-c", kod], capture_output=True, text=True,
                               encoding="utf-8", env=env)
            self.assertEqual(w.stdout.strip(), "{} {} None git commit", w.stderr)

    def test_hook_dziennika_cichy_bez_adresu(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            env = {**os.environ, "CYBERIADA_DOM": d}
            wej = '{"tool_input": {"command": "git commit -m x"}, "cwd": "."}'
            w = subprocess.run([sys.executable, "-X", "utf8", str(NARZEDZIA / "dziennik" / "hook_commit.py")],
                               input=wej, capture_output=True, text=True, encoding="utf-8", env=env)
            self.assertEqual((w.returncode, w.stdout.strip()), (0, ""))


if __name__ == "__main__":
    unittest.main()
