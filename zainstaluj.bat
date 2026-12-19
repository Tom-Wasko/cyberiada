@echo off
chcp 65001 >nul
setlocal EnableExtensions
title Instalator cyberiady
rem Instalator cyberiady dla Windows: wystarczy kliknąć dwa razy (nie trzeba nic wpisywać).
rem Sprawdza Python, Git i Claude Code (brakujące instaluje za zgodą), umieszcza cyberiadę
rem w %USERPROFILE%\cyberiada i uruchamia narzedzia\instaluj.py (opis + pytania). Argumenty idą dalej,
rem np. "zainstaluj.bat --profil" (pytania jeszcze raz) albo "zainstaluj.bat --sprawdz".
set "CEL=%USERPROFILE%\cyberiada"
set "REPO=https://github.com/Tom-Wasko/cyberiada.git"

echo ================================================
echo   Instalator cyberiady
echo ================================================
echo.
echo Za chwilę:
echo   1. sprawdzę, czy masz Python, Git i Claude Code (brakujące doinstaluję, gdy się zgodzisz),
echo   2. umieszczę cyberiadę w folderze %CEL%,
echo   3. krótko opiszę, jak działa cyberiada, i zadam kilka pytań.
echo Okno możesz w każdej chwili zamknąć.
echo.

call :odswiez

rem --- 1. Programy ---
call :jest_python || call :zainstaluj "Python" "Python.Python.3.13" "https://www.python.org/downloads/" || goto :blad
call :jest_python || goto :restart
where git >nul 2>nul || call :zainstaluj "Git" "Git.Git" "https://git-scm.com/download/win" || goto :blad
where git >nul 2>nul || goto :restart
where claude >nul 2>nul || call :zainstaluj_claude || goto :blad
where claude >nul 2>nul || goto :restart
echo [OK] Python, Git i Claude Code są zainstalowane.
echo.

rem --- 2. Folder cyberiady ---
if exist "%CEL%\narzedzia\instaluj.py" (
  echo [OK] Cyberiada jest już w %CEL%.
) else (
  if exist "%CEL%" (
    echo [!] Folder %CEL% istnieje, ale to nie jest cyberiada. Zmień jego nazwę i uruchom instalator jeszcze raz.
    goto :blad
  )
  echo Pobieram cyberiadę do %CEL% ...
  git clone --quiet "%REPO%" "%CEL%" || goto :blad
  echo [OK] Cyberiada pobrana.
)
echo.

rem --- 3. Instalacja i pytania ---
cd /d "%CEL%"
python -m pip install --quiet --disable-pip-version-check --user pyyaml || goto :blad
python -X utf8 "%CEL%\narzedzia\instaluj.py" %*
if errorlevel 1 goto :blad

echo.
echo ================================================
echo   Gotowe! Co dalej:
echo ================================================
echo   1. Zamknij to okno.
echo   2. Otwórz PowerShell: menu Start, wpisz "PowerShell", Enter.
echo   3. Wpisz:  claude   i naciśnij Enter. Otworzy się czat z Claude (za pierwszym razem zalogujesz się).
echo   4. Dopiero W TYM CZACIE (nie w samym PowerShell) wpisz:  /nowy-projekt mojprojekt
echo      (nazwa bez spacji i polskich liter). Claude założy projekt i powie, kiedy skończy.
echo   5. Zamknij czat (wpisz /exit), a potem w PowerShell wpisz:  klapek mojprojekt
echo Instalator możesz uruchomić jeszcze raz w każdej chwili: niczego nie zepsuje.
echo.
pause
exit /b 0

:restart
echo.
echo [!] Program się zainstalował, ale to okno jeszcze go nie widzi.
echo     Zamknij okno i kliknij instalator dwa razy jeszcze raz.
echo.
pause
exit /b 1

:blad
echo.
echo [X] Instalacja się nie udała. Przeczytaj komunikat wyżej albo zrób zdjęcie ekranu i wyślij je osobie,
echo     która poleciła Ci cyberiadę.
echo.
pause
exit /b 1

:jest_python
python -c "import sys; sys.exit(0 if sys.version_info >= (3, 10) else 1)" >nul 2>nul
exit /b %errorlevel%

:zainstaluj
echo Brakuje programu: %~1.
choice /c TN /n /m "Zainstalować %~1 teraz? [T = tak, N = nie] "
if errorlevel 2 (
  echo Bez programu %~1 cyberiada nie zadziała. Możesz go też zainstalować sam: %~3
  exit /b 1
)
where winget >nul 2>nul || (
  echo [!] Brak programu winget. Zainstaluj %~1 ze strony: %~3
  exit /b 1
)
winget install -e --id %~2 --accept-source-agreements --accept-package-agreements
call :odswiez
exit /b 0

:zainstaluj_claude
echo Brakuje programu: Claude Code.
choice /c TN /n /m "Zainstalować Claude Code teraz? [T = tak, N = nie] "
if errorlevel 2 (
  echo Bez Claude Code cyberiada nie zadziała. Instrukcja: https://code.claude.com/docs/en/setup
  exit /b 1
)
powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://claude.ai/install.ps1 | iex"
call :odswiez
exit /b 0

:odswiez
rem Świeży PATH z rejestru (po instalacji programów to okno widzi je od razu) + folder Claude Code.
for /f "usebackq delims=" %%p in (`powershell -NoProfile -Command "[Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')"`) do set "PATH=%%p;%USERPROFILE%\.local\bin"
exit /b 0
