# Système expert de priorisation des incidents informatiques

## 1. Présentation du projet

Ce projet est une application Python qui analyse des incidents informatiques fictifs afin de leur attribuer automatiquement une priorité. Il utilise un système expert basé sur des faits, des règles IF-THEN, un score calculé et une explication de la décision.

## 2. Objectif de l’application

L'objectif est d'aider une équipe de support TI à classer les incidents selon leur urgence. L'application lit un fichier CSV, applique un moteur de règles, calcule un score, attribue une priorité finale et explique les règles déclenchées.

Les priorités possibles sont :

- Faible
- Moyenne
- Élevée
- Critique

## 3. Structure du projet

```text
systeme-expert-incidents-ti/
├── app.py
├── generer_donnees.py
├── moteur_regles.py
├── incidents_ti_synthetiques.csv
├── requirements.txt
├── README.md
└── captures/
    ├── 01_tableau_principal.png
    ├── 02_graphiques.png
    └── 03_analyse_incident.png
```

## 4. Description des données

Le fichier `incidents_ti_synthetiques.csv` contient 200 incidents informatiques fictifs.

Les colonnes sont :

- `incident_id` : identifiant unique de l'incident.
- `date_creation` : date fictive de création.
- `departement` : département touché.
- `categorie` : type de problème informatique.
- `nombre_utilisateurs_touches` : nombre d'utilisateurs affectés.
- `service_bloque` : indique si le service est bloqué.
- `risque_securite` : indique si un risque de sécurité existe.
- `impact_financier` : niveau d'impact financier estimé.
- `solution_contournement` : indique si une solution temporaire existe.
- `anciennete_incident_h` : ancienneté de l'incident en heures.
- `description` : description courte de l'incident.
- `priorite_reference` : priorité fictive de référence.

## 5. Règles utilisées

Le moteur applique les règles suivantes :

- R1 : si `risque_securite = oui`, ajouter 50 points.
- R2 : si `service_bloque = oui`, ajouter 30 points.
- R3 : si `nombre_utilisateurs_touches >= 20`, ajouter 30 points.
- R4 : si `nombre_utilisateurs_touches` est entre 5 et 19, ajouter 15 points.
- R5 : si `impact_financier = élevé`, ajouter 25 points.
- R6 : si `impact_financier = moyen`, ajouter 10 points.
- R7 : si `solution_contournement = non`, ajouter 20 points.
- R8 : si `anciennete_incident_h > 24`, ajouter 15 points.
- R9 : si `solution_contournement = oui`, retirer 10 points.
- R10 : si `nombre_utilisateurs_touches = 1`, retirer 10 points.
- R11 : si `departement = Direction` et `service_bloque = oui`, ajouter 20 points.
- R12 : si `categorie = Sécurité`, ajouter 30 points.

## 6. Méthode de calcul du score

Chaque incident est analysé à partir de ses caractéristiques. Les règles déclenchées ajoutent ou retirent des points au score.

Si le score devient négatif, il est ramené à 0.

La priorité finale est déterminée ainsi :

- 0 à 20 : Faible
- 21 à 45 : Moyenne
- 46 à 75 : Élevée
- 76 et plus : Critique

## 7. Instructions d’installation

Créer un environnement virtuel :

```bash
python -m venv .venv
```

Activer l'environnement virtuel sous Windows :

```bash
.venv\Scripts\activate
```

Installer les dépendances :

```bash
pip install -r requirements.txt
```

## 8. Instructions d’exécution

Générer les données synthétiques :

```bash
python generer_donnees.py
```

Lancer l'application Streamlit :

```bash
streamlit run app.py
```

## 9. Exemple d’incident analysé

Exemple :

- Département : Finance
- Catégorie : Application inaccessible
- Nombre d'utilisateurs touchés : 38
- Service bloqué : oui
- Risque de sécurité : non
- Impact financier : élevé
- Solution de contournement : non
- Ancienneté : 2 heures

Règles déclenchées :

- R2 : service bloqué = oui, +30 points.
- R3 : nombre d'utilisateurs touchés >= 20, +30 points.
- R5 : impact financier élevé, +25 points.
- R7 : aucune solution de contournement, +20 points.

Score total : 105.

Priorité finale : Critique.

L'incident est critique parce qu'il bloque un service, touche un grand nombre d'utilisateurs, a un impact financier élevé et ne dispose pas d'une solution de contournement.

## 10. Limites du système

Ce système repose sur des règles fixes définies à l'avance. Il ne découvre pas automatiquement de nouveaux comportements et ne s'adapte pas seul à l'évolution des incidents.

Si le nombre de règles augmente fortement, le système peut devenir plus difficile à maintenir, à tester et à expliquer. Une approche de Machine Learning pourrait être plus adaptée si l'organisation disposait d'un grand historique d'incidents réels et voulait apprendre automatiquement des tendances à partir des données.
# systeme-expert-incidents-ti
# crimes-analisis-qc
# crimes-analisis-qc
# crimes-analisis-qc
