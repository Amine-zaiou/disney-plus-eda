# Analyse exploratoire du catalogue Disney+ avec Pandas et Plotly

## Objectif

Étudier le catalogue Disney+ (films et séries) : sa composition, l'évolution des ajouts, les genres,
les durées et les pays de production, avec **Pandas** pour l'analyse et **Plotly** pour les graphiques.

## Données

- `data/raw/disney_plus_titles.csv` : catalogue Disney+, source Kaggle
  (<https://www.kaggle.com/datasets/shivamb/disney-movies-and-tv-shows>), une ligne par titre.
- `data/external/country_iso_codes.csv` : code ISO de chaque pays (colonnes `country` et
  `iso_alpha`), utilisé pour la carte.

## Structure

```
.
├── requirements.txt
├── data/
│   ├── raw/            # données brutes
│   ├── external/       # codes ISO des pays
│   └── processed/      # données nettoyées (créées par 01)
├── notebooks/
│   ├── 01_cleaning.ipynb       # nettoyage
│   ├── 02_analysis.ipynb       # analyse → reports/key_findings.csv
│   └── 03_visualisation.ipynb  # graphiques → reports/figures/
└── reports/
```

## Comment lancer

```bash
pip install -r requirements.txt
```

```bash
jupyter notebook
```

Puis exécuter les notebooks dans l'ordre : `01_cleaning` → `02_analysis` → `03_visualisation`.

L'export des graphiques en PNG utilise `kaleido` (inclus dans `requirements.txt`) ; s'il demande Chrome, exécuter une fois `plotly.io.get_chrome()`.
