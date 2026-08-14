import pandas as pd
from sklearn.preprocessing import StandardScaler

# ==========================================
# 1. CHARGEMENT DES DONNÉES
# ==========================================

df = pd.read_excel("data/raw/P13_donnees_prefectures_5_indicateurs.xlsx")

print("Nombre de préfectures :", len(df))

# ==========================================
# 2. SÉLECTION DES INDICATEURS
# ==========================================

variables = [
    "Densite_2014",
    "Acces_Eau_2014",
    "Electricite_EDG_2014",
    "TBS_Primaire_2014",
    "Securite_Alimentaire_2018"
]

X = df[variables]

# ==========================================
# 3. STANDARDISATION
# ==========================================

scaler = StandardScaler()

X_standardise = scaler.fit_transform(X)

# Transformer le résultat en DataFrame
X_standardise = pd.DataFrame(
    X_standardise,
    columns=variables
)

# ==========================================
# 4. AFFICHAGE
# ==========================================

print("\nDonnées standardisées :")
print(X_standardise.head())

print("\nMoyennes après standardisation :")
print(X_standardise.mean())

print("\nÉcarts-types après standardisation :")
print(X_standardise.std())



# ==========================================
# 5. ANALYSE EN COMPOSANTES PRINCIPALES
# ==========================================

from sklearn.decomposition import PCA

# Création de la PCA
pca = PCA()

# Application de la PCA
X_pca = pca.fit_transform(X_standardise)

# Variance expliquée par chaque composante
variance_expliquee = pca.explained_variance_ratio_

print("\nVariance expliquée par chaque composante :")

for i, variance in enumerate(variance_expliquee):
    print(f"Composante {i+1} : {variance*100:.2f}%")

# Variance expliquée cumulée
variance_cumulee = variance_expliquee.cumsum()

print("\nVariance expliquée cumulée :")

for i, variance in enumerate(variance_cumulee):
    print(f"Composantes 1 à {i+1} : {variance*100:.2f}%")

# ==========================================
# 6. CONTRIBUTION DES VARIABLES À LA PCA
# ==========================================

composantes = pd.DataFrame(
    pca.components_,
    columns=variables,
    index=["PC1", "PC2", "PC3", "PC4", "PC5"]
)

print("\nContributions des variables aux composantes :")
print(composantes.round(3))

# ==========================================
# 7. COORDONNÉES DES PRÉFECTURES SUR LA PCA
# ==========================================

coord_pca = pd.DataFrame(
    X_pca,
    columns=["PC1", "PC2", "PC3", "PC4", "PC5"]
)

# Ajouter les noms des préfectures
coord_pca["Préfecture"] = df["Préfecture"]

print("\nCoordonnées des préfectures sur la PCA :")
print(coord_pca[["Préfecture", "PC1", "PC2", "PC3"]].round(3))


# ==========================================
# 8. GRAPHIQUE PCA : PC1 ET PC2
# ==========================================

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 8))

plt.scatter(
    coord_pca["PC1"],
    coord_pca["PC2"]
)

# Ajouter le nom de chaque préfecture
for i in range(len(coord_pca)):
    plt.annotate(
        coord_pca["Préfecture"].iloc[i],
        (
            coord_pca["PC1"].iloc[i],
            coord_pca["PC2"].iloc[i]
        ),
        fontsize=8,
        xytext=(5, 5),
        textcoords="offset points"
    )

plt.axhline(0)
plt.axvline(0)

plt.xlabel("PC1 (45,88 %)")
plt.ylabel("PC2 (21,71 %)")
plt.title("PCA - Typologie des préfectures guinéennes")

plt.tight_layout()

# Sauvegarder le graphique
plt.savefig("outputs/figures/pca_pc1_pc2.png", dpi=300)

plt.show()

# ==========================================
# 9. MÉTHODE DU COUDE POUR K-MEANS
# ==========================================

from sklearn.cluster import KMeans

inerties = []

# Tester K de 2 à 8
for k in range(2, 9):

    kmeans = KMeans(
        n_clusters=2,
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_standardise)

    inerties.append(kmeans.inertia_)

print("\nInertie pour chaque valeur de K :")

for k, inertie in zip(range(2, 9), inerties):
    print(f"K = {k} : inertie = {inertie:.2f}")

# Graphique de la méthode du coude

plt.figure(figsize=(10, 6))

plt.plot(
    range(2, 9),
    inerties,
    marker="o"
)

plt.xlabel("Nombre de groupes (K)")
plt.ylabel("Inertie")
plt.title("Méthode du coude - K-Means")

plt.xticks(range(2, 9))
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "outputs/figures/methode_coude.png",
    dpi=300
)

plt.show()




# ==========================================
# 10. SCORE DE SILHOUETTE
# ==========================================

from sklearn.metrics import silhouette_score

silhouettes = []

print("\nScores de silhouette :")

for k in range(2, 9):

    kmeans = KMeans(
        n_clusters=2,
        random_state=42,
        n_init=10
    )

    labels = kmeans.fit_predict(X_standardise)

    score = silhouette_score(X_standardise, labels)

    silhouettes.append(score)

    print(f"K = {k} : silhouette = {score:.3f}")

# Graphique du score de silhouette

plt.figure(figsize=(10, 6))

plt.plot(
    range(2, 9),
    silhouettes,
    marker="o"
)

plt.xlabel("Nombre de groupes (K)")
plt.ylabel("Score de silhouette")
plt.title("Score de silhouette - choix du nombre de groupes")

plt.xticks(range(2, 9))
plt.grid(True)

plt.tight_layout()

plt.savefig(
    "outputs/figures/silhouette.png",
    dpi=300
)

plt.show()

# ==========================================
# 11. K-MEANS DEFINITIF - K = 2
# ==========================================

k_optimal = 2

kmeans_final = KMeans(
    n_clusters=k_optimal,
    random_state=42,
    n_init=10
)

labels_final = kmeans_final.fit_predict(X_standardise)

# Ajouter les groupes au tableau
resultats = df.copy()

resultats["Groupe"] = labels_final + 1

print("\nClassification finale des préfectures :")
print(
    resultats[
        ["Préfecture", "Région", "Groupe"]
    ].sort_values("Groupe").to_string(index=False)
)

# Nombre de préfectures par groupe
print("\nNombre de préfectures par groupe :")
print(resultats["Groupe"].value_counts().sort_index())

# ==========================================
# 12. PROFIL DES GROUPES
# ==========================================

variables_groupes = [
    "Densite_2014",
    "Acces_Eau_2014",
    "Electricite_EDG_2014",
    "TBS_Primaire_2014",
    "Securite_Alimentaire_2018"
]

profils_groupes = resultats.groupby("Groupe")[variables_groupes].mean()

print("\nProfil moyen des groupes :")
print(profils_groupes.round(2).to_string())

# Nombre de préfectures dans chaque groupe
print("\nRépartition des préfectures :")
print(resultats["Groupe"].value_counts().sort_index())

# Enregistrer les profils
profils_groupes.round(2).to_csv(
    "outputs/profils_groupes.csv",
    encoding="utf-8-sig"
)

# ==========================================
# 13. SAUVEGARDE DE LA CLASSIFICATION
# ==========================================

resultats.to_csv(
    "outputs/classification_kmeans.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nClassification sauvegardée dans :")
print("outputs/classification_kmeans.csv")



# ============================================================
## ============================================================
# CLASSIFICATION ASCENDANTE HIERARCHIQUE (CAH)
# ============================================================

from scipy.cluster.hierarchy import linkage, dendrogram
import matplotlib.pyplot as plt

# Calcul de la matrice de liaison
Z = linkage(X_standardise, method="ward")

# Création du dendrogramme
plt.figure(figsize=(14, 8))

dendrogram(
    Z,
    labels=df["Préfecture"].values,
    leaf_rotation=90,
    leaf_font_size=9
)

plt.title("Dendrogramme - Classification Ascendante Hiérarchique")
plt.xlabel("Préfectures")
plt.ylabel("Distance")

plt.tight_layout()

plt.savefig(
    "outputs/figures/dendrogramme_cah.png",
    dpi=300
)

plt.show()


# ============================================================
# GROUPES CAH
# ============================================================

from scipy.cluster.hierarchy import fcluster

# Découpage de l'arbre en 2 groupes
groupes_cah = fcluster(Z, t=2, criterion="maxclust")

# Ajouter les groupes au DataFrame
df["Groupe_CAH"] = groupes_cah

print("\nClassification CAH :")
print(
    df[["Préfecture", "Région", "Groupe_CAH"]]
    .sort_values("Groupe_CAH")
    .to_string(index=False)
)

print("\nNombre de préfectures par groupe CAH :")
print(df["Groupe_CAH"].value_counts().sort_index())

# Sauvegarde
df[["Préfecture", "Région", "Groupe_CAH"]].to_csv(
    "outputs/classification_cah.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nClassification CAH sauvegardée dans :")
print("outputs/classification_cah.csv")
df["Groupe"] = labels_final + 1

# ============================================================
# COMPARAISON K-MEANS / CAH
# ============================================================

comparaison = df[["Préfecture", "Groupe", "Groupe_CAH"]].copy()

print("\nComparaison K-Means / CAH :")
print(comparaison.to_string(index=False))

# Tableau de correspondance
print("\nTableau de correspondance :")
print(
    pd.crosstab(
        comparaison["Groupe"],
        comparaison["Groupe_CAH"]
    )
)

# Sauvegarde de la comparaison
comparaison.to_csv(
    "outputs/comparaison_kmeans_cah.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nComparaison sauvegardée dans :")
print("outputs/comparaison_kmeans_cah.csv")

import pandas as pd
import folium
from folium.plugins import MarkerCluster
import os

# ============================================================
# CARTOGRAPHIE DES GROUPES DE PRÉFECTURES
# ============================================================

# Charger la classification K-Means
df = pd.read_csv(
    "outputs/classification_kmeans.csv",
    encoding="utf-8-sig"
)

# ============================================================
# COORDONNÉES APPROXIMATIVES DES PRÉFECTURES
# ============================================================

coordonnees = {
    "Boffa": [10.18, -14.04],
    "Boké": [10.94, -14.30],
    "Fria": [10.37, -13.58],
    "Gaoual": [11.75, -13.20],
    "Koundara": [12.48, -13.30],

    "Dabola": [10.74, -11.11],
    "Dinguiraye": [11.30, -10.72],
    "Faranah": [10.04, -10.74],
    "Kissidougou": [9.18, -10.10],

    "Kankan": [10.38, -9.31],
    "Kérouané": [9.27, -9.01],
    "Kouroussa": [10.65, -9.89],
    "Mandiana": [10.62, -8.68],
    "Siguiri": [11.42, -9.17],

    "Coyah": [9.70, -13.38],
    "Dubréka": [9.79, -13.52],
    "Forécariah": [9.43, -13.09],
    "Kindia": [10.06, -12.87],
    "Télimélé": [11.00, -13.33],

    "Koubia": [11.58, -11.90],
    "Labé": [11.32, -12.29],
    "Lélouma": [11.42, -12.68],
    "Mali": [12.08, -12.30],
    "Tougué": [11.45, -11.67],

    "Dalaba": [10.68, -12.25],
    "Mamou": [10.38, -12.08],
    "Pita": [11.06, -12.40],

    "Beyla": [8.69, -8.63],
    "Guéckédou": [8.57, -10.13],
    "Lola": [7.80, -8.53],
    "Macenta": [8.54, -9.47],
    "Nzérékoré": [7.76, -8.82],
    "Yomou": [7.56, -9.31]
}

# ============================================================
# CRÉATION DE LA CARTE
# ============================================================

carte = folium.Map(
    location=[10.5, -11.0],
    zoom_start=7,
    tiles="OpenStreetMap"
)

# Groupe 1 = rouge
# Groupe 2 = bleu

couleurs = {
    1: "red",
    2: "blue"
}

# ============================================================
# AJOUT DES PRÉFECTURES
# ============================================================

for _, ligne in df.iterrows():

    prefecture = ligne["Préfecture"]
    groupe = int(ligne["Groupe"])

    if prefecture not in coordonnees:
        print(f"Coordonnées manquantes : {prefecture}")
        continue

    latitude, longitude = coordonnees[prefecture]

    popup = f"""
    <b>Préfecture :</b> {prefecture}<br>
    <b>Région :</b> {ligne['Région']}<br>
    <b>Groupe K-Means :</b> {groupe}
    """

    folium.CircleMarker(
        location=[latitude, longitude],
        radius=7,
        color=couleurs[groupe],
        fill=True,
        fill_color=couleurs[groupe],
        fill_opacity=0.8,
        popup=folium.Popup(popup, max_width=250),
        tooltip=prefecture
    ).add_to(carte)

# ============================================================
# LÉGENDE
# ============================================================

legend_html = """
<div style="
position: fixed;
bottom: 40px;
left: 40px;
width: 190px;
height: 100px;
background-color: white;
border:2px solid grey;
z-index:9999;
font-size:14px;
padding:10px;
">
<b>Groupes K-Means</b><br>
<span style="color:red;">●</span> Groupe 1<br>
<span style="color:blue;">●</span> Groupe 2
</div>
"""

carte.get_root().html.add_child(
    folium.Element(legend_html)
)

# ============================================================
# SAUVEGARDE
# ============================================================

os.makedirs("outputs/maps", exist_ok=True)

carte.save(
    "outputs/maps/carte_groupes_kmeans.html"
)

print("\nCarte sauvegardée dans :")
print("outputs/maps/carte_groupes_kmeans.html")