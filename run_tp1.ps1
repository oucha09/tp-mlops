
# 1. Generer les donnees
python donnees.py

# Verifier si la generation a reussi
if ($LASTEXITCODE -ne 0) {
    throw "Erreur pendant la generation des donnees"
}

# 2. Lancer les cinq entrainements
foreach ($p in '100 4', '200 8', '300 12', '500 16', '600 24') {

    $a = $p -split ' '

    Write-Host "Entrainement : $($a[0]) arbres, profondeur $($a[1])"

    python src/train.py $a[0] $a[1]

    if ($LASTEXITCODE -ne 0) {
        throw "Erreur pendant un entrainement"
    }
}

Write-Host "TP1 termine - consultez http://127.0.0.1:5000"
