"""Hook PostToolUse (Bash) dla sesji wyko i Klapka: po udanym `git commit` każe zapisać postęp do dziennika.

Podpięty przez `--settings` w `wyko.py` (narzedzia/wyko/ustawienia.json) i `klapek.py` (narzedzia/klapek/ustawienia.json).
Czyta JSON hooka ze stdin, sam liczy dane z gita i wypisuje gotową instrukcję (additionalContext).
Wyko zapisuje dokument `postep/<sesja>`; Klapek dodatkowo generuje i zapisuje dokument projektu.
Każdy błąd: cisza (hook nigdy nie przeszkadza w pracy).
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from wspolne import CYBERIADA, projekt_dla, rejestr, tytul_sesji  # noqa: E402

DOMYSLNY_URL = "https://claude.ai/artifact/5c5LeHX3ohn5qRanw6XyoT"
CIAGLOSC = "Ciągłość: jeśli nie czeka na decyzję szefa, w tej samej turze napisz wątek i uruchom wyko (albo zrób sam, gdy małe)."
LISTA_PUSTA = ("Lista pusta: w trybie komp zaproponuj szefowi nowy plan okienkiem; w śnie i szkole zapisz to w "
               "Stan.md i weź coś z Odłożone bez decyzji szefa albo zakończ.")


def nastepne_zadanie(cwd: Path) -> str | None:
    """Pierwsza linia `- Z<n> · …` z „Następnie”, a gdy pusta z „Zaplanowane” (do ok. 120 znaków);
    gdy obie puste: tekst o pustej liście; brak pliku Zadania.md: None."""
    for f in [cwd.resolve(), *cwd.resolve().parents]:
        plik = f / "dokumentacja" / "Zadania.md"
        if plik.is_file():
            sekcja = None
            znalezione: dict[str, str] = {}
            for w in plik.read_text(encoding="utf-8").splitlines():
                if w.startswith("## "):
                    sekcja = w[3:].strip().lower()
                elif sekcja in ("następnie", "zaplanowane") and sekcja not in znalezione \
                        and re.match(r"\s*-\s*Z\d+\b", w):
                    znalezione[sekcja] = w.strip()[2:]
            z = znalezione.get("następnie") or znalezione.get("zaplanowane")
            if not z:
                return LISTA_PUSTA
            return "Następne zadanie: " + (z if len(z) <= 120 else z[:117] + "...") + ". " + CIAGLOSC
    return None


def git(cwd: Path, *a: str) -> str:
    w = subprocess.run(["git", *a], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    return w.stdout.strip() if w.returncode == 0 else ""


def instrukcja(wejscie: dict) -> str | None:
    polecenie = str((wejscie.get("tool_input") or {}).get("command") or "")
    if not re.search(r"\bgit\b[^\n|;&]*\bcommit\b", polecenie):
        return None
    cwd = Path(wejscie.get("cwd") or ".")
    sesja = tytul_sesji(Path(wejscie["transcript_path"])) if wejscie.get("transcript_path") else None
    if not sesja or not sesja.startswith(("wyko-", "klapek-", "archi-")):
        return None
    znaleziony = projekt_dla(cwd)
    projekt = znaleziony[0] if znaleziony else cwd.name.lower()
    galaz = git(cwd, "rev-parse", "--abbrev-ref", "HEAD")
    krok = git(cwd, "log", "-1", "--format=%s")
    if not krok:
        return None
    rola, watek, commity = "Klapek", None, None
    m = re.fullmatch(rf"wyko-{re.escape(projekt)}-(\d+)-(.+)", sesja)
    if sesja.startswith("wyko-"):
        rola = "wyko"
        watek = f"{m.group(1)}/{m.group(2)}" if m else None
        licz = git(cwd, "rev-list", "--count", "main..HEAD") or git(cwd, "rev-list", "--count", "master..HEAD")
        commity = int(licz) if licz.isdigit() else None
    dane = {"projekt": projekt, "watek": watek, "rola": rola, "krok": krok[:160], "commity": commity,
            "galaz": galaz or None, "czas": datetime.now().astimezone().isoformat(timespec="seconds")}
    url = rejestr().get("dziennik") or DOMYSLNY_URL
    tekst = (f"Dziennik (hook po commicie), narzędzia bazy strony mcp__claude-artifacts__db_* (odroczone: najpierw "
             f"ToolSearch select:mcp__claude-artifacts__db_write,mcp__claude-artifacts__db_get, jeśli ich nie masz), "
             f"slug {url}. Zapisz postęp: db_write, op set, path postep/{sesja}, "
             f"data {json.dumps(dane, ensure_ascii=False)}. ifVersion: wersja z Twojego poprzedniego zapisu tego "
             f"dokumentu (pierwszy raz bez; gdy zapis odmówi z powodu wersji, ponów z wersją podaną w odmowie). "
             f"Nie czytaj dokumentu.")
    rodzice = git(cwd, "rev-list", "--parents", "-n", "1", "HEAD").split()
    if rola == "Klapek" and (len(rodzice) > 2 or krok.lower().startswith("scalenie")):
        tekst = ("Po scaleniu (zasada podróży, zrób w tej samej turze): odhacz w `plan.md` bieżącej podróży kryteria, "
                 "które mają już dowód, przenieś zadania tego wątku w `Zadania.md` do „Zrobione w tej podróży” i "
                 "zaktualizuj stan wątku w `Stan.md`; jeśli scalony wątek rozszerzył podróż, dopisz kryteria. "
                 + (nastepne_zadanie(cwd) or "") + " ") + tekst
    if rola == "Klapek":
        tekst += (f" Potem ruchy zadań z dziennika: db_get, path uklad/{projekt}; jeśli jest i ma "
                  f"`ruchy` ({{\"Z9\": \"nastepnie\", ...}}), uruchom `python -X utf8 {CYBERIADA.as_posix()}/narzedzia/dziennik/"
                  f"przenies.py --projekt {projekt} Z9=nastepnie ...`, zacommituj `Zadania.md` i po zapisie projektu "
                  f"usuń dokument (db_write, op delete, path uklad/{projekt}, ifVersion z odczytu).")
        d = f"{CYBERIADA.as_posix()}/narzedzia/dziennik"
        tekst += (f" Potem odśwież dokument projektu: `python -X utf8 {d}/generuj.py --projekt {projekt} > /dev/null && "
                  f"python -X utf8 {d}/latka.py --projekt {projekt}` wypisze jedną operację (tylko zmiany); wyślij ją "
                  f"db_write bez zmian, z ifVersion jak wyżej (dokument projekty/{projekt}); przy `brak_zmian` nic. "
                  f"Gdy zapis się nie uda, powtórz z `latka.py --pelny`.")
    try:  # lista pracowników do dziennika (plik gotowy, sesja tylko go wysyła)
        from pracownicy import zbuduj as pracownicy
        plik = CYBERIADA / "_robocze" / "dziennik" / "pracownicy.json"
        plik.parent.mkdir(parents=True, exist_ok=True)
        lista = json.dumps(pracownicy(), ensure_ascii=False)
        plik.write_text(lista, encoding="utf-8")
        tekst += (f" Na koniec lista pracowników: db_write, op set, path pracownicy/lista, data {lista}, "
                  f"ifVersion jak wyżej (osobno dla tego dokumentu).")
    except Exception:  # noqa: BLE001
        pass
    return tekst + " Nie komentuj tego w odpowiedzi."


def main() -> int:
    try:
        tekst = instrukcja(json.load(sys.stdin))
    except Exception:  # noqa: BLE001 - hook nie może przerwać pracy
        return 0
    if tekst:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse",
                                                 "additionalContext": tekst}}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
