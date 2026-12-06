# Analyse exploratoire du catalogue Disney+

Projet réalisé dans le cadre du module **Advanced Python** — ENSA, filière Génie Informatique.

## Objectif

Appliquer deux travaux pratiques du module, initialement écrits pour le jeu de données Netflix, au
catalogue **Disney+** :

- **TP8 — EDA avec Pandas** : nettoyage des données puis réponse à 10 questions d'analyse ;
- **TP10 — Visualisation avec Plotly** : 8 graphiques interactifs (histogramme, courbe, aires,
  boîte à moustaches, camembert, treemap, nuage de points, carte choroplèthe).

## Jeu de données

**Disney+ Movies and TV Shows** — Kaggle :
<https://www.kaggle.com/datasets/shivamb/disney-movies-and-tv-shows>

Le fichier possède exactement les mêmes 12 colonnes que le jeu Netflix :
`show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description`.

> ⚠️ Les données **ne sont pas redistribuées** dans ce dépôt (licence Kaggle). Il faut télécharger
> `disney_plus_titles.csv` depuis Kaggle et le placer dans `data/raw/`. Les fichiers CSV de
> `data/raw/` et `data/processed/` sont ignorés par Git.

## Correspondance TP → notebooks

| TP | Notebook | Contenu |
|---|---|---|
| TP8 — étapes 1 à 9 | `notebooks/01_cleaning.ipynb` | import multi-encodage, colonnes « Unnamed », valeurs manquantes, `show_id` en index, conversion de `date_added`, durée (films / saisons), éclatement de `country` / `listed_in` / `cast`, variables d'ajout, codes ISO des pays, export |
| TP8 — questions 1 à 10 | `notebooks/02_analysis.ipynb` | nombre de titres, répartition Movie / TV Show, ajouts par année, top 5 catégories, top 5 acteurs (États-Unis), ajouts par jour, pays des documentaires, saisons moyennes, quartiles de durée, recherche par mot-clé → `reports/key_findings.csv` |
| TP10 — exercices 1 à 8 | `notebooks/03_visualisation.ipynb` | 8 figures Plotly enregistrées dans `reports/figures/` (HTML + PNG) |

## Structure

```
.
├── config.py                  # chemins, palette, fonctions partagées
├── requirements.txt
├── run_all.sh                 # exécute les 3 notebooks dans l'ordre
├── data/
│   ├── raw/                   # disney_plus_titles.csv (à télécharger)
│   ├── external/              # country_iso_codes.csv (généré)
│   └── processed/             # fichiers nettoyés et tables éclatées (générés)
├── notebooks/
│   ├── 01_cleaning.ipynb
│   ├── 02_analysis.ipynb
│   └── 03_visualisation.ipynb
├── reports/
│   ├── figures/               # 01_… à 08_… (.html / .png)
│   └── key_findings.csv       # généré par 02_analysis
└── tests/
    └── fixtures/sample_titles.csv   # petit échantillon au format Disney+
```

## Exécution

1. Installer les dépendances (de préférence dans un environnement virtuel) :

   ```bash
   python -m venv venv
   ```

   ```bash
   source venv/bin/activate
   ```

   ```bash
   pip install -r requirements.txt
   ```

2. Télécharger `disney_plus_titles.csv` depuis Kaggle et le placer dans `data/raw/`.

3. Lancer les trois notebooks :

   ```bash
   ./run_all.sh
   ```

Variables d'environnement optionnelles :

- `RAW_FILE` : chemin du CSV brut (absolu ou relatif à la racine du projet) ;
- `KEYWORD` : mot-clé de la question 10 (par défaut `christmas`).

Exemple, pour tester sans les données Kaggle :

```bash
RAW_FILE=tests/fixtures/sample_titles.csv ./run_all.sh
```

Remarques :

- les figures HTML chargent Plotly depuis un CDN : une connexion Internet est nécessaire pour les ouvrir ;
- l'export PNG passe par `kaleido` (qui nécessite Chrome/Chromium) ; en cas d'échec, seul le HTML est
  produit et l'exécution continue. La carte choroplèthe télécharge aussi le fond de carte depuis
  `cdn.plot.ly`.

## Résultats clés

*À compléter après l'exécution sur le jeu de données complet (voir `reports/key_findings.csv`).*

| Question | Résultat |
|---|---|
| Q1 — Nombre de titres | … |
| Q2 — Répartition Movie / TV Show | … |
| Q3 — Année avec le plus d'ajouts | … |
| Q4 — Top 5 catégories | … |
| Q5 — Top 5 acteurs (États-Unis) | … |
| Q6 — Jour avec le plus d'ajouts | … |
| Q7 — Pays avec le plus de documentaires | … |
| Q8 — Nombre moyen de saisons | … |
| Q9 — Durée des films (Q1 / médiane / Q3) | … |
| Q10 — Titres contenant « christmas » | … |
