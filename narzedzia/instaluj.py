"""Instalator cyberiady na tym komputerze (idempotentny: można uruchamiać wielokrotnie).

  python -X utf8 narzedzia/instaluj.py              instaluje / naprawia
  python -X utf8 narzedzia/instaluj.py --sprawdz    tylko lista kontrolna, nic nie zmienia
  python -X utf8 narzedzia/instaluj.py --statusline         tylko statusLine (tempo: limit 5 h)
  python -X utf8 narzedzia/instaluj.py --zaufaj [folder]   tylko zaufanie folderowi (domyślnie bieżący)
  python -X utf8 narzedzia/instaluj.py --bez-pamieci        dodatkowo wyłącza auto-pamięć
  python -X utf8 narzedzia/instaluj.py --profil             formularz jeszcze raz (poprzednie odpowiedzi = domyślne)
  python -X utf8 narzedzia/instaluj.py --przenies           przenosi stare pliki autora z repo do ~/.cyberiada
  python -X utf8 narzedzia/instaluj.py --odpowiedzi plik.yaml   formularz bez pytań (odpowiedzi z pliku)
  python -X utf8 narzedzia/instaluj.py --dom <folder>       udawany katalog domowy (testy): wszystko tam;
                                                            bez zmian PATH, rejestru i środowiska Windows

Robi: profil lokalny ~/.cyberiada/ (profil.yaml z formularza, preferencje.md, projekty.yaml; poza gitem),
dowiązania: ~/.claude/cyberiada → repo, ~/.claude/rules/{baza.md,preferencje.md}, ~/.claude/agents, ~/.claude/skills/<skill>,
scalenie ~/.claude/settings.json (kopia zapasowa; też statusLine → narzedzia/statusline.py, gdy nie ma innego),
zaufanie folderom projektów w ~/.claude.json (kopia zapasowa), polecenie `klapek` (i stary alias `archi`) w PATH.
Formularz uruchamia się, gdy nie ma ~/.cyberiada/profil.yaml (albo z --profil). Z istniejącym profilem nie pyta.
"""
from __future__ import annotations

import argparse
import json
import platform
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path


def _dom_z_argv() -> str | None:
    """`--dom` musi zadziałać przed importem wspolne.py (ścieżki powstają przy imporcie)."""
    for i, a in enumerate(sys.argv):
        if a == "--dom" and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if a.startswith("--dom="):
            return a.split("=", 1)[1]
    return None


if _dom_z_argv():
    os.environ["CYBERIADA_DOM"] = str(Path(_dom_z_argv()).resolve())

sys.path.insert(0, str(Path(__file__).resolve().parent))
from wspolne import CLAUDE_DIR, CYBERIADA, DOM, PROFIL, komputer, projekty  # noqa: E402

UDAWANY = bool(os.environ.get("CYBERIADA_DOM"))  # udawany dom: nie ruszamy PATH ani środowiska Windows

USTAWIENIA = CLAUDE_DIR / "settings.json"
STAN_CLAUDE = DOM / ".claude.json"
BIN = CYBERIADA / "narzedzia" / "bin"
ZAKAZ_AGENTOW = ["Agent(Explore)", "Agent(Plan)", "Agent(general-purpose)"]
STEMPEL = time.strftime("%Y%m%d-%H%M%S")
problemy: list[str] = []


def ok(tekst: str) -> None:
    print("  ✓", tekst)


def zle(tekst: str) -> None:
    print("  ✗", tekst)
    problemy.append(tekst)


def wersja(polecenie: list[str]) -> str | None:
    exe = shutil.which(polecenie[0])
    if not exe:
        return None
    try:
        w = subprocess.run([exe, *polecenie[1:]], capture_output=True, text=True,
                           encoding="utf-8", timeout=30)
        return (w.stdout or w.stderr).strip().splitlines()[0] if w.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired, IndexError):
        return None


def lista_kontrolna() -> None:
    print("Lista kontrolna:")
    for nazwa, pol in [("Claude Code", ["claude", "--version"]), ("git", ["git", "--version"])]:
        w = wersja(pol)
        (ok if w else zle)(f"{nazwa}: {w or 'brak w PATH'}")
    w = wersja(["gh", "--version"])
    print("  ✓" if w else "  ·", f"GitHub CLI: {w or 'brak (opcjonalne: potrzebne tylko do repo na GitHubie)'}")
    ok(f"Python {sys.version.split()[0]}") if sys.version_info >= (3, 10) else zle("Python < 3.10")
    gh = shutil.which("gh")
    if gh:
        z = subprocess.run([gh, "auth", "status"], capture_output=True, text=True, encoding="utf-8")
        print("  ✓ gh zalogowany" if z.returncode == 0 else "  · gh niezalogowany (opcjonalne: gh auth login)")


def jest_dowiazaniem(p: Path) -> bool:
    return p.is_symlink() or (hasattr(os.path, "isjunction") and os.path.isjunction(p))


def dowiazanie(link: Path, cel: Path, sprawdz: bool) -> None:
    if jest_dowiazaniem(link):
        if Path(os.path.realpath(link)) == cel.resolve():
            ok(f"{link} → {cel}")
            return
        if sprawdz:
            zle(f"{link} wskazuje gdzie indziej: {os.path.realpath(link)}")
            return
        usun_dowiazanie(link)
    elif link.exists():
        if sprawdz:
            zle(f"{link} to zwykły folder (instalator zrobi kopię i dowiązanie)")
            return
        kopia = link.with_name(f"{link.name}.kopia-{STEMPEL}")
        link.rename(kopia)
        print(f"    kopia dawnego folderu: {kopia}")
    elif sprawdz:
        zle(f"brak {link}")
        return
    link.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(cel)], check=True,
                   capture_output=True)
    ok(f"{link} → {cel} (utworzone)")


def usun_dowiazanie(link: Path) -> None:
    try:
        os.unlink(link)
    except OSError:  # złącze (junction) w Windows: tylko rmdir, nie rusza celu
        os.rmdir(link)


def stare_skille() -> list[Path]:
    """Dowiązania w ~/.claude/skills do cyberiada/skille/<nazwa>, których folder już nie istnieje."""
    katalog = CLAUDE_DIR / "skills"
    skille = Path(os.path.realpath(CYBERIADA / "skille"))
    stare = []
    for link in sorted(katalog.iterdir()) if katalog.is_dir() else []:
        if jest_dowiazaniem(link):
            cel = Path(os.path.realpath(link))
            if cel.parent == skille and not cel.exists():
                stare.append(link)
    return stare


def dowiazanie_pliku(link: Path, cel: Path, sprawdz: bool) -> None:
    """Dowiązanie do pliku: symboliczne, a gdy Windows nie pozwala (brak uprawnień), twarde."""
    if link.exists() or link.is_symlink():
        try:
            to_samo = os.path.samefile(link, cel)
        except OSError:
            to_samo = False
        if to_samo:
            ok(f"{link} → {cel}")
            return
        if sprawdz:
            zle(f"{link} nie wskazuje na {cel}")
            return
        link.unlink()
    elif sprawdz:
        zle(f"brak {link}")
        return
    link.parent.mkdir(parents=True, exist_ok=True)
    try:
        os.symlink(cel, link)
    except OSError:
        os.link(cel, link)
    ok(f"{link} → {cel} (utworzone)")


def katalog_rules(sprawdz: bool) -> bool:
    """~/.claude/rules ma być zwykłym katalogiem (stare dowiązanie do zasady/ instalator zamienia;
    pliki w repo zostają nietknięte). Zwraca, czy katalog jest gotowy."""
    rules = CLAUDE_DIR / "rules"
    if jest_dowiazaniem(rules):
        if sprawdz:
            zle(f"{rules} to dowiązanie do {os.path.realpath(rules)} (instalator zamieni na katalog z dwoma dowiązaniami)")
            return False
        usun_dowiazanie(rules)
        print(f"    stare dowiązanie {rules} usunięte (pliki w repo bez zmian)")
    if not rules.is_dir():
        if sprawdz:
            zle(f"brak {rules}")
            return False
        rules.mkdir(parents=True)
    return True


def dowiazania(sprawdz: bool) -> None:
    print("Dowiązania:")
    dowiazanie(CLAUDE_DIR / "cyberiada", CYBERIADA, sprawdz)
    if katalog_rules(sprawdz):
        dowiazanie_pliku(CLAUDE_DIR / "rules" / "baza.md", CYBERIADA / "zasady" / "baza.md", sprawdz)
        dowiazanie_pliku(CLAUDE_DIR / "rules" / "preferencje.md", PROFIL / "preferencje.md", sprawdz)
    dowiazanie(CLAUDE_DIR / "agents", CYBERIADA / "agenci", sprawdz)
    for skill in sorted(p for p in (CYBERIADA / "skille").iterdir() if p.is_dir()):
        dowiazanie(CLAUDE_DIR / "skills" / skill.name, skill, sprawdz)
    for link in stare_skille():
        if sprawdz:
            zle(f"{link} stare (folder skilla już nie istnieje; instalator usunie)")
        else:
            usun_dowiazanie(link)
            ok(f"{link} usunięte (stare)")


def zapisz_json(plik: Path, dane: dict) -> None:
    if plik.exists():
        shutil.copy2(plik, plik.with_name(f"{plik.name}.kopia-{STEMPEL}"))
    tmp = plik.with_name(plik.name + ".tmp")
    tmp.write_text(json.dumps(dane, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    os.replace(tmp, plik)


def ustawienia(sprawdz: bool, bez_pamieci: bool) -> None:
    print("Ustawienia (~/.claude/settings.json):")
    d = json.loads(USTAWIENIA.read_text(encoding="utf-8")) if USTAWIENIA.exists() else {}
    chce = {"model": "sonnet", "effortLevel": "medium", "attribution": False}
    if bez_pamieci:
        chce["autoMemoryEnabled"] = False
    zmiany = []
    for k, v in chce.items():
        if d.get(k) != v:
            zmiany.append(f"{k} = {json.dumps(v)}")
            d[k] = v
    sonnet = d.setdefault("modelSettings", {}).setdefault("claude-sonnet-5-5", {})
    if sonnet.get("effortLevel") != "medium":
        sonnet["effortLevel"] = "medium"
        zmiany.append("modelSettings.claude-sonnet-5-5.effortLevel = medium")
    perm = d.setdefault("permissions", {})
    if perm.get("defaultMode") != "auto":
        perm["defaultMode"] = "auto"
        zmiany.append("permissions.defaultMode = auto")
    deny = perm.setdefault("deny", [])
    for r in ZAKAZ_AGENTOW:
        if r not in deny:
            deny.append(r)
            zmiany.append(f"permissions.deny += {r}")
    env = d.setdefault("env", {})
    if env.get("CLAUDE_CODE_GOAL_CHECKIN_MINUTES") != "0":
        env["CLAUDE_CODE_GOAL_CHECKIN_MINUTES"] = "0"
        zmiany.append("env.CLAUDE_CODE_GOAL_CHECKIN_MINUTES = 0")
    if not zmiany:
        ok("wszystko ustawione")
    elif sprawdz:
        for z in zmiany:
            zle(f"do ustawienia: {z}")
    else:
        zapisz_json(USTAWIENIA, d)
        for z in zmiany:
            ok(z)


def statusline(sprawdz: bool) -> None:
    print("Statusline (limit 5 h dla tempo.py):")
    korzen = CYBERIADA
    if korzen.parent.name == "worktrees" and korzen.parent.parent.name == ".claude":
        korzen = korzen.parent.parent.parent  # uruchomione z worktree: polecenie ma wskazywać repo główne
    chce = f"python -X utf8 {(korzen / 'narzedzia' / 'statusline.py').as_posix()}"
    d = json.loads(USTAWIENIA.read_text(encoding="utf-8")) if USTAWIENIA.exists() else {}
    jest = d.get("statusLine")
    if isinstance(jest, dict) and jest.get("command") == chce:
        ok("statusLine → statusline.py cyberiady")
    elif jest:
        print(f"  ! inny statusLine już jest, nie ruszam: {jest.get('command', jest)}")
        print(f"    (żeby tempo.py miało limit, wywołaj w nim: {chce})")
    elif sprawdz:
        zle("brak statusLine (instalator doda statusline.py)")
    else:
        d["statusLine"] = {"type": "command", "command": chce}
        zapisz_json(USTAWIENIA, d)
        ok("statusLine dodany (działa od nowej sesji)")


def zaufaj(foldery: list[Path], sprawdz: bool) -> None:
    print("Zaufanie folderom (~/.claude.json):")
    d = json.loads(STAN_CLAUDE.read_text(encoding="utf-8")) if STAN_CLAUDE.exists() else {}
    proj = d.setdefault("projects", {})
    nowe = []
    for f in foldery:
        klucz = f.resolve().as_posix()
        if proj.get(klucz, {}).get("hasTrustDialogAccepted"):
            ok(klucz)
        elif sprawdz:
            zle(f"bez zaufania: {klucz}")
        else:
            proj.setdefault(klucz, {})["hasTrustDialogAccepted"] = True
            nowe.append(klucz)
    if nowe:
        zapisz_json(STAN_CLAUDE, d)
        for k in nowe:
            ok(f"{k} (dodane)")


def sciezka_path(sprawdz: bool) -> None:
    print("PATH użytkownika:")
    if UDAWANY:
        print("  - pominięte (udawany dom --dom)")
        return
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment", 0,
                        winreg.KEY_READ | winreg.KEY_WRITE) as k:
        try:
            wartosc, typ = winreg.QueryValueEx(k, "Path")
        except FileNotFoundError:
            wartosc, typ = "", winreg.REG_EXPAND_SZ
        czesci = [c for c in wartosc.split(";") if c]
        if any(Path(c).resolve() == BIN.resolve() for c in czesci if c.strip()):
            ok(f"{BIN} (polecenia klapek i archi)")
        elif sprawdz:
            zle(f"brak {BIN} w PATH")
        else:
            winreg.SetValueEx(k, "Path", 0, typ, ";".join([*czesci, str(BIN)]))
            ok(f"{BIN} dodane – działa w NOWYM terminalu")
    if not sprawdz:
        ogloszenie_zmiany_srodowiska()


def ogloszenie_zmiany_srodowiska() -> None:
    """Powiadamia Windows (Eksplorator) o nowym PATH; bez tego nowe okna dostają stary PATH."""
    import ctypes
    wynik = ctypes.c_ulong()
    ctypes.windll.user32.SendMessageTimeoutW(0xFFFF, 0x001A, 0, "Environment", 0x0002, 5000,
                                             ctypes.byref(wynik))


# ---------------------------------------------------------------- profil i formularz

OPIS = """\
Cyberiada to sposób pracy z Claude Code (asystentem AI do pisania kodu i tekstów).
Klapek to kierownik projektu: z nim rozmawiasz, on planuje i pilnuje całości.
Wyko to wykonawcy: Klapek zleca im większe kawałki pracy, a oni robią je w tle.
Praca idzie „podróżami”: cel, kryteria sukcesu, wykonanie, sprawdzenie.
Pamięć jest w plikach projektu, więc nic nie ginie między rozmowami.
Ty decydujesz „co i po co”, Klapek „jak”."""

JEZYKI = [("pl", "polski"), ("en", "angielski"), ("rozmowca", "język rozmówcy")]
POZIOMY = [("poczatkujacy", "początkujący (prosty język, bez żargonu; wersje jako „wersja 3 z 18.12”)"),
           ("sredni", "średni"),
           ("zaawansowany", "zaawansowany (język techniczny, git widoczny)")]
SAMODZIELNOSC = [("pyta", "Klapek pyta o więcej"),
                 ("zwykle", "zwykle (pyta o „co i po co”, „jak” decyduje sam)"),
                 ("sam", "Klapek decyduje sam o więcej")]
DOSTAWCY = [("claude", "Claude"), ("inny", "inny (wpiszesz nazwę)")]
PLANY_CLAUDE = [("pro", "Pro"), ("max5", "Max 5×"), ("max20", "Max 20×"), ("team", "Team lub Enterprise"),
                ("api", "API płatne za tokeny"), ("inny", "inny (wpiszesz)")]
DOMYSLNE = {"jezyk": "rozmowca", "poziom": "sredni", "zwracanie": "szef", "samodzielnosc": "zwykle",
            "subskrypcja": {"dostawca": "claude", "plan": "max20"}, "github": ""}
ETYKIETY_PLANOW = dict(PLANY_CLAUDE)
ZNACZNIK = "<!-- wygenerowane z profil.yaml"


def czytaj(zachecenie: str) -> str:
    try:
        return input(zachecenie).strip()
    except EOFError:
        return ""


def wybierz(pytanie: str, opcje: list[tuple[str, str]], domyslny: str) -> str:
    """Numerowane opcje; Enter (albo koniec wejścia) = domyślna; można podać numer albo początek nazwy."""
    print(f"\n{pytanie}")
    for i, (kod, opis) in enumerate(opcje, 1):
        print(f"  {i}. {opis}{'  (domyślnie)' if kod == domyslny else ''}")
    while True:
        o = czytaj("> ")
        if not o:
            return domyslny
        if o.isdigit() and 1 <= int(o) <= len(opcje):
            return opcje[int(o) - 1][0]
        for kod, opis in opcje:
            if o.lower() in (kod, opis.lower()) or opis.lower().startswith(o.lower()):
                return kod
        print("  Podaj numer z listy albo naciśnij Enter.")


def tekst(pytanie: str, domyslny: str) -> str:
    wskaz = f" (Enter = {domyslny})" if domyslny else " (Enter = pomiń)"
    print(f"\n{pytanie}{wskaz}")
    return czytaj("> ") or domyslny


def formularz(poprzednie: dict) -> dict:
    d = {**DOMYSLNE, **{k: v for k, v in poprzednie.items() if k in DOMYSLNE and v is not None}}
    print("\n" + OPIS)
    wynik = {
        "jezyk": wybierz("1. W jakim języku rozmawiamy?", JEZYKI, d["jezyk"]),
        "poziom": wybierz("2. Jaki jest Twój poziom techniczny?", POZIOMY, d["poziom"]),
        "zwracanie": tekst("3. Jak mam się do Ciebie zwracać?", str(d["zwracanie"])),
        "samodzielnosc": wybierz("4. Jak samodzielny ma być Klapek?", SAMODZIELNOSC, d["samodzielnosc"]),
    }
    sub = d["subskrypcja"] if isinstance(d["subskrypcja"], dict) else DOMYSLNE["subskrypcja"]
    dostawca_pop, plan_pop = str(sub.get("dostawca") or "claude"), str(sub.get("plan") or "")
    jest_claude = dostawca_pop.lower() == "claude"
    dostawca = wybierz("5a. Z jakiej subskrypcji korzystasz?", DOSTAWCY, "claude" if jest_claude else "inny")
    if dostawca == "inny":
        dostawca = tekst("    Nazwa dostawcy:", "" if jest_claude else dostawca_pop) or "inny"
        plan = tekst("5b. Jaki to plan?", "" if jest_claude else plan_pop)
    else:
        plan = wybierz("5b. Jaki masz plan Claude?", PLANY_CLAUDE, plan_pop if plan_pop in ETYKIETY_PLANOW else "max20")
        if plan == "inny":
            plan = tekst("    Nazwa planu:", "") or "inny"
    wynik["subskrypcja"] = {"dostawca": dostawca, "plan": plan}
    wynik["github"] = tekst("6. Nazwa konta GitHub (autor commitów), opcjonalnie:", str(d["github"] or ""))
    return wynik


def odpowiedzi_z_pliku(plik: Path, poprzednie: dict) -> dict:
    import yaml
    z = yaml.safe_load(plik.read_text(encoding="utf-8")) or {}
    d = {**DOMYSLNE, **{k: v for k, v in poprzednie.items() if k in DOMYSLNE and v is not None}}
    d.update({k: v for k, v in z.items() if k in DOMYSLNE})
    if not isinstance(d["subskrypcja"], dict):
        d["subskrypcja"] = {"dostawca": str(d["subskrypcja"]), "plan": ""}
    return d


def wczytaj_profil() -> dict:
    import yaml
    p = PROFIL / "profil.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.is_file() else {}


def zapisz_profil(odp: dict) -> None:
    import yaml
    dane = {**odp, "repo": CYBERIADA.as_posix(), "komputer": komputer() or platform.node().upper()}
    PROFIL.mkdir(parents=True, exist_ok=True)
    (PROFIL / "profil.yaml").write_text(
        "# Profil cyberiady (lokalny, poza gitem). Zmieniasz go przez `zainstaluj.ps1 -Profil`.\n"
        + yaml.safe_dump(dane, allow_unicode=True, sort_keys=False), encoding="utf-8")


def generuj_preferencje(p: dict) -> str:
    jezyk = {"pl": "Rozmawiaj po polsku.", "en": "Rozmawiaj po angielsku (talk in English).",
             "rozmowca": "Odpowiadaj w języku, w którym pisze rozmówca."}.get(p.get("jezyk"), "Odpowiadaj w języku rozmówcy.")
    poziom = {"poczatkujacy": "Poziom techniczny: początkujący. Pisz prostym językiem, bez żargonu; każde trudne słowo "
                              "wyjaśnij. Nie pokazuj poleceń gita ani nazw gałęzi: wersje opisuj jako „wersja 3 z 18.12”.",
              "sredni": "Poziom techniczny: średni. Terminy techniczne wyjaśniaj przy pierwszym użyciu.",
              "zaawansowany": "Poziom techniczny: zaawansowany. Język techniczny, git widoczny (polecenia, gałęzie, hashe)."
              }.get(p.get("poziom"), "Poziom techniczny: średni.")
    samo = {"pyta": "Pytaj o więcej: także o decyzje, które zwykle podejmujesz sam („jak”).",
            "zwykle": "Pytaj o „co i po co”; „jak” decyduj sam.",
            "sam": "Decyduj sam o więcej; pytaj tylko o to, co zmienia cel, zakres albo koszt."
            }.get(p.get("samodzielnosc"), "Pytaj o „co i po co”; „jak” decyduj sam.")
    sub = p.get("subskrypcja") or {}
    plan = ETYKIETY_PLANOW.get(sub.get("plan"), sub.get("plan")) if str(sub.get("dostawca")).lower() == "claude" \
        else sub.get("plan")
    subskr = (f"Subskrypcja: {sub.get('dostawca')}, plan {plan}. Dobieraj tempo i liczbę wyko do jej limitów."
              if sub.get("dostawca") else "Subskrypcja: nieznana.")
    git = ("Git schowany: o wersjach mów prostym językiem, polecenia gita wykonuj sam."
           if p.get("poziom") == "poczatkujacy" else "Git widoczny: polecenia i gałęzie można pokazywać.")
    gh = str(p.get("github") or "").strip()
    commity = (f"Commity z autorem {gh}, bez dopisków o AI." if gh else
               "Commity ze zwykłą konfiguracją gita, bez dopisków o AI.")
    wyj = (CYBERIADA / "szablony" / "preferencje.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    for k, v in {"zwracanie": p.get("zwracanie") or "szef", "jezyk": jezyk, "poziom": poziom, "samodzielnosc": samo,
                 "subskrypcja": subskr, "git": git, "commity": commity}.items():
        wyj = wyj.replace("{{" + k + "}}", str(v))
    return wyj


def zrodlo_pliku(zrodlo: Path, wzgl: str) -> bytes | None:
    """Stary plik autora: z folderu źródłowego, a gdy już usunięty z repo, z ostatniej wersji w historii gita."""
    p = zrodlo / wzgl
    if p.is_file():
        return p.read_bytes()
    try:
        g = lambda *a: subprocess.run(["git", *a], cwd=zrodlo, capture_output=True)  # noqa: E731
        h = g("log", "-1", "--diff-filter=D", "--format=%H", "--", wzgl).stdout.decode().strip()
        if h:
            w = g("show", f"{h}^:{wzgl}")
            return w.stdout if w.returncode == 0 else None
    except OSError:
        pass
    return None


STARE_PLIKI = [("zasady/preferencje.md", "preferencje.md"), ("projekty.yaml", "projekty.yaml"),
               ("skrzynka.md", "skrzynka.md")]


def stare_dane_autora(zrodlo: Path) -> bool:
    return any((zrodlo / s).is_file() for s, _ in STARE_PLIKI[:2])


def przenies(zrodlo: Path) -> None:
    print("Migracja starych plików autora do profilu:")
    PROFIL.mkdir(parents=True, exist_ok=True)
    for stary, nowy in STARE_PLIKI:
        cel = PROFIL / nowy
        dane = zrodlo_pliku(zrodlo, stary)
        if cel.exists():
            ok(f"{cel} już jest (zostaje)")
        elif dane is None:
            print(f"  - brak {stary} w repo i w historii: pomijam")
        else:
            cel.write_bytes(dane)
            ok(f"{stary} → {cel}")


def profil_krok(sprawdz: bool, wymus: bool, migruj: bool, odpowiedzi: Path | None, zrodlo: Path) -> None:
    print(f"Profil ({PROFIL}):")
    jest = (PROFIL / "profil.yaml").is_file()
    if sprawdz:
        for n in ("profil.yaml", "preferencje.md", "projekty.yaml"):
            (ok if (PROFIL / n).is_file() else zle)(f"{PROFIL / n}" if (PROFIL / n).is_file() else f"brak {PROFIL / n}")
        return
    if migruj or (not jest and stare_dane_autora(zrodlo)):
        przenies(zrodlo)
    if wymus or not jest:
        poprzednie = wczytaj_profil()
        odp = odpowiedzi_z_pliku(odpowiedzi, poprzednie) if odpowiedzi else formularz(poprzednie)
        zapisz_profil(odp)
        ok(f"{PROFIL / 'profil.yaml'} zapisany")
    else:
        ok("profil.yaml już jest (bez pytań; zmiana: --profil)")
    profil = wczytaj_profil()
    pref = PROFIL / "preferencje.md"
    if not pref.exists() or ZNACZNIK in pref.read_text(encoding="utf-8"):
        nowa = generuj_preferencje(profil)
        if not pref.exists() or pref.read_text(encoding="utf-8") != nowa:
            pref.write_text(nowa, encoding="utf-8")  # zapis w miejscu: dowiązanie twarde zostaje
            ok(f"{pref} wygenerowany z szablonu")
        else:
            ok(f"{pref}")
    else:
        ok(f"{pref} (ręczny, zostaje)")
    proj = PROFIL / "projekty.yaml"
    if not proj.exists():
        shutil.copyfile(CYBERIADA / "szablony" / "projekty.yaml", proj)
        ok(f"{proj} (pusty rejestr z szablonu)")
    else:
        ok(f"{proj}")


def main() -> int:
    p = argparse.ArgumentParser(description="Instalator cyberiady.")
    p.add_argument("--sprawdz", action="store_true")
    p.add_argument("--zaufaj", nargs="?", const=".", metavar="FOLDER")
    p.add_argument("--bez-pamieci", action="store_true")
    p.add_argument("--statusline", action="store_true", help="tylko statusLine w settings.json")
    p.add_argument("--profil", action="store_true", help="formularz jeszcze raz (poprzednie odpowiedzi domyślne)")
    p.add_argument("--przenies", action="store_true", help="przenieś stare pliki autora z repo do ~/.cyberiada")
    p.add_argument("--odpowiedzi", type=Path, metavar="PLIK", help="odpowiedzi formularza z pliku yaml (bez pytań)")
    p.add_argument("--dom", metavar="FOLDER", help="udawany katalog domowy (testy)")
    p.add_argument("--zrodlo", type=Path, default=CYBERIADA, help=argparse.SUPPRESS)
    a = p.parse_args()
    if a.zaufaj:
        zaufaj([Path(a.zaufaj)], False)
        return 0
    if a.statusline:
        statusline(a.sprawdz)
        return 1 if problemy else 0
    print(f"cyberiada: {CYBERIADA}  ({'sprawdzanie' if a.sprawdz else 'instalacja'})")
    lista_kontrolna()
    profil_krok(a.sprawdz, a.profil, a.przenies, a.odpowiedzi, a.zrodlo)
    dowiazania(a.sprawdz)
    ustawienia(a.sprawdz, a.bez_pamieci)
    statusline(a.sprawdz)
    zaufaj(list(dict.fromkeys([CYBERIADA, *projekty().values()])), a.sprawdz)
    sciezka_path(a.sprawdz)
    print("Gotowe." if not problemy else f"Do poprawy: {len(problemy)}")
    return 1 if problemy else 0


if __name__ == "__main__":
    sys.exit(main())
