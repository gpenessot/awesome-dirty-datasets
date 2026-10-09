# Awesome Data Cleaning Practice

> Datasets propres pour apprendre, datasets sales pour progresser.
> Cette liste regroupe des repos GitHub avec des jeux de données volontairement "sales" pour s'entraîner au nettoyage de données.

Les tutos te donnent des CSV parfaits.
En entreprise, tu hérites de fichiers Excel avec des dates en 3 formats, des colonnes mixtes texte/nombre et des doublons partout.

Cette liste comble le fossé.

---

## Sommaire

- [Debutants](#debutants)
- [Python / Pandas](#python--pandas)
- [Multi-outils (Python, SQL, Excel, Power BI)](#multi-outils-python-sql-excel-power-bi)
- [Dirty Data Challenges](#dirty-data-challenges)
- [SQL](#sql)
- [Avance (texte, dates, edge cases)](#avance-texte-dates-edge-cases)
- [Challenges structures](#challenges-structures)
- [Datasets Kaggle (dirty by design)](#datasets-kaggle-dirty-by-design)
- [Ressources complementaires](#ressources-complementaires)

---

## Debutants

| Repo | Description | Problemes couverts |
|------|-------------|-------------------|
| [NamanGupta001/Messy-Dataset-Cleaning](https://github.com/NamanGupta001/Messy-Dataset-Cleaning) | Un seul dataset très sale. Bon premier projet avant de passer à plus complexe | Valeurs manquantes, formats de dates incorrects, colonnes numériques avec symboles, erreurs typographiques |
| [D-Arpan/DATA-CLEANING](https://github.com/D-Arpan/DATA-CLEANING) | Collection de mini-projets de nettoyage avec NumPy et Pandas | Valeurs manquantes, doublons, formatage, standardisation |
| [GahanJagadeesh/Data-cleaning](https://github.com/GahanJagadeesh/Data-cleaning) | Dataset British Library avec gestion des valeurs manquantes sous formes multiples | Détection NaN, n/a, Nil, nettoyage avec Pandas et NumPy |

## Python / Pandas

| Repo | Description | Problemes couverts |
|------|-------------|-------------------|
| [sumony2j/Data_Cleaning_Preprocessing](https://github.com/sumony2j/Data_Cleaning_Preprocessing) | Nettoyage et preprocessing sur plusieurs datasets avec les librairies Python | Gamme complète des problèmes rencontrés en poste |
| [pb111/Data-Cleaning-with-Python-and-Pandas](https://github.com/pb111/Data-Cleaning-with-Python-and-Pandas) | Walkthrough complet des techniques de nettoyage avec NumPy et Pandas | Valeurs manquantes, outliers, doublons, structures untidy |
| [mramshaw/Data-Cleaning](https://github.com/mramshaw/Data-Cleaning) | Nettoyage du catalogue de la British Library avec Pandas + NumPy | Indexation, regex, extraction de lieux, nettoyage de texte |
| [KarrieK/pandas_data_cleaning](https://github.com/KarrieK/pandas_data_cleaning) | Guide pratique avec des données réelles issues de FOI (données gouvernementales) | Conversion datetime, types de données, nettoyage de chaînes |
| [Yaya-Liu/Dataset_Exploration_Practice](https://github.com/Yaya-Liu/Dataset_Exploration_Practice) | Données NOAA sur les ouragans (données météo réelles) | Normalisation, imputation, exploration structurée |

## Multi-outils (Python, SQL, Excel, Power BI)

| Repo | Description | Outils |
|------|-------------|--------|
| [eyowhite/Messy-dataset](https://github.com/eyowhite/Messy-dataset) | Datasets RH et santé nettoyés avec 4 outils différents. Idéal pour comparer les approches sur un même problème | Python, Excel, SQL, Power BI |
| [ojalp26/Cleaning-dirty-data-samples](https://github.com/ojalp26/Cleaning-dirty-data-samples) | 8 datasets sales nettoyés avec Power Query dans Excel. Ventes, clients, hôpitaux, factures | Excel Power Query |
| [toheeb-olamilekan/fifa21_data_cleaning_challenge](https://github.com/toheeb-olamilekan/fifa21_data_cleaning_challenge) | Challenge communautaire FIFA 21 (18 979 lignes, 77 colonnes) avec solutions multi-outils | Python, Excel, Power Query, SQL, Power BI |
| [BukolaOdunayo/FIFA-21-DATA-CLEANING-](https://github.com/BukolaOdunayo/FIFA-21-DATA-CLEANING-) | Même dataset FIFA 21, approche Power Query avec documentation détaillée du processus | Excel Power Query, M language |

## Dirty Data Challenges

| Repo | Description | Problemes couverts |
|------|-------------|-------------------|
| [OxfordIHTM/messy-data](https://github.com/OxfordIHTM/messy-data) | Datasets réels du Ministère de la Santé : études vaccinales, données de population. Plus difficile que la plupart des datasets d'entraînement | Headers comme valeurs, variables multiples dans une colonne, unité d'observation répartie sur plusieurs tables |
| [Analyst-Joan/Data-Cleaning-In-SQL-FIFA-21](https://github.com/Analyst-Joan/Data-Cleaning-In-SQL-FIFA-21) | Dataset FIFA 21 nettoyé intégralement en SQL Server. Documentation pas-à-pas | Conversion d'unités (cm/pieds, kg/lbs), encodage UTF-8, newline characters, standardisation |

## SQL

| Repo | Description | Problemes couverts |
|------|-------------|-------------------|
| [iweld/data_cleaning](https://github.com/iweld/data_cleaning) | Plusieurs mini-projets SQL avec solutions documentées (club members, etc.) | Doublons, regex SQL, split d'adresses, validation de plages, noms composés |
| [misszeferino/Nashville-Housing-Data-Cleaning](https://github.com/misszeferino/Nashville-Housing-Data-Cleaning) | Dataset immobilier Nashville nettoyé en SQL. Projet portfolio classique et pour cause | Standardisation de dates, parsing d'adresses, gestion des NULL, suppression de doublons |
| [vivekjari/Nashville-Housing-Data-Cleaning-using-SQL](https://github.com/vivekjari/Nashville-Housing-Data-Cleaning-using-SQL) | Même dataset Nashville, approche MySQL avec EDA préalable | Self-join, split d'adresses, conversion de types, valeurs NULL |

## Avance (texte, dates, edge cases)

| Repo | Description | Problemes couverts |
|------|-------------|-------------------|
| [underthecurve/pandas-data-cleaning-tricks](https://github.com/underthecurve/pandas-data-cleaning-tricks) | Datasets réels avec tricks Python documentés. Pour ceux qui connaissent les bases et veulent gérer les cas limites | Encodage de caractères, types mixtes, données gouvernementales réelles |
| [joshtemple/pandas-cleanup](https://github.com/joshtemple/pandas-cleanup) | Exercice de nettoyage issu d'un talk à la Flatiron School | Pipeline de nettoyage complet de bout en bout |

## Challenges structures

| Repo | Description | Format |
|------|-------------|--------|
| [skovv3/Kaggle-Data-Cleaning-Challenge](https://github.com/skovv3/Kaggle-Data-Cleaning-Challenge) | Challenge Kaggle en 5 jours avec données réelles (Kickstarter, etc.) | J1: valeurs manquantes, J2: scaling/normalisation, J3: dates, J4: encodage caractères, J5: incohérences |
| [tgnco1218/Data-Cleaning-and-Scraping-30Days](https://github.com/tgnco1218/Data-Cleaning-and-Scraping-30Days) | Challenge 30 jours : nettoyage + scraping + visualisation | Pandas, Matplotlib, Plotly, Seaborn, outliers, encodage, label encoding |

## Datasets Kaggle (dirty by design)

Ces datasets sont conçus pour être sales. Pas de solution fournie : c'est toi qui construis le pipeline.

| Dataset | Taille | Ce qui est sale |
|---------|--------|----------------|
| [Cafe Sales - Dirty Data](https://www.kaggle.com/datasets/ahmedmohamed2003/cafe-sales-dirty-data-for-cleaning-training) | 10 000 lignes | Valeurs manquantes, incohérences, erreurs volontaires dans chaque colonne |
| [FIFA 21 Raw Data](https://www.kaggle.com/datasets/yagunnersya/fifa-21-messy-raw-dataset-for-cleaning-exploring) | 18 979 lignes, 77 colonnes | Caractères spéciaux, unités mixtes (cm/pieds, kg/lbs), types incorrects |
| [Online Retail II (UCI)](https://archive.ics.uci.edu/dataset/502/online+retail+ii) | 1M+ lignes | Retours produits (quantités négatives), CustomerID manquants, descriptions incohérentes |
| [US Accidents](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) | 7.7M lignes | Données géospatiales, conditions météo, nettoyage temporel à grande échelle |

## Ressources complementaires

- [Kaggle Learn: Data Cleaning](https://www.kaggle.com/learn/data-cleaning) - Micro-cours gratuit en 5 leçons avec exercices interactifs

---

## Comment utiliser cette liste

1. Choisis un repo adapté à ton niveau
2. Clone-le
3. Nettoie le dataset SANS regarder la solution
4. Compare avec la solution du repo
5. Documente ton approche dans un notebook

Le meilleur projet portfolio, c'est un dataset sale que tu as rendu exploitable.

### La limite de cet exercice

Comparer ton résultat à *une* solution te dit si tu es tombé juste. Ça ne te dit pas
si ton raisonnement tenait, pourquoi ta jointure a doublé les montants, ni ce que
tu aurais dû vérifier avant de publier le chiffre.

C'est ce que fait **[Hard Mode](https://www.mes-formations-data.fr/hard-mode)** : tu reprends
un projet data en vrac, tu ouvres une pull request par semaine, et je relis ton code par
écrit. Dix semaines, deux dépôts publics, dix revues. Pour ceux qui ont déjà les bases et
qui bloquent dès qu'il n'y a plus de corrigé.

Et si ton sujet c'est la vitrine plutôt que la technique :
[Portfolio Impactant](https://www.mes-formations-data.fr/formation/portfolio-impactant).

---

## Contribuer

Tu connais un repo avec des données volontairement sales et des solutions documentées ? Ouvre une PR.

Critères :
- Le dataset doit être réellement sale (pas juste 2 NULL à remplacer)
- Le repo doit contenir soit une solution, soit une documentation du processus
- Pas de repos abandonnés sans README

---

*Maintenu par [@gpenessot](https://github.com/gpenessot)*
*Newsletter : [DataGyver](https://datagyver.substack.com)*