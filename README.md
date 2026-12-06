# Analyse exploratoire du catalogue Disney+ avec Pandas et Plotly

## Objectif

Étudier le catalogue de la plateforme **Disney+** (films et séries) : sa composition, son évolution
dans le temps, ses genres, ses durées et ses pays de production. L'étude s'appuie sur **Pandas** pour
préparer et interroger les données, et sur **Plotly** pour les représenter sous forme de graphiques
interactifs.

## Jeu de données

**Disney+ Movies and TV Shows** — Kaggle :
<https://www.kaggle.com/datasets/shivamb/disney-movies-and-tv-shows>

Le fichier `data/raw/disney_plus_titles.csv` compte une ligne par titre et 12 colonnes :
`show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description`.

Particularités du format :

- `date_added` est écrit en toutes lettres (`"November 26, 2021"`) ;
- `duration` vaut `"91 min"` pour un film et `"2 Seasons"` pour une série ;
- `country`, `cast` et `listed_in` contiennent des listes séparées par des virgules.

La carte des pays utilise aussi `data/external/country_iso_codes.csv` (colonnes `country` et
`iso_alpha`), qui associe chaque nom de pays à son code ISO à trois lettres.

## Méthode

L'étude se déroule en trois temps, un notebook pour chacun :

1. **Nettoyage** — `notebooks/01_cleaning.ipynb`
   Lecture du fichier brut, valeurs manquantes, identifiant `show_id` en index, conversion des dates,
   séparation de la durée en minutes (films) et en saisons (séries), éclatement des pays, genres et
   acteurs en tables séparées, ajout de l'année, du mois et du jour d'ajout, vérification des codes
   ISO. Les fichiers obtenus sont enregistrés dans `data/processed/`.
2. **Analyse** — `notebooks/02_analysis.ipynb`
   Taille du catalogue, part des films et des séries, ajouts par année et par jour de la semaine,
   genres et acteurs les plus présents, pays producteur de documentaires, nombre moyen de saisons,
   durée des films, recherche d'un mot-clé dans les descriptions. Les résultats sont regroupés dans
   `reports/key_findings.csv`.
3. **Visualisation** — `notebooks/03_visualisation.ipynb`
   Huit graphiques Plotly : titres par année de sortie, ajouts par mois, évolution mensuelle des
   ajouts, durée des films, répartition des genres, genres des séries, saisons selon l'année de
   sortie et carte des pays de production. Les figures sont enregistrées en HTML dans
   `reports/figures/`.

## Structure

```
.
├── config.py                  # chemins, palette, fonctions partagées
├── requirements.txt
├── data/
│   ├── raw/                   # disney_plus_titles.csv
│   ├── external/              # country_iso_codes.csv (colonnes country, iso_alpha)
│   └── processed/             # fichiers nettoyés et tables éclatées (générés)
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_visualisation.ipynb
└── reports/
    ├── figures/               # 01_… à 08_… (.html)
    └── key_findings.csv       # généré par 02_analysis
```

## Exécution

1. Installer les dépendances :

   ```bash
   pip install -r requirements.txt
   ```

2. Vérifier que les fichiers de données sont en place :
   - `data/raw/disney_plus_titles.csv` ;
   - `data/external/country_iso_codes.csv` (colonnes `country` et `iso_alpha`).

3. Lancer Jupyter :

   ```bash
   jupyter notebook
   ```

4. Ouvrir et exécuter les notebooks **dans l'ordre** (menu *Kernel → Restart & Run All*) :
   `01_cleaning.ipynb` → `02_analysis.ipynb` → `03_visualisation.ipynb`.
   Chaque notebook utilise les fichiers produits par le précédent.

Le mot-clé recherché dans les descriptions (par défaut `christmas`) se modifie dans `config.py`
(`KEYWORD`).

Remarque : les figures HTML chargent Plotly depuis un CDN ; une connexion Internet est nécessaire
pour les ouvrir.

## Résultats clés

*À compléter après l'exécution complète (voir `reports/key_findings.csv`).*

| Indicateur | Résultat |
|---|---|
| Nombre de titres | … |
| Répartition Movie / TV Show | … |
| Année avec le plus d'ajouts | … |
| Top 5 catégories | … |
| Top 5 acteurs (États-Unis) | … |
| Jour avec le plus d'ajouts | … |
| Pays avec le plus de documentaires | … |
| Nombre moyen de saisons | … |
| Durée des films (1er quartile / médiane / 3e quartile) | … |
| Titres contenant « christmas » | … |
