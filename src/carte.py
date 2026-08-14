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