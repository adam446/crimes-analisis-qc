import os

os.environ.setdefault("MPLCONFIGDIR", "/tmp/matplotlib-systeme-expert-incidents-ti")

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from moteur_regles import analyser_incident


FICHIER_CSV = "incidents_ti_synthetiques.csv"


def charger_donnees():
    return pd.read_csv(FICHIER_CSV)


def analyser_donnees(df):
    resultats = df.apply(analyser_ligne, axis=1, result_type="expand")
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


def main():
    st.set_page_config(page_title="Système expert incidents TI", layout="wide")

    st.title("Système expert de priorisation des incidents informatiques")
    st.write(
        "Cette application analyse des incidents TI fictifs, applique des règles IF-THEN, "
        "calcule un score de priorité et explique la décision obtenue."
    )

    try:
        donnees = charger_donnees()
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


if __name__ == "__main__":
    main()
