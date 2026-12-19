# Decyzje

## Szefa
- 2026-11-21 · Nazwa cyberiada, prywatne repo `Tom-Wasko/cyberiada` na GitHubie.
- 2026-11-21 · Role: Pomocnik (domyślny), Archi (jeden na projekt), wyko (sesja w tle na wątek), agenci tylko do
  krótkich zadań.
- 2026-11-21 · W trybie autonomicznym (/papa) scalanie do gałęzi `podroz-NN`, do `main` po powrocie szefa (/hejo); odpowiedzi z telefonu czatem Remote Control;
  dziennik bez formularza.
- 2026-11-21 · Nazwy trybów: **tryb nadzorowany** (polecenie `/hejo`) i **tryb autonomiczny** (polecenie `/papa`);
  „hejo” i „papa” to tylko nazwy poleceń.
- 2026-11-21 · Jedna numeracja w każdym projekcie: zadanie `Z<n>`, podróż `NN`, wątek `NN/nazwa` (szczegóły: `role/archi.md`).
- 2026-11-21 · Polecenia osobne, wszystkie w ściągawce `README.md`; każde działa też zwykłym tekstem.
- 2026-11-21 · Dokumentacja projektu: README, CLAUDE.md, `Stan.md`, `Zadania.md`, `Decyzje.md`, `podroze/`.
- 2026-11-21 · Podróż 01 = dziennik. Plan mode przełączany automatycznie (szef obecny), potem auto mode.
- 2026-11-21 · Dziennik: Czeka na Ciebie, stan podróży i wątków, puls, decyzje Archiego, zadania i historia podróży,
  koszty; „lubię dużo informacji, danych i wykresów”.
- 2026-11-21 · Wykresy dziennika: tokeny dzień po dniu (według projektów), kto zużywa (Archi / wyko / agenci /
  Pomocnik na podróż), postęp podróży (oś czasu wątków + kryteria), commity dzień po dniu, szacunek okna 5 h.
- 2026-11-21 · Dane dziennika w bazie strony (`db`): strona publikowana raz, każdy Archi zapisuje tylko swój projekt.
- 2026-11-21 · Układ dziennika: jedna lista kart projektów (rozwijane), na górze „Czeka na Ciebie (N)”;
  przy pytaniach przycisk „kopiuj odpowiedź” (np. `cyberiada P1: A`).

- 2026-11-22 · Podróż 02 = migracja lukrum. `Pulpit/lukrum` to repo Tom-Wasko/Lukrum: w korzeniu README, CLAUDE.md,
  `dokumentacja/`, cały kod gry w `gra/` (jak w cyberiadzie).
- 2026-11-22 · Notatki lukrum w całości do `dokumentacja/` (Postęp → Zadania, Do decyzji → pytania w Stan, Funkcje →
  `funkcje/`, dziennik lidera, serie i rejestr → historia); repo Lukrum-notatki: ostatni commit z odnośnikiem i archiwizacja.
- 2026-11-22 · Warsztat lukrum do `archiwum/warsztat` (lokalnie), `.claude/agents` i import `@warsztat/ZESPOL.md` usunięte;
  stary panel zespołu zostaje, nieodświeżany.
- 2026-11-22 · Auto-pamięć lukrum: zasady codzienne do CLAUDE.md projektu, reszta do Decyzji; potem `--bez-pamieci`,
  foldery pamięci do archiwum.
- 2026-11-22 · Wiadomość dla majstra o nowym układzie pisze Archi (w dokumentacji), wysyła szef.
- 2026-11-22 · Lista poprawek od szefa: jedno zadanie Z<n> może obejmować wiele poprawek.
- 2026-11-22 · Próg kompaktowania: Archi 250k, wyko 200k (było 120k/100k; za częste i długie kompaktowanie).
- 2026-11-22 · Dziennik (Z4): kolor projektu (pasek i nagłówek karty, kafle, etykiety stanów), tło jasne; postęp na żywo
  po każdym commicie każdego wyko i Archiego (pilnuje hook); „Czeka na Ciebie” zwinięta, rozwija się sama tylko przy
  nowej sprawie; bez przycisków odpowiedzi, sama lista pytań; „Pomocnik” na stronie jako „pomo”; Fable osobno w zużyciu.
- 2026-11-22 · Dziennik: stare pytania lukrum (P1–P24 z dawnego „Do decyzji”) usunięte; zużycie lukrum osobno przed i po cyberiadzie; zadania jako „Z<n> · krótki tytuł”, opis po kliknięciu, każde w osobnej karcie.
- 2026-11-22 · Przy zamykaniu podróży tabela: zrobione / następnie / reszta do zrobienia (też w preferencjach).
- 2026-11-22 · Dziennik, Zadania: kolumny „W toku”, „Następnie”, „Zaplanowane”; karty przeciągane myszką między kolumnami.

- 2026-11-22 · Dziennik: sekcja „Pracownicy” (kto i gdzie, stan i ostatni krok, tokeny i model, zakończeni dziś zwinięci), odświeżana po każdym commicie; w kolumnach zadań widać 6 pierwszych, reszta po „Pokaż jeszcze”; pasek szybkiego przejścia na górze.
- 2026-11-22 · Wyko: wątek będący kontynuacją (te same pliki) idzie do istniejącego wyko wiadomością; nowy wyko tylko na nowy obszar kodu.
- 2026-11-22 · Wyko ma internet (WebFetch, WebSearch dozwolone w `narzedzia/wyko/ustawienia.json`); powód: notatki Z3 ze źródłami.
- 2026-11-22 · Podróż kończy szef: Archi nie zamyka podróży sam, tylko proponuje zamknięcie i czeka na polecenie.
- 2026-11-22 · Z5 i Z6 dołączone do podróży 04.
- 2026-11-23 · Wyko naraz: w trybie nadzorowanym bez limitu, w autonomicznym najwyżej 3.
- 2026-11-23 · Zadania: „W toku” = nad nimi teraz ktoś pracuje, „Następnie” = rozplanowane, nowa sekcja „Zrobione w tej podróży”; przesuwa Archi w `Zadania.md`, hook po scaleniu przypomina (o kryteriach też).
- 2026-11-23 · Kryteria podróży: Archi pisze na starcie, dopisuje przy rozszerzeniu, odhacza przy scaleniu. Kryteria lukrum 03 odhacza Archi cyberiady (szef zaczyna nową podróż lukrum).
- 2026-11-23 · Kryteria podróży krótkie i zwięzłe (jedna linia), dowody w raportach wątków; zapisane w preferencjach, skillu `podroz` i szablonie planu.
- 2026-11-23 · Oś czasu: przerwy ponad 1 h bez pracy zwężone do wąskiego paska z podpisem; na start cała bieżąca podróż na ekranie (bez podróży: ostatnia), przełącznik „Wszystko (7 dni)”; do podróży należy wszystko od jej startu (po czasie).
- 2026-11-23 · Dziennik (po obejrzeniu): wszystko widać przewijając w dół w dawnej kolejności, pasek boczny przewija; projekty jako klocki obok siebie, klik otwiera projekt pod nimi; oś czasu: okno 6 h przesuwane tylko myszą/palcem, rzędów tyle, ilu pracowało naraz (Archi osobno na górze), podpis = sesja przy lewej krawędzi okna.
- 2026-11-23 · Dziennik: zamiast wykresu „Wątki” oś czasu pracowników (domyślnie ostatnie 24 h, przesuwanie w lewo, podpisy wg widocznego okresu, Archi zawsze na górze, przerwy w linii, gdy nie pracował); szybki pasek po lewej; projekty jako panele przełączane przyciskami zamiast rozwijanych kart.
- 2026-11-24 · Tempa pracy: żółw (najwięcej pracy z limitu; ideał 100% limitu po 5 h ciągłej pracy, nigdy nie czeka ani nie obija się, tempo reguluje oszczędnością), królik (szybko teraz, ale dobrze), zwykły (bez słowa: `/hejo`, `/papa`). Archi w żółwiu: `opusplan` + oszczędne zachowanie. Zgoda na statusline w ustawieniach Claude Code.
- 2026-11-24 · Eksperymenty o efektywności (Z10) odłożone do wolnych tokenów; testowane na lukrum i cyberiadzie, jakość = testy + ocena recenzenta. Recenzja dziennika: drobne poprawki Archi, reszta pytanie.
- 2026-11-24 · Dziennik po recenzji: wdrożyć wszystkie zmiany wyglądu (stałe kolory projektów inne niż role, pasek okna 5 h = zużycie limitu, Decyzje/Zadania/Historia zwinięte, gradient paska na telefonie, „Przenieś do…” na dotyku).
- 2026-11-25 · Żółw bez osobnej zasady dla pomo (Sonnet do drobnych): pomo jest używany rzadko.
- 2026-11-26 · Podróż 06 zamknięta; podróż 07 obejmuje eksperymenty Z10 (szef puszcza je od 27.11 do niedzieli 29.11 16:00, ok. 40% limitu tygodniowego). Tempa żółw / królik / zwykły idą do archiwum jako kontekst; nowe tryby: **nadzorowany** (szef przy komputerze, szybko jak królik), **sen** (noc, całkiem autonomicznie, plan sprzed snu, potem sam bierze zadania bez potrzeby decyzji szefa; podejście żółwia: limit 5 h w 5 h), **szkoła** (rama czasowa, np. do 16:00, tempo dopasowane do ramy; szef ma telefon; pytania zapisywane, by nie przerywały pracy; dwa stany: `/hejo` = może odpowiadać, `/papa` = autonomicznie). Uwagi szefa: Archi ma otwierać nowych wyko po zamknięciu starych i brać zadania zaplanowane po skończeniu tych w toku; Archi na Sonnecie słabo pyta i planuje.
- 2026-11-26 · Nowy system poleceń (szef: „zapomnij o tych komendach co istnieją i wymyśl nowy system”; plan 07 zatwierdzony): `/komp` (nadzorowany), `/sen`, `/szkola 16:00`, w szkole `/hej` przełącza jestem / znikam (szef wybrał jedno polecenie przełączające). Bez `/podroz` i `/wznow`: nowy czat Archiego sam pyta o podróż. Na telefonie szef woli pytania w okienku. Sen: hamulec tygodniowy (noc nie zjada więcej, niż wypada z równego rozłożenia tygodnia). Testy Z10: cały pozostały limit tygodnia (ok. 37%, reset 30.11 16:00), do 29.11 16:00. Archi zawsze na Opusie (opusplan odpada).
- 2026-11-26 · Testy Z10 startują jutro rano (27.11), nie dziś w nocy; najpierw rozgrzewka: 3 przebiegi po jednym, potem poprawiony szacunek i reszta po 3 naraz.
- 2026-11-26 · Testy Z10 jako połączenie: mała powtórka (12 przebiegów Sonnet low/medium/high, ok. 15M) dla czystego porównania, reszta limitu na prawdziwe zadania lukrum w trybach sen/szkoła z różnym effortem.
- 2026-12-01 · Testy Z10 odłożone „na kiedyś”; dokończyć Z11; zwzt „przed” liczyć jako „poza”; naprawić podwójne commity lukrum/zwzt; kalendarz kamieni milowych teraz: widok na głównej (najbliższe terminy) i w projekcie, kamienie wpisywane ręcznie, w zwzt „mądrze, nie za dużo”.

- 2026-12-02 · Nowy projekt **Trurl** (dawniej „cyberiada lite”): prosty program do pracy z AI nad jednym projektem dla osób, dla których AI to „magiczne pudełko”; osobne repo `Tom-Wasko/trurl`, publiczne od razu; prowadzi go zwykły kierownik projektu cyberiady; formę (mody Claude Code albo własna aplikacja) szef wybierze po researchu (średni, 15–20 źródeł, z definicją „drogi”) i próbach; kolory: lekka lawenda, krem, delikatnie, opcjonalny ciemny motyw; na razie tylko Claude Code (inne subskrypcje odłożone); dopasowanie pod projekt znajomej później. Po Trurlu: co przenieść do cyberiady (Z17).
- 2026-12-02 · Rola **Archi** zmienia nazwę na **Klapek** (od Klapaucjusza z „Cyberiady”) we wszystkich projektach cyberiady: kierownik projektu to Klapek.
- 2026-12-02 · Program w dzienniku: tylko grupowanie listy projektów pod nagłówkami programów (Levas: lukrum, revas, zwzt; cyberiada: cyberiada, trurl), bez sum.
- 2026-12-02 · Kolory w dzienniku: cyberiada pomarańczowa (`pomarancz`), Trurl dostaje dawny kolor cyberiady (`kosmos`); sekcja „Czeka na Ciebie” usunięta ze strony. Podróż 08 zamknięta (szef: „wszystko działa”; może ją wznowić).
- 2026-12-02 · Dziennik: projekt bez otwartego okna Klapka ma 💤 (szary) zamiast znaczka trybu; tryb pokazuje się tylko przy czynnym Klapku.
- 2026-12-06 · Dziennik tylko w ciemnym motywie, bez przełącznika (przycisk psuł pasek na górze; szef: „gdy był tylko ciemny motyw”).
- 2026-12-07 · Testy Z10 wracają dziś: start po zakończeniu pracy klapek-revas, budżet ok. 1–1,5 limitu 5 h, do 16:00.
- 2026-12-16 · Po testach Z10: wyko w śnie i szkole z autocompact 200k zamiast 120k (120k kosztował 1,4× więcej bez zysku); dalsze testy, gdy szef powie.
- 2026-12-16 · Podróż 09 „kapitan”: nauczyciel szefa to **Kapitan**; pokazujemy cyberiadę i Trurla, ale Trurl jest za bardzo okrojony dla Kapitana, więc potrzebny jest inny sposób w ramach cyberiady; dziś analiza i PDF (6–8 slajdów rzeczowo), polecenie dopiero po spotkaniu.
- 2026-12-16 · Prezentacja dla Kapitana: jasne tło, schematy jak co działa, slajd o dzienniku (9 slajdów); slajd „krok po kroku” zamieniony na „wersja po wersji”, bo powtarzał slajd o podróży.
- 2026-12-19 · Kapitanowi pomysł się spodobał. Cyberiada domyślnie pusta (bez odniesień do szefa); osobiste dane w lokalnym profilu poza gitem; dokumentacja cyberiady zostaje w repo bez danych osobistych.
- 2026-12-19 · Formularz w instalatorze (nie w czacie): opis działania + pytania: język, poziom techniczny (sklejone techniczność i doświadczenie), zwracanie się, samodzielność, subskrypcja (ogólnie: dostawca i plan, pod Z24), konto GitHub. Bez pytań o pracę pod nieobecność, dziennik i pierwszy projekt.
- 2026-12-19 · Uwaga Majstra: Klapek ma odpowiadać w języku rozmówcy (nie zawsze po polsku). Swój projekt Kapitan robi sam, poza cyberiadą; szef ręcznie sprawdzi instalację (Z25).
- 2026-12-19 · Migracja u szefa: scalić i przenieść od razu; profil: język polski, poziom zaawansowany, „szef”, samodzielność zwykła, GitHub Tom-Wasko, subskrypcja Claude Pro.

## Archiego
- 2026-11-21 · `wiedza/` przeniesiona do `dokumentacja/wiedza/`, tak jak w szablonie projektu; reszta struktury
  repo bez zmian (każdy folder ma jedno zadanie).
- 2026-11-21 · Baza i preferencje przez dowiązanie `~/.claude/rules` (bez `@import`, bez pytań o zewnętrzne pliki).
- 2026-11-21 · Rola przez `--append-system-prompt-file` ze ścieżką bezwzględną, nie `--agent`.
- 2026-11-21 · Wyko: `--permission-mode auto` + lista dozwolonych/zakazanych, `--no-chrome`, worktree `-w podroz-NN-<wątek>`.
- 2026-11-21 · `attribution: false` w ustawieniach globalnych (wyko dopisywał Co-Authored-By).
- 2026-11-21 · Wyko to rola, nie definicja agenta; agenci tylko zwiadowca i recenzent.
- 2026-11-21 · Instalator: cienki `zainstaluj.ps1` + `narzedzia/instaluj.py`.
- 2026-11-21 · Dziennik: generator (`narzedzia/dziennik/generuj.py`, wyko) i strona (Archi) wiąże schemat JSON
  z `podroze/01-dziennik/watek-generator.md`; pytania w „Czeka na szefa” w formacie `P1:` + opcje `A:`.
- 2026-11-21 · Testy narzędzi na `unittest` z biblioteki standardowej (pytest nie jest zainstalowany).
- 2026-11-21 · Dziennik to zwykła strona z bazą `db` (zamiast typu Dashboard): własny układ kart, pytań i 5 wykresów.
- 2026-11-22 · Hook zapisu postępu tylko w sesjach wyko i Archi (`--settings` w `wyko.py`/`archi.py`), bez zmian w globalnym `settings.json`.
- 2026-11-22 · Przesunięcia zadań w dzienniku idą do bazy (`uklad/<projekt>`, zapis tylko właściciel); strona pokazuje je od razu, Archi przenosi je do `Zadania.md` (`przenies.py`, wskazówka z hooka) i kasuje dokument.
- 2026-11-22 · Lista pracowników: `dziennik/pracownicy.py` (claude agents + logi + git) liczy ją hook po commicie, sesja tylko wysyła plik do `pracownicy/lista`.
- 2026-11-26 · Skill `podroz` zostaje, ale tylko dla Archiego (`user-invocable: false`, effort high; źródło: https://code.claude.com/docs/en/skills): planowanie dalej idzie na high, a szef nie wpisuje `/podroz`. `/wznow` wchodzi do startu czatu w `role/archi.md`. Dawne tempa i polecenia są w `dokumentacja/wiedza/archiwum-tempa.md`.
- 2026-12-19 · Profil w `~/.cyberiada/` (`profil.yaml`, `preferencje.md`, `projekty.yaml`); `~/.claude/rules` jako katalog z dowiązaniami `baza.md` → repo i `preferencje.md` → profil; dowiązanie `~/.claude/cyberiada` → repo, teksty piszą `~/.claude/cyberiada/...`. Słowo „szef” zostaje nazwą roli; `/sen` i `/szkola` bez zmiany nazw. Historii gita nie przepisuję (wymagałoby push --force).
- 2026-12-19 · Instalator dla ludzi to `zainstaluj.bat` (dwuklik, cmd zamiast .ps1, który Windows otwiera w Notatniku); brakujące programy przez winget / oficjalny skrypt Claude Code za zgodą `T`; cyberiada zawsze w `%USERPROFILE%\cyberiada`; gh opcjonalne.
- 2026-12-19 (szef) · Instalacja ma być prosta: uruchamiam zainstaluj.bat, odpowiadam na pytania, koniec. Na końcu instalator sam otwiera czat Claude z /nowy-projekt.
- 2026-12-19 (szef) · Aktualizacja: klapek przy starcie pyta tylko wtedy, gdy jest nowa wersja; ponowne zainstaluj.bat też aktualizuje.
