---
name: nowy-projekt
description: Zakłada nowy projekt cyberiady albo dodaje cyberiadę do istniejącego folderu (szablon, git, rejestr, zaufanie, GitHub).
argument-hint: "<nazwa> [ścieżka]"
disable-model-invocation: true
---
Polecenie: `/nowy-projekt $ARGUMENTS`. Szablon: `~/.claude/cyberiada/szablony/projekt/`.

1. Ustal okienkiem (jedno, do 4 pytań): nazwa (identyfikator bez ogonków), jedno zdanie opisu, folder
   (domyślnie `~/<nazwa>`), repo na GitHubie (prywatne / bez). Odpowiedź „prywatne” to zgoda na nowe repo.
2. Skopiuj szablon do folderu **bez nadpisywania** istniejących plików (istniejący projekt dostaje tylko to,
   czego brakuje). Uzupełnij `CLAUDE.md` i `README.md` (nazwa, opis, polecenia, jeśli znane).
3. `git init -b main` (jeśli nie ma repo), commit z autorem jak w `baza.md` („Start projektu”).
4. Dopisz projekt do `~/.cyberiada/projekty.yaml` (sciezka względem katalogu bazowego komputera,
   gospodarz = nazwa tego komputera); plik jest w profilu, poza gitem.
5. Zaufanie folderowi: `python -X utf8 ~/.claude/cyberiada/narzedzia/instaluj.py --zaufaj`.
6. Repo: `gh repo create <konto GitHub z preferencji>/<nazwa> --private --source <folder> --push` (tylko po zgodzie z punktu 1).
7. Powiedz szefowi prosto: projekt gotowy; od teraz do pracy otwiera PowerShell (menu Start → „PowerShell”) i wpisuje `klapek <nazwa>`; ten czat można zamknąć (`/exit`).
