#!/usr/bin/env bash
# Exécute les 3 notebooks dans l'ordre (les sorties sont enregistrées dans les notebooks).
# Variables optionnelles : RAW_FILE (chemin du CSV brut), KEYWORD (mot-clé de la question 10).
set -euo pipefail

cd "$(dirname "$0")/notebooks"

for nb in 01_cleaning.ipynb 02_analysis.ipynb 03_visualisation.ipynb; do
    echo "==> Exécution de ${nb}"
    jupyter nbconvert --to notebook --execute --inplace \
        --ExecutePreprocessor.timeout=600 "${nb}"
done

echo "Terminé. Figures : reports/figures/ — résultats : reports/key_findings.csv"
