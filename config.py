"""Configuration partagée par les notebooks du projet EDA Disney+.

Les notebooks font :
    import sys; sys.path.append("..")
    import config as cfg
"""
import os
from pathlib import Path

import pandas as pd

# --- Chemins -----------------------------------------------------------------
ROOT = Path(__file__).resolve().parent
PLATFORM = "Disney+"

RAW_FILE = Path(os.environ.get("RAW_FILE", ROOT / "data" / "raw" / "disney_plus_titles.csv"))
if not RAW_FILE.is_absolute():  # chemin relatif → relatif à la racine du projet
    RAW_FILE = ROOT / RAW_FILE
KEYWORD = os.environ.get("KEYWORD", "christmas")  # mot-clé de la question 10

PROCESSED = ROOT / "data" / "processed"
EXTERNAL = ROOT / "data" / "external"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"

CLEAN_FILE = PROCESSED / "titles_cleaning.csv"
COUNTRIES_FILE = PROCESSED / "countries_exploded.csv"
CATEGORIES_FILE = PROCESSED / "categories_exploded.csv"
CAST_FILE = PROCESSED / "cast_list.csv"
ISO_FILE = EXTERNAL / "country_iso_codes.csv"
FINDINGS_FILE = REPORTS / "key_findings.csv"

# --- Style des graphiques ----------------------------------------------------
COLORS = {"Movie": "#1f4e9c", "TV Show": "#e8a33d"}
TEMPLATE = "plotly_white"

ENCODINGS = ("utf-8", "utf-8-sig", "latin-1", "cp1252")


def read_csv_any_encoding(path, **kwargs):
    """Lit un CSV en essayant plusieurs encodages ; affiche celui qui a fonctionné."""
    last_error = None
    for enc in ENCODINGS:
        try:
            df = pd.read_csv(path, encoding=enc, **kwargs)
            print(f"Fichier lu avec l'encodage : {enc}")
            return df
        except UnicodeDecodeError as err:
            last_error = err
    raise ValueError(f"Impossible de lire {path} avec {ENCODINGS}") from last_error


def load_clean():
    """Charge le jeu nettoyé (index show_id, date_added en datetime)."""
    return pd.read_csv(CLEAN_FILE, index_col="show_id", parse_dates=["date_added"])


def load_exploded(path):
    """Charge une table « éclatée » (une ligne par valeur), indexée par show_id."""
    return pd.read_csv(path, index_col="show_id")


def save_fig(fig, name):
    """Enregistre une figure en HTML (toujours) et en PNG (si kaleido fonctionne)."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    html_path = FIGURES / f"{name}.html"
    fig.write_html(html_path, include_plotlyjs="cdn")
    print(f"HTML enregistré : {html_path.relative_to(ROOT)}")
    try:
        png_path = FIGURES / f"{name}.png"
        fig.write_image(png_path, width=1100, height=600, scale=2)
        print(f"PNG enregistré  : {png_path.relative_to(ROOT)}")
    except Exception as err:  # kaleido absent ou navigateur indisponible
        print(f"PNG non généré ({type(err).__name__}) — le HTML suffit.")
