# P13 – Typologie des préfectures guinéennes selon les indicateurs socio-économiques

## 1. Présentation du projet

Ce projet a pour objectif de réaliser une typologie des préfectures de la République de Guinée à partir de plusieurs indicateurs socio-économiques.

L'objectif est d'identifier des groupes de préfectures présentant des caractéristiques similaires en matière de densité de population, d'accès à l'eau, d'électricité, d'éducation et de sécurité alimentaire.

Le projet utilise des méthodes d'analyse multivariée et de classification non supervisée :

- Analyse en Composantes Principales (ACP/PCA)
- Méthode des K-Means
- Classification Ascendante Hiérarchique (CAH)
- Score de silhouette
- Méthode du coude
- Cartographie interactive avec Folium

---

## 2. Problématique

Les préfectures guinéennes présentent des différences importantes en matière de conditions de vie et de développement socio-économique.

La problématique étudiée est donc la suivante :

> Comment regrouper les préfectures guinéennes selon leurs caractéristiques socio-économiques afin d'identifier des profils territoriaux homogènes ?

---

## 3. Données utilisées

L'analyse porte sur **33 préfectures guinéennes**.

Cinq indicateurs ont été retenus :

| Indicateur | Année |
|---|---:|
| Densité de population | 2014 |
| Accès à l'eau | 2014 |
| Électricité EDG | 2014 |
| Taux brut de scolarisation primaire (TBS) | 2014 |
| Sécurité alimentaire | 2018 |

Les données sont stockées dans le dossier :

```text
data/raw/