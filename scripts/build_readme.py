#!/usr/bin/env python3
"""
Génère les visuels SVG modulaires (polices Geist, Instrument Serif italic et
JetBrains Mono embarquées en base64) ainsi que README.md pour le dépôt
gpenessot/awesome-dirty-datasets.

Usage :
  uv run python scripts/build_readme.py
"""

from __future__ import annotations

import base64
from pathlib import Path
from urllib.parse import quote
from xml.sax.saxutils import escape as xml_escape

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
FONTS_DIR = ASSETS_DIR / "fonts"
README_PATH = ROOT / "README.md"

FONT_FILES = {
    "geist": FONTS_DIR / "geist-latin.woff2",
    "serif": FONTS_DIR / "instrument-serif-italic-latin.woff2",
    "mono": FONTS_DIR / "jetbrains-mono-latin.woff2",
}

FONT_BODY = "'Geist', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif"
FONT_SERIF = "'Instrument Serif', Georgia, 'Times New Roman', serif"
FONT_MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

UTM = "utm_source=github&utm_medium=repo&utm_campaign=awesome-dirty-datasets"
HARD_MODE_URL = f"https://www.mes-formations-data.fr/hard-mode?{UTM}"
PACK_INTEGRAL_URL = f"https://www.mes-formations-data.fr/pack-integral?{UTM}"
DATAGYVER_URL = "https://pim.ms/t8Oupvs"
LINKEDIN_URL = "https://linkedin.com/in/gael-penessot"

ICON_LINKEDIN = (
    "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-"
    "1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046"
    "c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286z"
    "M5.337 7.433a2.062 2.062 0 0 1-2.063-2.065 2.064 2.064 0 1 1 2.063 2.065z"
    "m1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729"
    "v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729"
    "C24 .774 23.2 0 22.222 0h.003z"
)

ICON_SUBSTACK = (
    "M22.539 8.242H1.46V5.406h21.08v2.836z"
    "M1.46 10.812V24L12 18.11 22.54 24V10.812H1.46z"
    "M22.54 0H1.46v2.836h21.08V0z"
)

SECTIONS: list[dict] = [
    {
        "id": "debutants",
        "nav_label": "Débutants",
        "nav_color": "10B981",
        "serif": "Niveau",
        "grad": "débutant.",
        "right": "3 repos · corrigés inclus",
        "cols": ("Repo", "Description", "Problèmes couverts"),
        "rows": [
            (
                "NamanGupta001/Messy-Dataset-Cleaning",
                "https://github.com/NamanGupta001/Messy-Dataset-Cleaning",
                "Un seul dataset très sale. Bon premier projet avant de passer à plus complexe.",
                "Valeurs manquantes, formats de dates incorrects, colonnes numériques avec symboles, erreurs typographiques",
            ),
            (
                "D-Arpan/DATA-CLEANING",
                "https://github.com/D-Arpan/DATA-CLEANING",
                "Collection de mini-projets de nettoyage avec NumPy et Pandas.",
                "Valeurs manquantes, doublons, formatage, standardisation",
            ),
            (
                "GahanJagadeesh/Data-cleaning",
                "https://github.com/GahanJagadeesh/Data-cleaning",
                "Dataset British Library avec gestion des valeurs manquantes sous formes multiples.",
                "Détection NaN, n/a, Nil, nettoyage avec Pandas et NumPy",
            ),
        ],
    },
    {
        "id": "python",
        "nav_label": "Python · Pandas",
        "nav_color": "EAB308",
        "serif": "Python &",
        "grad": "Pandas.",
        "right": "5 repos · données réelles",
        "cols": ("Repo", "Description", "Problèmes couverts"),
        "rows": [
            (
                "sumony2j/Data_Cleaning_Preprocessing",
                "https://github.com/sumony2j/Data_Cleaning_Preprocessing",
                "Nettoyage et preprocessing sur plusieurs datasets avec les librairies Python.",
                "Gamme complète des problèmes rencontrés en poste",
            ),
            (
                "pb111/Data-Cleaning-with-Python-and-Pandas",
                "https://github.com/pb111/Data-Cleaning-with-Python-and-Pandas",
                "Walkthrough complet des techniques de nettoyage avec NumPy et Pandas.",
                "Valeurs manquantes, outliers, doublons, structures untidy",
            ),
            (
                "mramshaw/Data-Cleaning",
                "https://github.com/mramshaw/Data-Cleaning",
                "Nettoyage du catalogue de la British Library avec Pandas + NumPy.",
                "Indexation, regex, extraction de lieux, nettoyage de texte",
            ),
            (
                "KarrieK/pandas_data_cleaning",
                "https://github.com/KarrieK/pandas_data_cleaning",
                "Guide pratique avec des données réelles issues de FOI (données gouvernementales).",
                "Conversion datetime, types de données, nettoyage de chaînes",
            ),
            (
                "Yaya-Liu/Dataset_Exploration_Practice",
                "https://github.com/Yaya-Liu/Dataset_Exploration_Practice",
                "Données NOAA sur les ouragans (données météo réelles).",
                "Normalisation, imputation, exploration structurée",
            ),
        ],
    },
    {
        "id": "multi",
        "nav_label": "Multi-outils",
        "nav_color": "38BDF8",
        "serif": "Approche",
        "grad": "multi-outils.",
        "right": "4 repos · Python, SQL, Excel, Power BI",
        "cols": ("Repo", "Description", "Outils"),
        "rows": [
            (
                "eyowhite/Messy-dataset",
                "https://github.com/eyowhite/Messy-dataset",
                "Datasets RH et santé nettoyés avec 4 outils différents. Idéal pour comparer les approches sur un même problème.",
                "Python, Excel, SQL, Power BI",
            ),
            (
                "ojalp26/Cleaning-dirty-data-samples",
                "https://github.com/ojalp26/Cleaning-dirty-data-samples",
                "8 datasets sales nettoyés avec Power Query dans Excel (ventes, clients, hôpitaux, factures).",
                "Excel Power Query",
            ),
            (
                "toheeb-olamilekan/fifa21_data_cleaning_challenge",
                "https://github.com/toheeb-olamilekan/fifa21_data_cleaning_challenge",
                "Challenge communautaire FIFA 21 (18 979 lignes, 77 colonnes) avec solutions multi-outils.",
                "Python, Excel, Power Query, SQL, Power BI",
            ),
            (
                "BukolaOdunayo/FIFA-21-DATA-CLEANING-",
                "https://github.com/BukolaOdunayo/FIFA-21-DATA-CLEANING-",
                "Même dataset FIFA 21, approche Power Query avec documentation détaillée du processus.",
                "Excel Power Query, M language",
            ),
        ],
    },
    {
        "id": "challenges",
        "nav_label": "Dirty Challenges",
        "nav_color": "A78BFA",
        "serif": "Dirty Data",
        "grad": "challenges.",
        "right": "2 repos · cas complexes",
        "cols": ("Repo", "Description", "Problèmes couverts"),
        "rows": [
            (
                "OxfordIHTM/messy-data",
                "https://github.com/OxfordIHTM/messy-data",
                "Datasets réels du Ministère de la Santé : études vaccinales et données de population.",
                "Headers comme valeurs, variables multiples dans une colonne, tables éclatées",
            ),
            (
                "Analyst-Joan/Data-Cleaning-In-SQL-FIFA-21",
                "https://github.com/Analyst-Joan/Data-Cleaning-In-SQL-FIFA-21",
                "Dataset FIFA 21 nettoyé intégralement en SQL Server, documentation pas-à-pas.",
                "Conversion d'unités (cm/pieds, kg/lbs), encodage UTF-8, retours chariot",
            ),
        ],
    },
    {
        "id": "sql",
        "nav_label": "SQL",
        "nav_color": "E879F9",
        "serif": "Nettoyage en",
        "grad": "SQL.",
        "right": "3 repos · requêtes & schémas",
        "cols": ("Repo", "Description", "Problèmes couverts"),
        "rows": [
            (
                "iweld/data_cleaning",
                "https://github.com/iweld/data_cleaning",
                "Plusieurs mini-projets SQL avec solutions documentées (club members, etc.).",
                "Doublons, regex SQL, split d'adresses, validation de plages, noms composés",
            ),
            (
                "misszeferino/Nashville-Housing-Data-Cleaning",
                "https://github.com/misszeferino/Nashville-Housing-Data-Cleaning",
                "Dataset immobilier Nashville nettoyé en SQL. Classique portfolio.",
                "Standardisation de dates, parsing d'adresses, gestion des NULL, dédoublonnage",
            ),
            (
                "vivekjari/Nashville-Housing-Data-Cleaning-using-SQL",
                "https://github.com/vivekjari/Nashville-Housing-Data-Cleaning-using-SQL",
                "Même dataset Nashville, approche MySQL avec EDA préalable.",
                "Self-join, split d'adresses, conversion de types, valeurs NULL",
            ),
        ],
    },
    {
        "id": "avance",
        "nav_label": "Avancé",
        "nav_color": "EA782B",
        "serif": "Niveau",
        "grad": "avancé.",
        "right": "2 repos · texte, dates & edge cases",
        "cols": ("Repo", "Description", "Problèmes couverts"),
        "rows": [
            (
                "underthecurve/pandas-data-cleaning-tricks",
                "https://github.com/underthecurve/pandas-data-cleaning-tricks",
                "Datasets réels avec tricks Python documentés pour maîtriser les cas limites.",
                "Encodage de caractères, types mixtes, données gouvernementales réelles",
            ),
            (
                "joshtemple/pandas-cleanup",
                "https://github.com/joshtemple/pandas-cleanup",
                "Exercice de nettoyage issu d'un talk à la Flatiron School.",
                "Pipeline de nettoyage complet de bout en bout",
            ),
        ],
    },
    {
        "id": "structures",
        "nav_label": "Structurés",
        "nav_color": "F59E0B",
        "serif": "Challenges",
        "grad": "structurés.",
        "right": "2 repos · 5 à 30 jours",
        "cols": ("Repo", "Description", "Format"),
        "rows": [
            (
                "skovv3/Kaggle-Data-Cleaning-Challenge",
                "https://github.com/skovv3/Kaggle-Data-Cleaning-Challenge",
                "Challenge Kaggle en 5 jours sur données réelles (Kickstarter, etc.).",
                "J1 manquants · J2 scaling · J3 dates · J4 encodage · J5 incohérences",
            ),
            (
                "tgnco1218/Data-Cleaning-and-Scraping-30Days",
                "https://github.com/tgnco1218/Data-Cleaning-and-Scraping-30Days",
                "Challenge 30 jours : nettoyage, scraping et visualisation.",
                "Pandas, Matplotlib, Plotly, Seaborn, outliers, encodage, label encoding",
            ),
        ],
    },
    {
        "id": "kaggle",
        "nav_label": "Kaggle sans corrigé",
        "nav_color": "F43F5E",
        "serif": "Datasets Kaggle",
        "grad": "sans corrigé.",
        "right": "4 datasets · tu construis le pipeline",
        "cols": ("Dataset", "Taille", "Ce qui est sale"),
        "rows": [
            (
                "Cafe Sales — Dirty Data",
                "https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training",
                "10 000 lignes",
                "Valeurs manquantes, incohérences, erreurs volontaires dans chaque colonne",
            ),
            (
                "FIFA 21 Raw Data",
                "https://www.kaggle.com/datasets/yagunnersya/fifa-21-messy-raw-dataset-for-cleaning-exploring",
                "18 979 lignes · 77 col.",
                "Caractères spéciaux, unités mixtes (cm/pieds, kg/lbs), types incorrects",
            ),
            (
                "Online Retail II (UCI)",
                "https://archive.ics.uci.edu/dataset/502/online+retail+ii",
                "1M+ lignes",
                "Retours produits (quantités négatives), CustomerID manquants, descriptions incohérentes",
            ),
            (
                "US Accidents",
                "https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents",
                "7,7M lignes",
                "Données géospatiales, conditions météo, nettoyage temporel à grande échelle",
            ),
        ],
    },
]


def esc(text: str) -> str:
    return xml_escape(text, {"'": "&apos;", '"': "&quot;"})


def load_fonts_base64() -> dict[str, str]:
    encoded: dict[str, str] = {}
    for key, path in FONT_FILES.items():
        if not path.exists():
            raise FileNotFoundError(f"Police manquante : {path}")
        encoded[key] = base64.b64encode(path.read_bytes()).decode("ascii")
    return encoded


def build_font_css(fonts: dict[str, str], keys: tuple[str, ...]) -> str:
    rules: list[str] = []
    if "geist" in keys:
        rules.append(
            "@font-face{font-family:'Geist';font-style:normal;font-weight:400 800;"
            f"src:url(data:font/woff2;base64,{fonts['geist']}) format('woff2');}}"
        )
    if "serif" in keys:
        rules.append(
            "@font-face{font-family:'Instrument Serif';font-style:italic;font-weight:400;"
            f"src:url(data:font/woff2;base64,{fonts['serif']}) format('woff2');}}"
        )
    if "mono" in keys:
        rules.append(
            "@font-face{font-family:'JetBrains Mono';font-style:normal;font-weight:400 700;"
            f"src:url(data:font/woff2;base64,{fonts['mono']}) format('woff2');}}"
        )
    return f"<style>{''.join(rules)}</style>"


def svg_hero(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "serif", "mono"))
    return f"""<svg viewBox="0 0 900 314" width="900" height="314" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <pattern id="dGrid" width="48" height="48" patternUnits="userSpaceOnUse">
      <path d="M 48 0 L 0 0 0 48" fill="none" stroke="rgba(139,92,246,0.12)" stroke-width="1"/>
    </pattern>
    <radialGradient id="dGlow" cx="50%" cy="10%" r="65%">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#050508" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="dBrand" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="#050508" stroke="#27272a"/>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="url(#dGrid)"/>
  <rect x="0.5" y="0.5" width="899" height="313" rx="16" fill="url(#dGlow)"/>

  <rect x="36" y="26" width="332" height="28" rx="14" fill="rgba(139,92,246,0.12)" stroke="rgba(139,92,246,0.34)"/>
  <circle cx="52" cy="40" r="3.5" fill="#34d399"/>
  <text x="65" y="44" fill="#c4b5fd" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">awesome-dirty-datasets · par @gpenessot</text>

  <text x="36" y="106" fill="#fafafa" font-family="{FONT_SERIF}" font-style="italic" font-size="45">Des datasets propres pour apprendre,</text>
  <text x="36" y="150" fill="url(#dBrand)" font-family="{FONT_BODY}" font-weight="800" font-size="38" letter-spacing="-1">des datasets sales pour progresser.</text>

  <line x1="36" y1="176" x2="864" y2="176" stroke="#27272a" stroke-width="1"/>

  <text x="36" y="206" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="15">Les tutos te donnent des CSV parfaits. En entreprise, tu hérites de fichiers Excel avec des dates</text>
  <text x="36" y="229" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="15">en 3 formats, des colonnes mixtes texte/nombre et des doublons partout. Cette liste comble le fossé.</text>

  <rect x="36" y="256" width="178" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="125" y="274" text-anchor="middle" fill="#fafafa" font-family="{FONT_MONO}" font-size="12" font-weight="600">25+ datasets vérifiés</text>
  <rect x="224" y="256" width="104" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="276" y="274" text-anchor="middle" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12" font-weight="600">4 niveaux</text>
  <rect x="338" y="256" width="256" height="28" rx="8" fill="#0e0e11" stroke="#27272a"/>
  <text x="466" y="274" text-anchor="middle" fill="#d4d4d8" font-family="{FONT_MONO}" font-size="12">Python · SQL · Excel · Power BI</text>
</svg>
"""


def svg_cta_pill(
    fonts: dict[str, str],
    label: str,
    width: int,
    *,
    primary: bool = False,
    icon_path: str | None = None,
) -> str:
    style = build_font_css(fonts, ("geist",))
    if primary:
        return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="ctaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#8b5cf6"/>
      <stop offset="100%" stop-color="#7c3aed"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="url(#ctaGrad)" stroke="rgba(196,181,253,0.4)"/>
  <text x="{width / 2:g}" y="19" text-anchor="middle" fill="#ffffff" font-family="{FONT_BODY}" font-size="12" font-weight="600">{esc(label)}</text>
</svg>
"""
    icon_markup = ""
    text_x = width / 2
    if icon_path:
        icon_markup = (
            f'  <svg x="13" y="8.5" width="13" height="13" viewBox="0 0 24 24">'
            f'<path fill="#a78bfa" d="{icon_path}"/></svg>\n'
        )
        text_x = width / 2 + 8
    return f"""<svg viewBox="0 0 {width} 30" width="{width}" height="30" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="{width - 1}" height="29" rx="14.5" fill="#0e0e11" stroke="#27272a"/>
{icon_markup}  <text x="{text_x:g}" y="19" text-anchor="middle" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(label)}</text>
</svg>
"""


def svg_progression(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "mono"))
    return f"""<svg viewBox="0 0 900 132" width="900" height="132" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="899" height="131" rx="16" fill="#0e0e11" stroke="#27272a"/>
  <text x="24" y="28" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">PROGRESSION RECOMMANDÉE · DU NOTEBOOK SEUL AUX PRATIQUES D&apos;ÉQUIPE</text>

  <rect x="24" y="42" width="198" height="72" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="36" y="62" fill="#34d399" font-family="{FONT_MONO}" font-size="12">01 · DÉBUTANT</text>
  <text x="36" y="82" fill="#fafafa" font-family="{FONT_BODY}" font-size="13.5" font-weight="700">CSV &amp; Pandas</text>
  <text x="36" y="100" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">Avec solutions · ici</text>

  <rect x="234" y="42" width="198" height="72" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="246" y="62" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">02 · INTERMÉDIAIRE</text>
  <text x="246" y="82" fill="#fafafa" font-family="{FONT_BODY}" font-size="13.5" font-weight="700">SQL &amp; Multi-outils</text>
  <text x="246" y="100" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">Jointures, regex · ici</text>

  <rect x="444" y="42" width="198" height="72" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="456" y="62" fill="#e879f9" font-family="{FONT_MONO}" font-size="12">03 · AVANCÉ</text>
  <text x="456" y="82" fill="#fafafa" font-family="{FONT_BODY}" font-size="13.5" font-weight="700">Kaggle sans corrigé</text>
  <text x="456" y="100" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">Seul face aux données</text>

  <rect x="654" y="42" width="222" height="72" rx="10" fill="#1a130e" stroke="#ea782b"/>
  <text x="666" y="62" fill="#fb923c" font-family="{FONT_MONO}" font-size="12" font-weight="600">04 · HARD MODE 1:1</text>
  <text x="666" y="82" fill="#fafafa" font-family="{FONT_BODY}" font-size="13.5" font-weight="700">L&apos;anti-bootcamp data</text>
  <text x="666" y="100" fill="#fdba74" font-family="{FONT_BODY}" font-size="12">Git · software eng. · IA</text>
</svg>
"""


def svg_heading(
    fonts: dict[str, str], serif_part: str, grad_part: str, right_label: str, grad_id: str
) -> str:
    style = build_font_css(fonts, ("geist", "serif", "mono"))
    return f"""<svg viewBox="0 0 900 44" width="900" height="44" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="hg-{grad_id}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <text x="0" y="30" fill="#fafafa" font-family="{FONT_SERIF}" font-style="italic" font-size="30">{esc(serif_part)}<tspan fill="url(#hg-{grad_id})" font-family="{FONT_BODY}" font-style="normal" font-weight="700" font-size="24" dx="7">{esc(grad_part)}</tspan></text>
  <text x="900" y="28" text-anchor="end" fill="#71717a" font-family="{FONT_MONO}" font-size="12">{esc(right_label)}</text>
  <line x1="0" y1="42" x2="900" y2="42" stroke="#27272a" stroke-width="1"/>
</svg>
"""


def svg_callout_mid(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "mono"))
    return f"""<svg viewBox="0 0 900 112" width="900" height="112" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="midForge" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#1b130e"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="111" rx="16" fill="url(#midForge)" stroke="#ea782b" stroke-opacity="0.55"/>
  <text x="26" y="33" fill="#fafafa" font-family="{FONT_BODY}" font-size="16" font-weight="700">Prêt à mettre les mains dans le cambouis ?</text>
  <text x="26" y="55" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13">Hard Mode est un anti-bootcamp : Git en équipe, bonnes pratiques de software engineering</text>
  <text x="26" y="73" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13">et dev agentique appliqué à la data — sous revue de code exigeante.</text>
  <text x="26" y="95" fill="#fb923c" font-family="{FONT_MONO}" font-size="12">Hard Mode 1:1 · 10 semaines · 1 PR par semaine relue par écrit</text>
  <rect x="704" y="37" width="170" height="38" rx="10" fill="#ea782b"/>
  <text x="777" y="60.5" text-anchor="middle" fill="#120f0d" font-family="{FONT_BODY}" font-size="13" font-weight="700">Voir Hard Mode</text>
  <svg x="844" y="49" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#120f0d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>
  </svg>
</svg>
"""


def svg_methode(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "mono"))
    return f"""<svg viewBox="0 0 900 124" width="900" height="124" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="899" height="123" rx="16" fill="#0e0e11" stroke="#27272a"/>
  <text x="26" y="30" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">COMMENT UTILISER CETTE LISTE</text>
  <text x="874" y="30" text-anchor="end" fill="#71717a" font-family="{FONT_BODY}" font-size="12">Le meilleur projet portfolio : un dataset sale rendu exploitable</text>

  <rect x="26" y="46" width="160" height="58" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="38" y="66" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">01</text>
  <text x="38" y="86" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">Choisis ton niveau</text>

  <rect x="198" y="46" width="160" height="58" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="210" y="66" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">02</text>
  <text x="210" y="86" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">Clone le dépôt</text>

  <rect x="370" y="46" width="160" height="58" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="382" y="66" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">03</text>
  <text x="382" y="86" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">Nettoie sans solution</text>

  <rect x="542" y="46" width="160" height="58" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="554" y="66" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">04</text>
  <text x="554" y="86" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">Compare ta méthode</text>

  <rect x="714" y="46" width="160" height="58" rx="10" fill="#141417" stroke="#27272a"/>
  <text x="726" y="66" fill="#a78bfa" font-family="{FONT_MONO}" font-size="12">05</text>
  <text x="726" y="86" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">Documente &amp; publie</text>
</svg>
"""


def svg_hard_mode(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "serif", "mono"))
    return f"""<svg viewBox="0 0 900 268" width="900" height="268" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <linearGradient id="hmFull" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#19120d"/>
      <stop offset="100%" stop-color="#0e0e11"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="899" height="267" rx="16" fill="url(#hmFull)" stroke="#352922"/>

  <rect x="32" y="24" width="214" height="25" rx="12.5" fill="rgba(234,120,43,0.16)" stroke="rgba(234,120,43,0.42)"/>
  <text x="48" y="40.5" fill="#fdba74" font-family="{FONT_BODY}" font-size="11.5" font-weight="700">ANTI-BOOTCAMP · 10 SEMAINES</text>
  <rect x="256" y="24" width="154" height="25" rx="12.5" fill="rgba(255,255,255,0.05)" stroke="#352922"/>
  <text x="272" y="40.5" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="12" font-weight="500">Accompagnement 1:1</text>
  <rect x="420" y="24" width="144" height="25" rx="12.5" fill="rgba(251,191,36,0.10)" stroke="rgba(251,191,36,0.28)"/>
  <text x="436" y="40.5" fill="#fcd34d" font-family="{FONT_BODY}" font-size="12" font-weight="500">2 entrées par mois</text>

  <text x="32" y="86" fill="#fafafa" font-family="{FONT_BODY}" font-size="28" font-weight="800">Hard<tspan fill="#ea782b">·</tspan>Mode</text>
  <text x="194" y="85" fill="#d4d4d8" font-family="{FONT_SERIF}" font-style="italic" font-size="25">— l&apos;anti-bootcamp data, les mains dans le cambouis</text>

  <text x="32" y="114" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="13.5">Nettoyer un CSV seul ne prépare pas au travail en équipe. Ici, tu progresses en livrant du code relu chaque semaine.</text>

  <rect x="32" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="46" y="154" fill="#fb923c" font-family="{FONT_MONO}" font-size="11.5">01 · GIT EN ÉQUIPE</text>
  <text x="46" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Branches, pull requests, revues</text>
  <text x="46" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">de code et historique propre.</text>

  <rect x="316" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="330" y="154" fill="#fbbf24" font-family="{FONT_MONO}" font-size="11.5">02 · SOFTWARE ENGINEERING</text>
  <text x="330" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Tests, CI, architecture modulaire,</text>
  <text x="330" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">qualité et mise en production.</text>

  <rect x="600" y="132" width="268" height="70" rx="12" fill="#191411" stroke="#352922"/>
  <text x="614" y="154" fill="#c4b5fd" font-family="{FONT_MONO}" font-size="11.5">03 · DEV AGENTIQUE DATA</text>
  <text x="614" y="174" fill="#e4e4e7" font-family="{FONT_BODY}" font-size="12.5">Piloter des agents IA avec méthode,</text>
  <text x="614" y="191" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12">vérifier et défendre chaque ligne.</text>

  <rect x="32" y="218" width="256" height="32" rx="10" fill="#ea782b"/>
  <text x="50" y="238.5" fill="#120f0d" font-family="{FONT_BODY}" font-size="13" font-weight="700">Voir le programme et candidater</text>
  <svg x="260" y="227" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#120f0d" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>
  </svg>
  <text x="308" y="238.5" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="12.5">1 PR/semaine · revue écrite sous 48h · 2 dépôts publics · URL en prod</text>
</svg>
"""


def svg_footer_card(
    fonts: dict[str, str],
    kicker: str,
    title: str,
    subtitle: str,
    accent: str,
    fill: str,
    stroke: str,
) -> str:
    style = build_font_css(fonts, ("geist",))
    return f"""<svg viewBox="0 0 292 94" width="292" height="94" xmlns="http://www.w3.org/2000/svg">
  <defs>{style}</defs>
  <rect x="0.5" y="0.5" width="291" height="93" rx="14" fill="{fill}" stroke="{stroke}"/>
  <text x="20" y="27" fill="#71717a" font-family="{FONT_BODY}" font-size="12" font-weight="500">{esc(kicker)}</text>
  <text x="20" y="54" fill="#fafafa" font-family="{FONT_BODY}" font-size="16.5" font-weight="700">{esc(title)}</text>
  <text x="20" y="77" fill="{accent}" font-family="{FONT_BODY}" font-size="12.5" font-weight="500">{esc(subtitle)}</text>
</svg>
"""


def svg_social_preview(fonts: dict[str, str]) -> str:
    style = build_font_css(fonts, ("geist", "serif", "mono"))
    return f"""<svg viewBox="0 0 1280 640" width="1280" height="640" xmlns="http://www.w3.org/2000/svg">
  <defs>
    {style}
    <pattern id="ogGrid" width="60" height="60" patternUnits="userSpaceOnUse">
      <path d="M 60 0 L 0 0 0 60" fill="none" stroke="rgba(139,92,246,0.14)" stroke-width="1"/>
    </pattern>
    <radialGradient id="ogGlow" cx="72%" cy="22%" r="60%">
      <stop offset="0%" stop-color="#7c3aed" stop-opacity="0.34"/>
      <stop offset="100%" stop-color="#050508" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ogForge" cx="85%" cy="85%" r="45%">
      <stop offset="0%" stop-color="#ea782b" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#050508" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="ogBrand" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#d946ef"/>
    </linearGradient>
  </defs>
  <rect width="1280" height="640" fill="#050508"/>
  <rect width="1280" height="640" fill="url(#ogGrid)"/>
  <rect width="1280" height="640" fill="url(#ogGlow)"/>
  <rect width="1280" height="640" fill="url(#ogForge)"/>

  <rect x="68" y="58" width="510" height="40" rx="20" fill="rgba(139,92,246,0.14)" stroke="rgba(139,92,246,0.38)"/>
  <circle cx="92" cy="78" r="5" fill="#34d399"/>
  <text x="110" y="84" fill="#c4b5fd" font-family="{FONT_MONO}" font-size="17">github.com/gpenessot/awesome-dirty-datasets</text>

  <text x="68" y="210" fill="#fafafa" font-family="{FONT_SERIF}" font-style="italic" font-size="78">Des datasets propres pour apprendre,</text>
  <text x="68" y="288" fill="url(#ogBrand)" font-family="{FONT_BODY}" font-weight="800" font-size="68" letter-spacing="-2">des datasets sales pour progresser.</text>

  <text x="68" y="362" fill="#d4d4d8" font-family="{FONT_BODY}" font-size="25">25+ dépôts gratuits pour s&apos;entraîner au vrai nettoyage de données :</text>
  <text x="68" y="398" fill="#a1a1aa" font-family="{FONT_BODY}" font-size="23">Python · Pandas · Polars · SQL · DuckDB · Excel · Power BI</text>

  <rect x="68" y="476" width="1144" height="102" rx="18" fill="#130f0c" stroke="#ea782b"/>
  <text x="100" y="518" fill="#fb923c" font-family="{FONT_MONO}" font-size="16" font-weight="600">HARD MODE 1:1 · L&apos;ANTI-BOOTCAMP DATA</text>
  <text x="100" y="552" fill="#fafafa" font-family="{FONT_BODY}" font-size="22" font-weight="600">Git en équipe · software engineering · dev agentique pour la data</text>
  <text x="1178" y="535" text-anchor="end" fill="#a78bfa" font-family="{FONT_MONO}" font-size="18">mes-formations-data.fr</text>
</svg>
"""


def shields_nav_badge(label: str, count: int, color: str) -> str:
    safe_label = quote(label.replace("-", "--").replace("_", "__"), safe="")
    return (
        f"https://img.shields.io/badge/{safe_label}-{count}-{color}"
        "?style=flat&labelColor=141417"
    )


def render_table(cols: tuple[str, str, str], rows: list[tuple[str, str, str, str]]) -> str:
    lines = [
        f"| {cols[0]} | {cols[1]} | {cols[2]} |",
        "| --- | --- | --- |",
    ]
    for name, url, col2, col3 in rows:
        lines.append(f"| [{name}]({url}) | {col2} | {col3} |")
    return "\n".join(lines)


def build_readme() -> str:
    nav_badges = "\n".join(
        f'  <a href="#{s["id"]}"><img src="{shields_nav_badge(s["nav_label"], len(s["rows"]), s["nav_color"])}" alt="{s["nav_label"]} ({len(s["rows"])})" /></a>'
        for s in SECTIONS
    )

    parts: list[str] = [
        f"""<p align="center">
  <a href="{HARD_MODE_URL}">
    <img src="assets/hero.svg" alt="Awesome Dirty Datasets par @gpenessot : des datasets propres pour apprendre, des datasets sales pour progresser." width="100%" />
  </a>
</p>

<p align="center">
  <a href="{HARD_MODE_URL}"><img src="assets/cta-hard-mode.svg" alt="Hard Mode 1:1" height="30" /></a>
  <a href="#debutants"><img src="assets/cta-datasets.svg" alt="Parcourir les datasets" height="30" /></a>
  <a href="{DATAGYVER_URL}"><img src="assets/cta-datagyver.svg" alt="DataGyver · 1 500+" height="30" /></a>
  <a href="{LINKEDIN_URL}"><img src="assets/cta-linkedin.svg" alt="LinkedIn · 30k+" height="30" /></a>
</p>

<p align="center">
  <a href="{HARD_MODE_URL}">
    <img src="assets/progression.svg" alt="Progression recommandée : Débutant, Intermédiaire, Avancé, Hard Mode 1:1" width="100%" />
  </a>
</p>

<p align="center">
{nav_badges}
</p>"""
    ]

    for section in SECTIONS:
        sid = section["id"]
        alt = f'{section["serif"]} {section["grad"]} ({section["right"]})'
        table_md = render_table(section["cols"], section["rows"])
        block = f"""<a id="{sid}"></a>
<p align="center"><img src="assets/heading-{sid}.svg" alt="{alt}" width="100%" /></p>

{table_md}"""
        if sid == "kaggle":
            block += (
                "\n\n> **Ressource complémentaire** — "
                "[Kaggle Learn : Data Cleaning](https://www.kaggle.com/learn/data-cleaning) "
                "· Micro-cours gratuit en 5 leçons avec exercices interactifs."
            )
        parts.append(block)

        if sid == "sql":
            parts.append(
                f"""<p align="center">
  <a href="{HARD_MODE_URL}">
    <img src="assets/callout-hard-mode.svg" alt="Hard Mode : l'anti-bootcamp data pour apprendre Git en équipe, les bonnes pratiques de software engineering et le dev agentique" width="100%" />
  </a>
</p>"""
            )

    parts.append(
        f"""<p align="center">
  <img src="assets/methode.svg" alt="Comment utiliser cette liste en 5 étapes" width="100%" />
</p>

<p align="center">
  <a href="{HARD_MODE_URL}">
    <img src="assets/hard-mode.svg" alt="Hard Mode : l'anti-bootcamp data, les mains dans le cambouis (Git en équipe, software engineering, dev agentique pour la data)" width="100%" />
  </a>
</p>

<p align="center">
  <a href="{HARD_MODE_URL}"><img src="assets/footer-hard-mode.svg" alt="Hard Mode — Anti-bootcamp 1:1" width="32%" /></a>
  <a href="{DATAGYVER_URL}"><img src="assets/footer-datagyver.svg" alt="DataGyver — Newsletter gratuite" width="32%" /></a>
  <a href="{PACK_INTEGRAL_URL}"><img src="assets/footer-pack-integral.svg" alt="Pack Intégral — Les 4 formations · 347 €" width="32%" /></a>
</p>

---

### Contribuer

Tu connais un dépôt avec des données réellement sales et une solution documentée ? Ouvre une pull request.

- Le dataset doit être réellement sale (pas juste deux `NULL` à remplacer)
- Le dépôt doit contenir une solution ou une documentation claire du processus
- Pas de dépôts abandonnés sans README

*Maintenu par [@gpenessot](https://github.com/gpenessot) · Newsletter [DataGyver]({DATAGYVER_URL}) · [Hard Mode 1:1]({HARD_MODE_URL})*
"""
    )

    return "\n\n".join(parts)


def main() -> None:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    fonts = load_fonts_base64()

    svgs: dict[str, str] = {
        "hero.svg": svg_hero(fonts),
        "cta-hard-mode.svg": svg_cta_pill(fonts, "Hard Mode 1:1", 124, primary=True),
        "cta-datasets.svg": svg_cta_pill(fonts, "Parcourir les datasets", 162),
        "cta-datagyver.svg": svg_cta_pill(
            fonts, "DataGyver · 1 500+", 162, icon_path=ICON_SUBSTACK
        ),
        "cta-linkedin.svg": svg_cta_pill(
            fonts, "LinkedIn · 30k+", 146, icon_path=ICON_LINKEDIN
        ),
        "progression.svg": svg_progression(fonts),
        "callout-hard-mode.svg": svg_callout_mid(fonts),
        "methode.svg": svg_methode(fonts),
        "hard-mode.svg": svg_hard_mode(fonts),
        "footer-hard-mode.svg": svg_footer_card(
            fonts,
            "Anti-bootcamp · 1:1",
            "Hard Mode",
            "Git · software eng. · dev agentique",
            "#fb923c",
            "#17110d",
            "#ea782b",
        ),
        "footer-datagyver.svg": svg_footer_card(
            fonts,
            "Newsletter gratuite",
            "DataGyver",
            "1 500+ abonnés · chaque semaine",
            "#e879f9",
            "#0e0e11",
            "#27272a",
        ),
        "footer-pack-integral.svg": svg_footer_card(
            fonts,
            "Les 4 formations · 347 €",
            "Pack Intégral",
            "Au lieu de 692 € · accès à vie",
            "#a78bfa",
            "#12101a",
            "rgba(139,92,246,0.42)",
        ),
        "social-preview.svg": svg_social_preview(fonts),
    }

    for section in SECTIONS:
        svgs[f"heading-{section['id']}.svg"] = svg_heading(
            fonts,
            section["serif"],
            section["grad"],
            section["right"],
            section["id"],
        )

    for filename, content in svgs.items():
        (ASSETS_DIR / filename).write_text(content, encoding="utf-8", newline="\n")

    README_PATH.write_text(build_readme(), encoding="utf-8", newline="\n")
    print(f"Généré {len(svgs)} SVGs dans {ASSETS_DIR} et {README_PATH.name}.")


if __name__ == "__main__":
    main()
