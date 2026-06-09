import os
import json

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-systeme-expert-incidents-ti")

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from moteur_regles import analyser_incident
from moteur_regles_crimes import analyser_crime


FICHIER_CSV = "incidents_ti_synthetiques.csv"
FICHIER_CSV_CRIMES_SPVM = "crimes_spvm_synthetiques.csv"
COULEURS_PRIORITE = {
    "Faible": "#397d49",
    "Moyenne": "#e0a037",
    "Élevée": "#cf602a",
    "Critique": "#aa2d2d",
}


def charger_donnees(fichier_csv):
    return pd.read_csv(fichier_csv)


def analyser_donnees(df):
    resultats = df.apply(analyser_ligne, axis=1, result_type="expand")
    resultats.columns = [
        "priorite_calculee",
        "score_calcule",
        "regles_declenchees",
        "explication",
    ]
    return pd.concat([df.copy(), resultats], axis=1)


def analyser_donnees_crimes(df):
    resultats = df.apply(analyser_ligne_crime, axis=1, result_type="expand")
    resultats.columns = [
        "priorite_calculee",
        "score_calcule",
        "regles_declenchees",
        "explication",
    ]
    return pd.concat([df.copy(), resultats], axis=1)


def analyser_ligne(ligne):
    priorite, score, regles, explication = analyser_incident(ligne)
    return pd.Series(
        {
            "priorite_calculee": priorite,
            "score_calcule": score,
            "regles_declenchees": " | ".join(regles),
            "explication": explication,
        }
    )


def analyser_ligne_crime(ligne):
    priorite, score, regles, explication = analyser_crime(ligne)
    return pd.Series(
        {
            "priorite_calculee": priorite,
            "score_calcule": score,
            "regles_declenchees": " | ".join(regles),
            "explication": explication,
        }
    )


def filtrer_donnees(df):
    col1, col2, col3 = st.columns(3)

    with col1:
        departement = st.selectbox(
            "Département",
            ["Tous"] + sorted(df["departement"].unique().tolist()),
        )

    with col2:
        categorie = st.selectbox(
            "Catégorie",
            ["Tous"] + sorted(df["categorie"].unique().tolist()),
        )

    with col3:
        priorite = st.selectbox(
            "Priorité calculée",
            ["Toutes", "Faible", "Moyenne", "Élevée", "Critique"],
        )

    donnees_filtrees = df.copy()
    if departement != "Tous":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["departement"] == departement]
    if categorie != "Tous":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["categorie"] == categorie]
    if priorite != "Toutes":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["priorite_calculee"] == priorite]

    return donnees_filtrees


def filtrer_donnees_crimes(df):
    col1, col2, col3 = st.columns(3)

    with col1:
        quartier = st.selectbox(
            "Quartier",
            ["Tous"] + sorted(df["quartier"].unique().tolist()),
        )

    with col2:
        categorie = st.selectbox(
            "Catégorie de crime",
            ["Tous"] + sorted(df["categorie"].unique().tolist()),
        )

    with col3:
        priorite = st.selectbox(
            "Priorité calculée",
            ["Toutes", "Faible", "Moyenne", "Élevée", "Critique"],
        )

    donnees_filtrees = df.copy()
    if quartier != "Tous":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["quartier"] == quartier]
    if categorie != "Tous":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["categorie"] == categorie]
    if priorite != "Toutes":
        donnees_filtrees = donnees_filtrees[donnees_filtrees["priorite_calculee"] == priorite]

    return donnees_filtrees


def afficher_graphiques(df):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Incidents par priorité")
        priorites = ["Faible", "Moyenne", "Élevée", "Critique"]
        repartition_priorites = df["priorite_calculee"].value_counts().reindex(priorites, fill_value=0)
        fig, ax = plt.subplots()
        repartition_priorites.plot(kind="bar", ax=ax, color="#2f6f9f")
        ax.set_xlabel("Priorité")
        ax.set_ylabel("Nombre d'incidents")
        ax.set_title("Répartition par priorité")
        st.pyplot(fig)

    with col2:
        st.subheader("Incidents par département")
        repartition_departements = df["departement"].value_counts().sort_index()
        fig, ax = plt.subplots()
        repartition_departements.plot(kind="bar", ax=ax, color="#6b8e23")
        ax.set_xlabel("Département")
        ax.set_ylabel("Nombre d'incidents")
        ax.set_title("Répartition par département")
        ax.tick_params(axis="x", labelrotation=45)
        st.pyplot(fig)


def afficher_graphiques_crimes(df):
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Crimes par priorité")
        priorites = ["Faible", "Moyenne", "Élevée", "Critique"]
        repartition_priorites = df["priorite_calculee"].value_counts().reindex(priorites, fill_value=0)
        fig, ax = plt.subplots()
        repartition_priorites.plot(kind="bar", ax=ax, color="#8b3a3a")
        ax.set_xlabel("Priorité")
        ax.set_ylabel("Nombre de crimes")
        ax.set_title("Répartition par priorité")
        st.pyplot(fig)

    with col2:
        st.subheader("Crimes par catégorie")
        repartition_categories = df["categorie"].value_counts().sort_index()
        fig, ax = plt.subplots()
        repartition_categories.plot(kind="bar", ax=ax, color="#3b6f6f")
        ax.set_xlabel("Catégorie")
        ax.set_ylabel("Nombre de crimes")
        ax.set_title("Répartition par catégorie")
        ax.tick_params(axis="x", labelrotation=45)
        st.pyplot(fig)


def afficher_stats_montreal(df):
    st.subheader("Statistiques Montréal")
    if df.empty:
        st.info("Aucune statistique à afficher pour les filtres sélectionnés.")
        return

    total = len(df)
    nb_critiques = int((df["priorite_calculee"] == "Critique").sum())
    pct_nuit = round((df["quart"] == "Nuit").mean() * 100)
    score_moyen = round(df["score_calcule"].mean(), 1)
    categorie_principale = df["categorie"].mode().iloc[0]
    quartier_principal = df["quartier"].mode().iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Crimes affichés", total)
    col2.metric("Priorité critique", nb_critiques)
    col3.metric("Crimes de nuit", f"{pct_nuit} %")

    col4, col5, col6 = st.columns(3)
    col4.metric("Score moyen", score_moyen)
    col5.metric("Catégorie dominante", categorie_principale)
    col6.metric("Quartier le plus touché", quartier_principal)


def afficher_carte_crimes(df):
    st.subheader("Carte Québec avec points SPVM Montréal")
    if df.empty:
        st.info("Aucun crime à afficher sur la carte.")
        return

    points_carte = df.dropna(subset=["latitude", "longitude"]).copy()
    if points_carte.empty:
        st.info("Aucune coordonnée valide à afficher sur la carte.")
        return

    points_carte["couleur"] = points_carte["priorite_calculee"].map(COULEURS_PRIORITE).fillna("#4b5563")
    points = points_carte[
        [
            "crime_id",
            "categorie",
            "quartier",
            "priorite_calculee",
            "score_calcule",
            "latitude",
            "longitude",
            "couleur",
        ]
    ].to_dict("records")
    points_json = json.dumps(points, ensure_ascii=False)

    carte_html = f"""
    <!doctype html>
    <html>
    <head>
      <meta charset="utf-8" />
      <link
        rel="stylesheet"
        href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
      />
      <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
      <style>
        html, body, #map {{
          height: 100%;
          width: 100%;
          margin: 0;
        }}
        .legend {{
          background: white;
          border-radius: 4px;
          box-shadow: 0 1px 4px rgba(0,0,0,0.25);
          color: #1f2933;
          font: 12px/1.4 Arial, sans-serif;
          padding: 8px 10px;
        }}
        .legend span {{
          display: inline-block;
          height: 10px;
          margin-right: 6px;
          width: 10px;
        }}
      </style>
    </head>
    <body>
      <div id="map"></div>
      <script>
        const points = {points_json};
        const quebecBounds = L.latLngBounds([45.0, -79.8], [62.6, -57.1]);
        const map = L.map('map', {{
          preferCanvas: false,
          zoomControl: true,
          maxBounds: quebecBounds,
          maxBoundsViscosity: 1.0,
          minZoom: 4,
          maxZoom: 13,
          worldCopyJump: false
        }});
        L.tileLayer('https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png', {{
          bounds: quebecBounds,
          minZoom: 4,
          maxZoom: 13,
          noWrap: true,
          attribution: '&copy; OpenStreetMap'
        }}).addTo(map);

        map.fitBounds(quebecBounds);
        L.rectangle(quebecBounds, {{
          color: '#1f6f8b',
          fill: false,
          weight: 1
        }}).addTo(map);

        points.forEach((point) => {{
          const marker = L.circleMarker([point.latitude, point.longitude], {{
            radius: 6,
            color: point.couleur,
            fillColor: point.couleur,
            fillOpacity: 0.78,
            weight: 1
          }}).addTo(map);
          marker.bindPopup(`
            <strong>${{point.crime_id}}</strong><br>
            ${{point.categorie}}<br>
            Quartier : ${{point.quartier}}<br>
            Priorité : ${{point.priorite_calculee}}<br>
            Score : ${{point.score_calcule}}
          `);
        }});

        const legend = L.control({{ position: 'bottomright' }});
        legend.onAdd = function () {{
          const div = L.DomUtil.create('div', 'legend');
          div.innerHTML = `
            <div><span style="background:#397d49"></span>Faible</div>
            <div><span style="background:#e0a037"></span>Moyenne</div>
            <div><span style="background:#cf602a"></span>Élevée</div>
            <div><span style="background:#aa2d2d"></span>Critique</div>
          `;
          return div;
        }};
        legend.addTo(map);
      </script>
    </body>
    </html>
    """

    components.html(
        carte_html,
        height=560,
    )

    st.caption(
        "Carte Leaflet sans WebGL : la navigation est limitée au Québec; les points SPVM sont concentrés à Montréal."
    )


def afficher_detail_incident(df):
    st.subheader("Analyse détaillée d'un incident")
    if df.empty:
        st.info("Aucun incident ne correspond aux filtres sélectionnés.")
        return

    incident_id = st.selectbox("Incident", df["incident_id"].tolist())
    incident = df[df["incident_id"] == incident_id].iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Score calculé", int(incident["score_calcule"]))
    col2.metric("Priorité finale", incident["priorite_calculee"])
    col3.metric("Département", incident["departement"])

    st.write("**Description**")
    st.write(incident["description"])

    st.write("**Règles déclenchées**")
    for regle in incident["regles_declenchees"].split(" | "):
        st.write(f"- {regle}")

    st.write("**Explication**")
    st.write(incident["explication"])


def afficher_detail_crime(df):
    st.subheader("Analyse détaillée d'un crime")
    if df.empty:
        st.info("Aucun crime ne correspond aux filtres sélectionnés.")
        return

    crime_id = st.selectbox("Crime", df["crime_id"].tolist())
    crime = df[df["crime_id"] == crime_id].iloc[0]

    col1, col2, col3 = st.columns(3)
    col1.metric("Score calculé", int(crime["score_calcule"]))
    col2.metric("Priorité finale", crime["priorite_calculee"])
    col3.metric("PDQ", int(crime["pdq"]))

    st.write("**Description**")
    st.write(crime["description"])

    st.write("**Règles déclenchées**")
    for regle in crime["regles_declenchees"].split(" | "):
        st.write(f"- {regle}")

    st.write("**Explication**")
    st.write(crime["explication"])


def main():
    st.set_page_config(page_title="Système expert incidents TI", layout="wide")

    st.title("Système expert de priorisation")
    type_donnees = st.sidebar.radio(
        "Jeu de données",
        ["Incidents TI", "Crimes SPVM"],
    )

    if type_donnees == "Incidents TI":
        st.write(
            "Cette application analyse des incidents TI fictifs, applique des règles IF-THEN, "
            "calcule un score de priorité et explique la décision obtenue."
        )

        try:
            donnees = charger_donnees(FICHIER_CSV)
        except FileNotFoundError:
            st.error(
                "Le fichier incidents_ti_synthetiques.csv est introuvable. "
                "Exécutez d'abord : python generer_donnees.py"
            )
            st.stop()

        st.subheader("Tableau initial des incidents")
        st.dataframe(donnees, width="stretch")

        if st.button("Analyser les incidents") or "donnees_analysees" not in st.session_state:
            st.session_state["donnees_analysees"] = analyser_donnees(donnees)

        donnees_analysees = st.session_state["donnees_analysees"]

        st.subheader("Résultats de l'analyse")
        donnees_filtrees = filtrer_donnees(donnees_analysees)

        colonnes_resultat = [
            "incident_id",
            "departement",
            "categorie",
            "nombre_utilisateurs_touches",
            "service_bloque",
            "risque_securite",
            "impact_financier",
            "solution_contournement",
            "score_calcule",
            "priorite_calculee",
            "regles_declenchees",
            "explication",
        ]
        st.dataframe(donnees_filtrees[colonnes_resultat], width="stretch")

        afficher_graphiques(donnees_filtrees)
        afficher_detail_incident(donnees_filtrees)
        return

    st.write(
        "Cette application analyse des crimes synthétiques inspirés des champs SPVM, "
        "calcule une priorité opérationnelle et explique les règles déclenchées."
    )

    try:
        donnees = charger_donnees(FICHIER_CSV_CRIMES_SPVM)
    except FileNotFoundError:
        st.error(
            "Le fichier crimes_spvm_synthetiques.csv est introuvable. "
            "Exécutez d'abord : python generer_donnees.py"
        )
        st.stop()

    st.subheader("Tableau initial des crimes SPVM")
    st.dataframe(donnees, width="stretch")

    if st.button("Analyser les crimes") or "donnees_crimes_analysees" not in st.session_state:
        st.session_state["donnees_crimes_analysees"] = analyser_donnees_crimes(donnees)

    donnees_analysees = st.session_state["donnees_crimes_analysees"]

    st.subheader("Résultats de l'analyse")
    donnees_filtrees = filtrer_donnees_crimes(donnees_analysees)

    colonnes_resultat = [
        "crime_id",
        "date_evenement",
        "quart",
        "quartier",
        "pdq",
        "categorie",
        "signalements_30j",
        "proximite_ecole",
        "recurrence_lieu",
        "score_calcule",
        "priorite_calculee",
        "regles_declenchees",
        "explication",
    ]
    st.dataframe(donnees_filtrees[colonnes_resultat], width="stretch")

    afficher_stats_montreal(donnees_filtrees)
    afficher_carte_crimes(donnees_filtrees)
    afficher_graphiques_crimes(donnees_filtrees)
    afficher_detail_crime(donnees_filtrees)


if __name__ == "__main__":
    main()
