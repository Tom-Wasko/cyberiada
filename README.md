# cyberiada

System pracy z Claude Code dla wszystkich projektów jednej osoby (w tekstach: szef): kto co robi, jak przebiega praca, gdzie leży stan.
Nazwy z Lema: **Klapek** (kierownik projektu; od Klapaucjusza z „Cyberiady”, dawniej Archi), **wyko** (wykonawca w tle), **Pomocnik** (każdy zwykły czat),
**podróż** (praca od celu do scalenia), **dziennik** (panel stanu na claude.ai).

## Ściągawka poleceń

**W terminalu (PowerShell):**

| Polecenie | Co robi |
|---|---|
| `klapek` | lista projektów tego komputera (w folderze projektu: otwiera jego Klapka) |
| `klapek <projekt>` | otwiera czat Klapka projektu, a jeśli już był, wznawia go (Opus, Remote Control); Klapek sam wznawia przerwaną pracę i pyta okienkiem o podróż |
| `klapek <projekt> komp` / `sen` / `szkola 16:00` | to samo i od razu dany tryb |
| `archi ...` | stara nazwa polecenia `klapek`, działa tak samo (alias); stare sesje `archi-<projekt>` też się wznawiają |
| `claude` | zwykły czat: Pomocnik (Sonnet), do drobnych spraw w dowolnym folderze |
| `claude agents` | lista sesji w tle (wyko); `claude attach <id>` podgląd i rozmowa z wyko |
| `python -X utf8 ~/.claude/cyberiada/narzedzia/tryb.py` | limit 5 h i tygodnia względem linii idealnej, rada dla trybu (ile wyko) |
| `python -X utf8 ~/.claude/cyberiada/narzedzia/zuzycie.py [--projekt <nazwa albo folder>] [--od RRRR-MM-DD]` | zużycie tokenów według sesji |
| `python -X utf8 ~/.claude/cyberiada/narzedzia/dziennik/generuj.py --projekt <nazwa>` | dane projektu do dziennika (Klapek zapisuje je na stronę: `narzedzia/dziennik/README.md`) |
| `zainstaluj.bat` (dwuklik) albo `.\zainstaluj.ps1 [-Sprawdz]` | instalacja albo sprawdzenie cyberiady na tym komputerze |

**W czacie Klapka** (z komputera albo z telefonu; każde działa też zwykłym tekstem, np. „szkola 15:30”).
Podróże (nowa, zamknięcie, porzucenie) wybierasz w okienku, o które Klapek pyta na starcie czatu. Opis trybów: `role/tryby.md`.

| Polecenie | Co robi |
|---|---|
| `/komp` | „siedzę przy komputerze”, **tryb komp** (nadzorowany): szybko, pytania okienkiem, plan mode, scalanie do `main`; po nieobecności podsumowanie i czekające pytania |
| `/sen` | „idę spać”, **tryb sen**: krótki plan nocy, potem Klapek sam; cały limit 5 h w 5 h, hamulec tygodniowy, scalanie do `podroz-NN` |
| `/szkola 16:00` | „wychodzę do 16:00”, **tryb szkoła**: tempo rozłożone do końca ramy, pytania zbierane bez przerywania pracy |
| `/hej` | w szkole: „jestem” (Klapek zadaje zebrane pytania okienkiem) albo „znikam” (Klapek znów sam); przełącza |

**W dowolnym czacie:** `/nowy-projekt <nazwa>` zakłada projekt (szablon, git, rejestr, zaufanie, GitHub).

Zwykłe polecenia Claude Code przydatne codziennie: `/compact <co zachować>`, `/rewind` (cofnięcie złej ścieżki),
`/btw` (pytanie poboczne bez zaśmiecania rozmowy), `/effort high` (dokładniej, drożej), `/context` (zajętość).

## Jak to działa w skrócie
- **Pomocnik**: każdy czat bez roli. Zasady wspólne (`zasady/baza.md`) i profil szefa
  (`~/.cyberiada/preferencje.md`, z formularza instalatora) wczytują się same w każdym folderze.
- **Klapek**: jeden czat na projekt (`klapek-<projekt>`). Rozmawia z szefem, planuje podróże, część robi sam,
  obszerne wątki zleca wyko, przegląda, scala, pisze dokumentację, odświeża dziennik. Rola: `role/klapek.md`.
- **wyko**: sesja w tle na jeden wątek (`narzedzia/wyko.py`), Sonnet, własny worktree i gałąź, bez push i sieci.
  Brief i raport w jednym pliku wątku. Rola: `role/wyko.md`, uprawnienia: `narzedzia/wyko/ustawienia.json`.
- **agenci**: tylko `zwiadowca` (Haiku, zwiad) i `recenzent` (Sonnet, świeże oko). Wbudowane Explore, Plan
  i general-purpose są zablokowane (drogie).
- **Tryby:** komp (szef przy komputerze: okienka, plan mode, scalanie do `main`), sen (noc: Klapek sam, limit 5 h w 5 h,
  hamulec tygodniowy) i szkoła (rama do godziny, `/hej` przełącza jestem / znikam). W śnie i szkole scalanie idzie do
  gałęzi `podroz-NN`, nic nieodwracalnego. Opis: `role/tryby.md`, dawne tempa: `dokumentacja/wiedza/archiwum-tempa.md`.
- **Numery** (te same w każdym projekcie): zadanie `Z7`, podróż `01`, wątek `01/generator`.
- **Stan** zawsze w plikach projektu: `dokumentacja/Stan.md` (teraz), `Zadania.md`, `Decyzje.md`, `Kalendarz.md` (kamienie milowe),
  `podroze/NN-temat/` (plan i wątki).

## Mapa repozytorium
```
zasady/        baza.md – wczytywana zawsze (~/.claude/rules/baza.md → tu)
role/          klapek.md, wyko.md – dopisywane do promptu systemowego przy starcie; tryby.md – opis trybów
skille/        komp, sen, szkola, hej, podroz (tylko dla Klapka), nowy-projekt (~/.claude/skills/<nazwa> → tu)
agenci/        zwiadowca, recenzent (~/.claude/agents → tu)
szablony/      projekt/ (nowy projekt), watek.md, plan-podrozy.md, preferencje.md i projekty.yaml (wzory profilu)
narzedzia/     klapek.py + bin/klapek.cmd, wyko.py, zuzycie.py, instaluj.py, cdp.py i zrzuty.py (zrzuty ekranu), dziennik/ (panel stanu)
dokumentacja/  stan, zadania, decyzje i podróże samej cyberiady (jest też projektem); wiedza/: testy.md, tokeny.md, telefon.md, claude-code.md
               (co sprawdzono w praktyce) i notatki ze źródłami
```

**Profil (poza gitem, na każdym komputerze):** `~/.cyberiada/` = `profil.yaml` (odpowiedzi z formularza),
`preferencje.md` (wczytywane zawsze), `projekty.yaml` (rejestr projektów i komputerów, adres dziennika),
`skrzynka.md` (spostrzeżenia o szefie do przejrzenia). Repo nie zawiera danych osobistych.

## Instalacja na nowym komputerze (Windows)
Potrzebujesz konta Claude z płatnym planem (Pro, Max, Team albo Enterprise): darmowy plan nie obejmuje Claude Code.

1. **Pobierz instalator.** Otwórz stronę https://github.com/Tom-Wasko/cyberiada/blob/main/zainstaluj.bat
   i kliknij ikonę pobierania („Download raw file”) po prawej, nad treścią pliku. Plik `zainstaluj.bat` trafi do Pobranych.
2. **Uruchom go.** W Pobranych kliknij `zainstaluj.bat` dwa razy. Jeśli Windows pokaże „System Windows ochronił
   ten komputer”, kliknij „Więcej informacji”, potem „Uruchom mimo to”.
3. **Zgadzaj się i odpowiadaj.** Instalator:
   - sprawdzi Python, Git i Claude Code; brakujące zainstaluje, gdy naciśniesz `T`;
     jeśli poprosi o zamknięcie okna i ponowne uruchomienie, zrób to;
   - sam umieści cyberiadę w folderze `C:\Users\<Twoja nazwa>\cyberiada` (nic nie wybierasz);
   - krótko opisze, jak działa cyberiada, i zada 6 pytań (Enter = odpowiedź domyślna).
4. **Załóż pierwszy projekt.**
   1. Otwórz PowerShell: menu Start, wpisz „PowerShell”, Enter.
   2. Wpisz `claude` i naciśnij Enter. Otworzy się czat z Claude (za pierwszym razem zalogujesz się kontem Claude).
   3. **Dopiero w tym czacie** (nie w samym PowerShell) wpisz `/nowy-projekt mojprojekt`
      (nazwa bez spacji i polskich liter). Claude założy projekt i powie, kiedy skończy.
   4. Zamknij czat (`/exit`), a potem w PowerShell wpisz `klapek mojprojekt`. To czat kierownika
      projektu: od teraz pracujesz w nim.

   Polecenia zaczynające się od `/` działają tylko w czacie Claude. W samym PowerShell wpisujesz tylko
   `claude` i `klapek <projekt>`.

Po instalacji plik z Pobranych można usunąć. Instalator można uruchomić jeszcze raz w każdej chwili:
niczego nie zepsuje, a brakujące rzeczy naprawi. Zmiana odpowiedzi z pytań: w PowerShell
`~\cyberiada\zainstaluj.bat --profil`. Aktualizacja cyberiady: `git -C ~\cyberiada pull`.

**Co robi instalator** (dla ciekawych): profil `~/.cyberiada/` z odpowiedziami, dowiązania do `~/.claude`
(w tym `~/.claude/cyberiada` → repo), ustawienia Claude Code (Sonnet medium, tryb auto, blokada drogich agentów,
bez dopisków AI w commitach), zaufanie folderom projektów, polecenie `klapek` w PATH; przed zmianą robi kopie zapasowe.
Dla zaawansowanych to samo robi `zainstaluj.ps1` w PowerShell (flagi `-Sprawdz`, `-Profil`, `-Przenies`).
