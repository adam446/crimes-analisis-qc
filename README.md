# Crimes Analysis QC

Application Streamlit de démonstration pour analyser et prioriser des crimes synthétiques inspirés des champs SPVM. Le projet conserve aussi le mode original de priorisation des incidents TI.

> Les données SPVM de ce projet sont synthétiques. Elles ne proviennent pas du portail officiel de données ouvertes.

## Fonctionnalités

- Génération de données synthétiques pour les crimes SPVM et les incidents TI.
- Analyse par système expert avec règles IF-THEN.
- Calcul d'un score et d'une priorité : `Faible`, `Moyenne`, `Élevée`, `Critique`.
- Tableau filtrable par quartier, catégorie et priorité.
- Statistiques Montréal : volume affiché, crimes critiques, crimes de nuit, score moyen, catégorie dominante et quartier le plus touché.
- Carte Leaflet sans WebGL, limitée au Québec, avec points SPVM concentrés à Montréal.
- Détail explicatif pour chaque crime ou incident analysé.

## Structure

```text
.
├── app.py
├── generer_donnees.py
├── moteur_regles.py
├── moteur_regles_crimes.py
├── incidents_ti_synthetiques.csv
├── crimes_spvm_synthetiques.csv
├── requirements.txt
└── README.md
```

## Données

`crimes_spvm_synthetiques.csv` contient 300 crimes synthétiques avec les colonnes principales suivantes :

- `crime_id`
- `date_evenement`
- `quart`
- `quartier`
- `pdq`
- `categorie`
- `longitude`
- `latitude`
- `signalements_30j`
- `proximite_ecole`
- `recurrence_lieu`
- `description`
- `priorite_reference`

Les coordonnées sont générées autour de centres approximatifs de quartiers montréalais pour éviter des points incohérents sur la carte.

`incidents_ti_synthetiques.csv` contient 200 incidents informatiques fictifs utilisés par le mode original de l'application.

## Règles Crimes SPVM

Le moteur `moteur_regles_crimes.py` ajoute ou retire des points selon les facteurs suivants :

- Crime très grave : `Homicide` ou `Infraction entrainant la mort`.
- Crime à risque : `Vol qualifie` ou `Introduction`.
- Crime lié aux véhicules.
- Événement de nuit.
- Récurrence locale sur 30 jours.
- Proximité d'une école.
- Lieu récurrent.
- Méfait sans aggravant majeur.

La priorité est calculée ainsi :

- 0 à 20 : `Faible`
- 21 à 45 : `Moyenne`
- 46 à 75 : `Élevée`
- 76 et plus : `Critique`

## Installation

Créer et activer l'environnement virtuel :

```bash
python -m venv .venv
source .venv/bin/activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## Générer les données

```bash
python generer_donnees.py
```

Cette commande génère :

- `incidents_ti_synthetiques.csv`
- `crimes_spvm_synthetiques.csv`

## Lancer l'application

```bash
streamlit run app.py
```

Ouvrir ensuite :

```text
http://localhost:8501
```

Dans la barre latérale, choisir :

- `Crimes SPVM` pour l'analyse des crimes et la carte Québec.
- `Incidents TI` pour le mode original.

## Carte

La carte utilise Leaflet dans un composant HTML Streamlit. Elle ne dépend pas de WebGL, ce qui évite les erreurs du type `Failed to create WebGL context`.

La navigation est limitée aux bornes approximatives du Québec. Les points affichés représentent les crimes synthétiques générés autour de quartiers de Montréal.

## GitHub

Pour éviter de saisir le token GitHub à chaque push avec HTTPS :

```bash
git config --global credential.helper store
```

Ensuite, au prochain `git push`, utiliser le Personal Access Token GitHub comme mot de passe. Git le conservera pour les prochains push.
