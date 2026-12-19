"""Aktualizacja cyberiady z GitHuba (git pull + instalator bez pytań).

  python -X utf8 narzedzia/aktualizuj.py          sprawdza; gdy jest nowa wersja, pyta T/N
  python -X utf8 narzedzia/aktualizuj.py --tak    aktualizuje bez pytania

Polecenie `klapek` wywołuje `zapytaj()` przy starcie: pyta tylko wtedy, gdy na GitHubie jest nowa wersja.
Bez internetu, z niezapisanymi zmianami w repo albo przy rozjechanej historii nic nie robi (najwyżej jedna linia).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wspolne import CYBERIADA  # noqa: E402

LIMIT_FETCH = 8  # sekund: bez internetu klapek nie czeka dłużej


def _git(korzen: Path, *argumenty: str, limit: float = 30) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(korzen), *argumenty], capture_output=True, text=True,
                          encoding="utf-8", timeout=limit)


def nowe_zmiany(korzen: Path = CYBERIADA) -> list[str] | None:
    """Opisy commitów z GitHuba, których nie ma lokalnie; None, gdy nie da się sprawdzić."""
    try:
        if _git(korzen, "fetch", "--quiet", limit=LIMIT_FETCH).returncode != 0:
            return None
        w = _git(korzen, "log", "--format=%s", "HEAD..@{upstream}")
    except (OSError, subprocess.TimeoutExpired):
        return None
    return [l for l in w.stdout.splitlines() if l.strip()] if w.returncode == 0 else None


def aktualizuj(korzen: Path = CYBERIADA, instalator: bool = True) -> bool:
    """git pull --ff-only, potem instalator (z profilem nie zadaje pytań). True = zaktualizowano."""
    zmiany = _git(korzen, "status", "--porcelain", "--untracked-files=no").stdout.strip()
    if zmiany:
        print("Aktualizacja pominięta: w folderze cyberiady są niezapisane zmiany.")
        return False
    w = _git(korzen, "pull", "--ff-only", "--quiet")
    if w.returncode != 0:
        print("Aktualizacja się nie udała:", (w.stderr or w.stdout).strip().splitlines()[-1:])
        return False
    if instalator:
        subprocess.run([sys.executable, "-X", "utf8", str(korzen / "narzedzia" / "instaluj.py")],
                       capture_output=True, text=True, encoding="utf-8")
    print("Cyberiada zaktualizowana.")
    return True


def zapytaj(korzen: Path = CYBERIADA, zmiany: list[str] | None = None) -> None:
    """Przy starcie klapka: pytanie tylko wtedy, gdy jest nowa wersja (i ktoś siedzi przy terminalu)."""
    if not sys.stdin.isatty():
        return
    zmiany = nowe_zmiany(korzen) if zmiany is None else zmiany
    if not zmiany:
        return
    print(f"Jest nowa wersja cyberiady ({len(zmiany)} zmian):")
    for opis in zmiany[:5]:
        print("  -", opis)
    if len(zmiany) > 5:
        print(f"  … i {len(zmiany) - 5} więcej")
    try:
        odp = input("Zaktualizować teraz? [T/n] ").strip().lower()
    except EOFError:
        return
    if odp in ("", "t", "tak", "y", "yes"):
        aktualizuj(korzen)


def main(argv: list[str]) -> int:
    if "--tak" in argv:
        zmiany = nowe_zmiany()
        if zmiany is None:
            print("Nie udało się sprawdzić GitHuba (internet?).")
            return 1
        if not zmiany:
            print("Cyberiada jest aktualna.")
            return 0
        return 0 if aktualizuj() else 1
    zmiany = nowe_zmiany()
    if zmiany == []:
        print("Cyberiada jest aktualna.")
    elif zmiany is None:
        print("Nie udało się sprawdzić GitHuba (internet?).")
    else:
        zapytaj(zmiany=zmiany)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
