# Analiza: cyberiada dla Kapitana (Z20)
Kapitan to nauczyciel szefa. Ma Claude Code i nie umie kodować. Chce zrobić większy projekt, na przykład własną wersję
płatnego programu. Pytanie: co z cyberiady da mu się dać i co trzeba zmienić. Stan na 16.12.2026.

## Dlaczego nie Trurl
Trurl prowadzi początkującego przez jeden mały projekt i uczy pracy z AI. Kapitan chce zbudować coś dużego, co ma działać.
Potrzebuje więc tego, co ma cyberiada: kierownika projektu, wykonawców, planu w etapach i pamięci w plikach.
Nie potrzebuje natomiast nauki AI krok po kroku.

## Co pasuje od razu
| Element cyberiady | Co daje Kapitanowi |
|---|---|
| Klapek, czyli kierownik projektu | Rozmowa w jednym miejscu: Klapek pyta o cel, planuje i pilnuje całości. Kapitan nie musi pamiętać szczegółów. |
| Podróże z kryteriami | Duży program rośnie etapami: cel, kilka sprawdzalnych kryteriów, potem działająca wersja. |
| Pytania w okienku z rekomendacją | Kapitan decyduje „co i po co” (funkcje, wygląd, koszty), a nie „jak” (kod). |
| wyko w tle | Większe kawałki robią się same, także w nocy i w czasie lekcji (tryby sen i szkoła). |
| Stan w plikach | Projekt nie ginie, gdy rozmowa się skończy albo przekroczy limit. Nowy czat wie, co było. |
| Dziennik | Jedna strona ze stanem projektu, także na telefonie. |
| Testy Z10 | Ustawienia wyko są dobrane do kosztu: Sonnet medium, autocompact 200k (`dokumentacja/wiedza/tokeny.md`). |

## Co przeszkadza
1. **Cyberiada jest napisana pod szefa.**
   - `zasady/preferencje.md` opisuje szefa: jest uczniem, robi LUKRUM, a commity podpisuje jako Tom-Wasko.
   - Role i skille mówią „szef”.
   - `projekty.yaml` zawiera projekty szefa.
2. **Ścieżki są na sztywno.** 17 plików zawiera `C:/Users/PC/...` (role, skille, zasady, narzędzia). Na komputerze Kapitana folder użytkownika ma inną nazwę.
3. **Instalacja dla programisty.** README każe zainstalować git, Pythona i GitHub CLI, potem dopisać komputer w `projekty.yaml` i uruchomić `zainstaluj.ps1`. Dla Kapitana to ściana.
4. **Żargon.** Worktree, gałąź, scalanie, diff, push. Klapek o tym mówi, bo szef to rozumie.
5. **Sprawdzanie przez czytanie kodu.** Szef patrzy w zmiany. Kapitan może tylko obejrzeć program i powiedzieć, czy działa tak, jak chciał.
6. **Koszty i limity.**
   - Cyberiada zakłada plan, który wytrzyma Klapka na Opusie i kilka wyko.
   - Na mniejszym planie limit 5 h skończy się szybciej.
   - W testach Z10 3 przebiegi naraz zjadły okno 5 h w około 1,5 h.
7. **Rzeczy osobiste i nieaktualne w repo.**
   - Repo `Tom-Wasko/cyberiada` jest publiczne (`gh repo view`: PUBLIC), a README pisze „prywatne repo”.
   - `dokumentacja/` i `skrzynka.md` mówią o szefie. Kapitan dostałby to razem z systemem.

## Propozycja: poziom „kapitan”
Jeden system, dwa poziomy. Różnią się profilem, czyli tym, co Klapek wie o człowieku i jak z nim rozmawia. Role, wyko, podróże i narzędzia są wspólne.

| | Poziom szefa (jak dziś) | Poziom kapitana |
|---|---|---|
| Profil | `preferencje.md` szefa | profil Kapitana: kim jest, czego nie zna, jak mówić |
| Język | techniczny, krótko | prosto, bez żargonu; każde słowo techniczne wyjaśnione raz |
| Pytania | „co i po co” + czasem „jak” | tylko „co i po co”, zawsze 2–4 opcje z obrazkiem albo przykładem |
| Sprawdzanie | szef czyta zmiany | każda podróż kończy się wersją do uruchomienia i krótką instrukcją „kliknij tu, powinno się stać to” |
| Git | widoczny (gałęzie, push) | ukryty: Klapek sam zapisuje wersje; Kapitan widzi „wersja 3 z 18.12” |
| Tempo | wyko ile trzeba, sen i szkoła | 1–2 wyko, hamulec kosztów od początku; sen i szkoła później |
| Dziennik | wszystkie projekty szefa | jeden projekt Kapitana albo na początku wyłączony |
| Start | `klapek <projekt>` | `klapek` po instalacji pyta: co chcesz zbudować? (wywiad jak w Trurlu) |

**Jak to zrobić technicznie** (po spotkaniu, nowa podróż):
- profile w `zasady/profile/` (`szef.md`, `kapitan.md`);
- instalator pyta o poziom i podpina wybrany profil zamiast `preferencje.md`;
- ścieżki z jednego miejsca (zmienna albo `wspolne.py`), bez `C:/Users/PC`;
- wersja do rozdania bez `dokumentacja/` szefa i bez jego projektów (osobne repo albo eksport);
- instalator z Trurla (README krok po kroku) jako wzór.

**Projekty „na wzór płatnego programu”.**
- Prawo autorskie chroni kod, grafikę i teksty programu. Nie chroni samych pomysłów ani zasad działania (dyrektywa UE 2009/24/WE, art. 1 ust. 2: https://eur-lex.europa.eu/eli/dir/2009/24/oj).
- Nazwa i logo bywają znakiem towarowym.
- Bezpiecznie jest więc zrobić własny program z podobnymi funkcjami: opisać, co ma robić, i zbudować to od zera, pod własną nazwą i z własnym wyglądem.
- Nie wolno kopiować kodu, grafik ani tekstów.
- Licencja płatnego programu może też zabraniać jego rozbierania.
- Profil kapitana powinien to mówić już przy pierwszej rozmowie.

## Nazwy poziomów (do wyboru po spotkaniu)
| Para | Za | Przeciw |
|---|---|---|
| **szef / kapitan** (rekomendacja) | Tak już mówimy. „Kapitan” dobrze oddaje osobę, która wyznacza kurs, a nie wiosłuje. | „szef” brzmi jak nazwa osoby, nie poziomu. |
| **konstruktor / kapitan** | „Konstruktor” pasuje do Lema i do szefa, który zagląda w kod. | Łatwo pomylić z Trurlem, bo on też jest konstruktorem. |
| **pokład / mostek** | Obrazowo: na pokładzie się pracuje, z mostka się kieruje. | Trzeba tłumaczyć. |

Polecenie (na przykład `klapek --poziom kapitan` albo pytanie instalatora) wdrażamy po spotkaniu, gdy będzie wiadomo, czego Kapitan naprawdę potrzebuje.

## Ryzyka
- **Plan Claude Kapitana:** Pro, Max czy szkolny? Od tego zależy, ile pracy zmieści się w limicie. Trzeba zapytać na spotkaniu.
- **Windows:** Kapitan może mieć inny system. Cyberiada działa dziś tylko na Windows (PowerShell, `klapek.cmd`).
- **Za duży pierwszy projekt:** kopia „całego” płatnego programu. Lepiej zacząć od 1–2 najważniejszych funkcji jako pierwszej podróży.
