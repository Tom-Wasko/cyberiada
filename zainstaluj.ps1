# Instalator cyberiady: .\zainstaluj.ps1 [-Sprawdz] [-BezPamieci] [-Profil] [-Przenies]
#   -Profil    formularz jeszcze raz (poprzednie odpowiedzi jako domyślne)
#   -Przenies  przenosi stare pliki autora (preferencje, projekty, skrzynka) z repo do ~/.cyberiada
param([switch]$Sprawdz, [switch]$BezPamieci, [switch]$Profil, [switch]$Przenies)
$argumenty = @()
if ($Sprawdz) { $argumenty += '--sprawdz' }
if ($BezPamieci) { $argumenty += '--bez-pamieci' }
if ($Profil) { $argumenty += '--profil' }
if ($Przenies) { $argumenty += '--przenies' }
python -m pip install --quiet --user pyyaml
python -X utf8 "$PSScriptRoot\narzedzia\instaluj.py" @argumenty
exit $LASTEXITCODE
