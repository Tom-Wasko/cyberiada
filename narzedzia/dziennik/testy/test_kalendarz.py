"""Testy: kalendarz kamieni milowych, projekty zagnieżdżone (podprojekt w projekcie) i pole `przed: false`.

  python -X utf8 -m unittest discover -s narzedzia/dziennik/testy -v
"""
from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TESTY = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTY))
sys.path.insert(0, str(TESTY.parent))
import generuj  # noqa: E402
from test_generuj import TERAZ, Pomoc, czas, linia  # noqa: E402


class TestKalendarz(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.projekt = Path(self.tmp.name)

    def zapisz(self, tekst: str) -> None:
        (self.projekt / "dokumentacja").mkdir(exist_ok=True)
        (self.projekt / "dokumentacja" / "Kalendarz.md").write_text(tekst, encoding="utf-8")

    def test_brak_pliku_daje_pusta_liste(self):
        self.assertEqual(generuj.czytaj_kalendarz(self.projekt), [])

    def test_dobre_linie_posortowane_po_dacie(self):
        self.zapisz("# Kalendarz\n"
                    "<!-- Linia: - RRRR-MM-DD · nazwa (· uwagi) -->\n"
                    "- 2026-12-07 · Lekcja pilotażowa z nauczycielem WOS · Szkoła Przykładowa\n"
                    "- 2026-11-30 · Start podróży\n"
                    "- 2026-12-07 · Drugi tego samego dnia\n"
                    "- 2026-12-20 · Konkurs · etap 1 · szkoła\n")
        self.assertEqual(generuj.czytaj_kalendarz(self.projekt), [
            {"data": "2026-11-30", "nazwa": "Start podróży", "uwagi": None},
            {"data": "2026-12-07", "nazwa": "Lekcja pilotażowa z nauczycielem WOS", "uwagi": "Szkoła Przykładowa"},
            {"data": "2026-12-07", "nazwa": "Drugi tego samego dnia", "uwagi": None},
            {"data": "2026-12-20", "nazwa": "Konkurs", "uwagi": "etap 1 · szkoła"}])

    def test_zle_linie_sa_pomijane(self):
        self.zapisz("- bez daty · nazwa\n"
                    "- 2026-13-40 · zła data\n"
                    "- 2026-02-30 · nie ma takiego dnia\n"
                    "- 26-12-01 · za krótki rok\n"
                    "- 2026-12-01 ·\n"
                    "- 2026-12-01 bez kropki\n"
                    "zwykły tekst\n"
                    "- 2026-12-02 · dobra\r\n")  # CRLF też działa
        self.assertEqual(generuj.czytaj_kalendarz(self.projekt),
                         [{"data": "2026-12-02", "nazwa": "dobra", "uwagi": None}])

    def test_klucz_kalendarz_w_zbuduj(self):
        self.zapisz("- 2026-12-02 · dobra\n")
        d = generuj.zbuduj(self.projekt, "p", teraz=TERAZ, katalog_sesji=self.projekt / "sesje")
        self.assertEqual(d["kalendarz"], [{"data": "2026-12-02", "nazwa": "dobra", "uwagi": None}])


def git(katalog: Path, *argumenty: str, dzien: str = "2026-11-21T12:00:00+01:00") -> None:
    srodowisko = {**os.environ, "GIT_AUTHOR_DATE": dzien, "GIT_COMMITTER_DATE": dzien}
    subprocess.run(["git", "-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false",
                    *argumenty], cwd=katalog, check=True, capture_output=True, env=srodowisko)


class TestZagniezdzone(Pomoc):
    """Rodzic (repo) i dziecko (podfolder `dziecko`) na prawdziwym tymczasowym repo git."""

    def setUp(self) -> None:
        super().setUp()
        self.rodzic = self.korzen / "rodzic"
        self.dziecko = self.rodzic / "dziecko"
        self.dziecko.mkdir(parents=True)
        git(self.rodzic, "init", "-q", "-b", "main")
        self.nr = 0

    def zatwierdz(self, *pliki: str, dzien: str = "2026-11-21T12:00:00+01:00") -> None:
        for p in pliki:
            self.nr += 1
            (self.rodzic / p).write_text(f"{self.nr}\n", encoding="utf-8")
        git(self.rodzic, "add", "-A")
        git(self.rodzic, "commit", "-q", "-m", f"c{self.nr}", dzien=dzien)

    def liczby(self, projekt: Path, pomin=()) -> int:
        return sum(x["liczba"] for x in generuj.commity(projekt, TERAZ, pomin))

    def test_commit_w_podfolderze_liczy_sie_tylko_dziecku_a_poza_nim_tylko_rodzicowi(self):
        self.zatwierdz("a.txt")                       # poza dzieckiem
        self.zatwierdz("dziecko/b.txt")               # w dziecku
        self.zatwierdz("dziecko/c.txt")               # w dziecku
        self.assertEqual(self.liczby(self.rodzic, [self.dziecko]), 1)
        self.assertEqual(self.liczby(self.dziecko), 2)
        # bez wiedzy o dziecku rodzic liczy wszystko (dawne, podwójne liczenie)
        self.assertEqual(self.liczby(self.rodzic), 3)

    def test_wspolny_commit_i_scalenie_nie_podwajaja_sumy(self):
        self.zatwierdz("a.txt")
        self.zatwierdz("a.txt", "dziecko/b.txt")      # dotyka obu folderów: liczy się dziecku
        git(self.rodzic, "checkout", "-q", "-b", "bok")
        self.zatwierdz("x.txt")
        git(self.rodzic, "checkout", "-q", "main")
        self.zatwierdz("y.txt")
        git(self.rodzic, "merge", "-q", "--no-ff", "-m", "scalenie", "bok")
        wszystkie = subprocess.run(["git", "log", "--all", "--format=%H"], cwd=self.rodzic, capture_output=True,
                                   text=True, check=True).stdout.split()
        self.assertEqual(self.liczby(self.rodzic, [self.dziecko]) + self.liczby(self.dziecko), len(wszystkie))
        self.assertEqual(self.liczby(self.dziecko), 1)

    def test_projekt_bedacy_korzeniem_repo_liczy_wszystko_jak_dotad(self):
        self.zatwierdz("a.txt")
        self.zatwierdz("a.txt")
        git(self.rodzic, "checkout", "-q", "-b", "bok")
        self.zatwierdz("x.txt")
        git(self.rodzic, "checkout", "-q", "main")
        git(self.rodzic, "merge", "-q", "--no-ff", "-m", "scalenie", "bok")
        self.assertEqual(self.liczby(self.rodzic), 4)  # 3 zwykłe + scalenie

    def test_podprojekty_z_rejestru(self):
        wszystkie = {"r": self.rodzic, "d": self.dziecko, "inny": self.korzen / "inny"}
        self.assertEqual(generuj.podprojekty(self.rodzic, wszystkie), [self.dziecko.resolve()])
        self.assertEqual(generuj.podprojekty(self.dziecko, wszystkie), [])

    def test_sesje_dziecka_nie_trafiaja_do_rodzica(self):
        cwd_r, cwd_d = str(self.rodzic.resolve()), str(self.dziecko.resolve())
        wt_d = cwd_d + "\\.claude\\worktrees\\x"       # worktree pod dzieckiem
        wt_r = cwd_r + "\\.claude\\worktrees\\y"       # worktree rodzica
        self.sesja("archi-rodzic", [linia("r1", "claude-opus-5-5", czas(0, 9), cwd_r, input_tokens=10)], "u-r")
        self.sesja("archi-dziecko", [linia("d1", "claude-opus-5-5", czas(0, 10), cwd_d, input_tokens=100)], "u-d")
        self.sesja("wyko-dziecko-01-a", [linia("d2", "claude-opus-5-5", czas(0, 11), wt_d, input_tokens=1000)], "u-d2")
        self.sesja("wyko-rodzic-01-b", [linia("r2", "claude-opus-5-5", czas(0, 12), wt_r, input_tokens=10000)], "u-r2")
        wsz = generuj.wszystkie_wpisy(self.sesje)
        sesje = lambda **k: sorted(w["sesja"] for w in generuj.wpisy_projektu(wsz, self.rodzic, **k))
        self.assertEqual(sesje(), ["archi-dziecko", "archi-rodzic", "wyko-dziecko-01-a", "wyko-rodzic-01-b"])
        self.assertEqual(sesje(pomin=[self.dziecko]), ["archi-rodzic", "wyko-rodzic-01-b"])
        self.assertEqual(sorted(w["sesja"] for w in generuj.wpisy_projektu(wsz, self.dziecko)),
                         ["archi-dziecko", "wyko-dziecko-01-a"])
        # to samo przez zbuduj: koszty i aktywność rodzica bez dziecka
        d = generuj.zbuduj(self.rodzic, "rodzic", teraz=TERAZ, katalog_sesji=self.sesje, zagniezdzone=[self.dziecko])
        self.assertEqual(sorted(a["nazwa"] for a in d["aktywnosc"]), ["archi-rodzic", "wyko-rodzic-01-b"])
        self.assertEqual(sum(r["wazone"] for r in d["koszty"]["role"]), sum(x["wazone"] for x in d["koszty"]["dni"]))


class TestPrzedFalse(Pomoc):
    def setUp(self) -> None:
        super().setUp()
        self.dokumentacja()
        cwd = str(self.projekt.resolve())
        # plan startuje 2026-11-18, więc wpis sprzed niego to „przed”
        self.sesja("rozmowa", [linia("p1", "claude-sonnet-5-5", czas(10, 9), cwd, input_tokens=70)], "u-p")

    def role(self, **k) -> set[str]:
        d = generuj.zbuduj(self.projekt, "probny", teraz=TERAZ, katalog_sesji=self.sesje, **k)
        return {r["podroz"] for r in d["koszty"]["role"]}

    def test_domyslnie_jest_przed(self):
        self.assertIn("przed", self.role())

    def test_przed_false_daje_poza(self):
        role = self.role(przed=False)
        self.assertNotIn("przed", role)
        self.assertIn("poza", role)


if __name__ == "__main__":
    unittest.main()
