"""Testy aktualizuj.py na tymczasowych repo: „GitHub” (bare) i klon, który jest w tyle."""
from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import aktualizuj  # noqa: E402


def git(katalog: Path, *a: str) -> None:
    subprocess.run(["git", "-C", str(katalog), "-c", "user.name=t", "-c", "user.email=t@t", *a],
                   check=True, capture_output=True)


class TestAktualizuj(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        t = Path(self.tmp.name)
        self.zdalne, self.autor, self.klon = t / "zdalne.git", t / "autor", t / "klon"
        subprocess.run(["git", "init", "--bare", "-b", "main", str(self.zdalne)], check=True, capture_output=True)
        subprocess.run(["git", "clone", "-q", str(self.zdalne), str(self.autor)], check=True, capture_output=True)
        git(self.autor, "checkout", "-q", "-b", "main")
        (self.autor / "a.txt").write_text("1")
        git(self.autor, "add", ".")
        git(self.autor, "commit", "-q", "-m", "pierwsza")
        git(self.autor, "push", "-q", "-u", "origin", "main")
        subprocess.run(["git", "clone", "-q", str(self.zdalne), str(self.klon)], check=True, capture_output=True)

    def tearDown(self) -> None:
        self.tmp.cleanup()

    def nowy_commit(self, opis: str) -> None:
        (self.autor / "a.txt").write_text(opis)
        git(self.autor, "commit", "-qam", opis)
        git(self.autor, "push", "-q")

    def test_aktualny_brak_zmian(self) -> None:
        self.assertEqual(aktualizuj.nowe_zmiany(self.klon), [])

    def test_nowa_wersja_i_aktualizacja(self) -> None:
        self.nowy_commit("druga")
        self.assertEqual(aktualizuj.nowe_zmiany(self.klon), ["druga"])
        self.assertTrue(aktualizuj.aktualizuj(self.klon, instalator=False))
        self.assertEqual((self.klon / "a.txt").read_text(), "druga")
        self.assertEqual(aktualizuj.nowe_zmiany(self.klon), [])

    def test_niezapisane_zmiany_blokuja(self) -> None:
        self.nowy_commit("druga")
        (self.klon / "a.txt").write_text("moja zmiana")
        self.assertFalse(aktualizuj.aktualizuj(self.klon, instalator=False))
        self.assertEqual((self.klon / "a.txt").read_text(), "moja zmiana")

    def test_bez_zdalnego_none(self) -> None:
        git(self.klon, "remote", "set-url", "origin", str(Path(self.tmp.name) / "nie-ma"))
        self.assertIsNone(aktualizuj.nowe_zmiany(self.klon))


if __name__ == "__main__":
    unittest.main()
