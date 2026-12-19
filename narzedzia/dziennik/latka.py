"""Łatka dokumentu dziennika: tylko zmiany od ostatniego wysłania, żeby zapis po commicie był tani.

  python -X utf8 narzedzia/dziennik/latka.py --projekt mojprojekt     # _robocze/dziennik/mojprojekt.json → projekty/mojprojekt
  python -X utf8 narzedzia/dziennik/latka.py --projekt mojprojekt --pelny   # cały dokument (set), np. po nieudanym zapisie

Wypisuje jedną linię JSON: operację dla narzędzia bazy (`db_write`: op, path, data) albo `{"brak_zmian": true}`.
Baza scala `merge` w głąb (pole po polu), listy podmienia w całości, a `{"__delete__": true}` usuwa pole
(sprawdzone 2026-12-02 na dokumencie `proba/z16`). Ostatnio wysłany stan: `_robocze/dziennik/<projekt>.wyslane.json`,
zapisywany od razu; gdy zapis do bazy się nie uda i sesja go nie ponowi, następny raz wyślij `--pelny`.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

KATALOG = Path(__file__).resolve().parents[2] / "_robocze" / "dziennik"
USUN = {"__delete__": True}


def roznica(stary: object, nowy: object) -> object:
    """Łatka scalania: dla słowników tylko zmienione klucze (usunięte → USUN), inne wartości w całości."""
    if not (isinstance(stary, dict) and isinstance(nowy, dict)):
        return nowy
    latka: dict = {}
    for k, v in nowy.items():
        if k not in stary:
            latka[k] = v
        elif stary[k] != v:
            latka[k] = roznica(stary[k], v)
    for k in stary:
        if k not in nowy:
            latka[k] = USUN
    return latka


def scal(stary: object, latka: object) -> object:
    """Jak scala baza (do testów): słowniki w głąb, USUN usuwa, reszta podmienia."""
    if not (isinstance(stary, dict) and isinstance(latka, dict)):
        return latka
    wynik = dict(stary)
    for k, v in latka.items():
        if v == USUN:
            wynik.pop(k, None)
        else:
            wynik[k] = scal(stary.get(k), v) if isinstance(v, dict) and isinstance(stary.get(k), dict) else v
    return wynik


def operacja(projekt: str, pelny: bool = False, katalog: Path = KATALOG) -> dict:
    nowy = json.loads((katalog / f"{projekt}.json").read_text(encoding="utf-8"))
    plik = katalog / f"{projekt}.wyslane.json"
    stary = None if pelny or not plik.is_file() else json.loads(plik.read_text(encoding="utf-8"))
    plik.write_text(json.dumps(nowy, ensure_ascii=False), encoding="utf-8")
    sciezka = f"projekty/{projekt}"
    if stary is None:
        return {"op": "set", "path": sciezka, "data": nowy}
    latka = roznica(stary, nowy)
    istotne = {k for k in latka if k != "wygenerowano"}
    return {"op": "merge", "path": sciezka, "data": latka} if istotne else {"brak_zmian": True}


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--projekt", required=True)
    p.add_argument("--pelny", action="store_true")
    a = p.parse_args()
    print(json.dumps(operacja(a.projekt, a.pelny), ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
