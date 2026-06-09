import random
from datetime import date, timedelta

import pandas as pd


DEPARTEMENTS = [
    "Finance",
    "Ressources humaines",
    "TI",
    "Ventes",
    "Direction",
    "Production",
    "Support client",
]

CATEGORIES = [
    "Réseau",
    "Application inaccessible",
    "Base de données",
    "Accès utilisateur",
    "Performance",
    "Sécurité",
    "Matériel",
    "Courriel",
]

DESCRIPTIONS = {
    "Réseau": [
        "La connexion réseau est instable pour plusieurs postes.",
        "Des ralentissements réseau perturbent le travail du département.",
    ],
    "Application inaccessible": [
        "Une application métier est inaccessible pour les utilisateurs.",
        "Le portail interne ne répond plus correctement.",
    ],
    "Base de données": [
        "La base de données présente des erreurs de connexion.",
        "Des requêtes importantes échouent dans l'application.",
    ],
    "Accès utilisateur": [
        "Un utilisateur ne peut pas accéder à son compte.",
        "Des droits d'accès doivent être rétablis rapidement.",
    ],
    "Performance": [
        "Le système répond lentement pendant les opérations courantes.",
        "Les temps de chargement sont anormalement élevés.",
    ],
    "Sécurité": [
        "Des tentatives de connexion inhabituelles ont été détectées.",
        "Une alerte de sécurité nécessite une vérification.",
    ],
    "Matériel": [
        "Un équipement informatique ne fonctionne plus correctement.",
        "Un poste de travail présente une panne matérielle.",
    ],
    "Courriel": [
        "La réception des courriels est perturbée.",
        "Des utilisateurs ne peuvent plus envoyer de courriels.",
    ],
}

QUARTIERS_SPVM = [
    "Ahuntsic-Cartierville",
    "Cote-des-Neiges-Notre-Dame-de-Grace",
    "Le Plateau-Mont-Royal",
    "Mercier-Hochelaga-Maisonneuve",
    "Rosemont-La Petite-Patrie",
    "Ville-Marie",
    "Villeray-Saint-Michel-Parc-Extension",
]

CENTRES_QUARTIERS_SPVM = {
    "Ahuntsic-Cartierville": {"latitude": 45.5448, "longitude": -73.6670},
    "Cote-des-Neiges-Notre-Dame-de-Grace": {"latitude": 45.4765, "longitude": -73.6147},
    "Le Plateau-Mont-Royal": {"latitude": 45.5232, "longitude": -73.5827},
    "Mercier-Hochelaga-Maisonneuve": {"latitude": 45.5765, "longitude": -73.5369},
    "Rosemont-La Petite-Patrie": {"latitude": 45.5501, "longitude": -73.5853},
    "Ville-Marie": {"latitude": 45.5088, "longitude": -73.5540},
    "Villeray-Saint-Michel-Parc-Extension": {"latitude": 45.5575, "longitude": -73.6127},
}

CATEGORIES_SPVM = [
    "Introduction",
    "Mefait",
    "Vol dans / sur vehicule",
    "Vol de vehicule a moteur",
    "Vol qualifie",
    "Infraction entrainant la mort",
    "Homicide",
]

DESCRIPTIONS_SPVM = {
    "Introduction": "Introduction signalee dans un batiment residentiel ou commercial.",
    "Mefait": "Dommage materiel ou vandalisme signale.",
    "Vol dans / sur vehicule": "Objet vole dans ou sur un vehicule.",
    "Vol de vehicule a moteur": "Vehicule motorise declare vole.",
    "Vol qualifie": "Vol avec menace, violence ou intimidation.",
    "Infraction entrainant la mort": "Infraction grave ayant entraine un deces.",
    "Homicide": "Homicide signale aux services policiers.",
}


def determiner_priorite_reference(incident):
    """Calcule une priorité fictive cohérente pour le jeu de données."""
    score = 0

    if incident["risque_securite"] == "oui":
        score += 50
    if incident["service_bloque"] == "oui":
        score += 30
    if incident["nombre_utilisateurs_touches"] >= 20:
        score += 30
    elif 5 <= incident["nombre_utilisateurs_touches"] <= 19:
        score += 15
    if incident["impact_financier"] == "élevé":
        score += 25
    elif incident["impact_financier"] == "moyen":
        score += 10
    if incident["solution_contournement"] == "non":
        score += 20
    if incident["anciennete_incident_h"] > 24:
        score += 15
    if incident["solution_contournement"] == "oui":
        score -= 10
    if incident["nombre_utilisateurs_touches"] == 1:
        score -= 10
    if incident["departement"] == "Direction" and incident["service_bloque"] == "oui":
        score += 20
    if incident["categorie"] == "Sécurité":
        score += 30

    score = max(score, 0)

    if score <= 20:
        return "Faible"
    if score <= 45:
        return "Moyenne"
    if score <= 75:
        return "Élevée"
    return "Critique"


def generer_incident(numero):
    departement = random.choice(DEPARTEMENTS)
    categorie = random.choice(CATEGORIES)

    risque_securite = "oui" if categorie == "Sécurité" or random.random() < 0.12 else "non"
    service_bloque = "oui" if categorie in ["Réseau", "Application inaccessible", "Base de données"] and random.random() < 0.65 else random.choice(["oui", "non"])

    if service_bloque == "oui":
        nombre_utilisateurs = random.choice([random.randint(5, 19), random.randint(20, 80)])
    elif categorie == "Accès utilisateur":
        nombre_utilisateurs = random.choice([1, 1, 2, random.randint(3, 8)])
    else:
        nombre_utilisateurs = random.randint(1, 35)

    if departement in ["Finance", "Direction", "Production"] and service_bloque == "oui":
        impact_financier = random.choice(["moyen", "élevé", "élevé"])
    elif nombre_utilisateurs >= 20:
        impact_financier = random.choice(["moyen", "élevé"])
    else:
        impact_financier = random.choice(["faible", "faible", "moyen"])

    solution_contournement = "non" if service_bloque == "oui" and random.random() < 0.65 else random.choice(["oui", "non"])
    anciennete = random.choice([random.randint(1, 8), random.randint(9, 24), random.randint(25, 72)])
    date_creation = date(2026, 6, 1) - timedelta(days=random.randint(0, 30))

    incident = {
        "incident_id": f"INC-{numero:04d}",
        "date_creation": date_creation.isoformat(),
        "departement": departement,
        "categorie": categorie,
        "nombre_utilisateurs_touches": nombre_utilisateurs,
        "service_bloque": service_bloque,
        "risque_securite": risque_securite,
        "impact_financier": impact_financier,
        "solution_contournement": solution_contournement,
        "anciennete_incident_h": anciennete,
        "description": random.choice(DESCRIPTIONS[categorie]),
    }
    incident["priorite_reference"] = determiner_priorite_reference(incident)
    return incident


def determiner_priorite_crime_reference(crime):
    score = 0

    if crime["categorie"] in ["Homicide", "Infraction entrainant la mort"]:
        score += 70
    if crime["categorie"] in ["Vol qualifie", "Introduction"]:
        score += 35
    if crime["categorie"] in ["Vol de vehicule a moteur", "Vol dans / sur vehicule"]:
        score += 20
    if crime["quart"] == "Nuit":
        score += 15
    if crime["signalements_30j"] >= 8:
        score += 30
    elif crime["signalements_30j"] >= 4:
        score += 15
    if crime["proximite_ecole"] == "oui":
        score += 20
    if crime["recurrence_lieu"] == "oui":
        score += 25
    if crime["categorie"] == "Mefait":
        score -= 10

    score = max(score, 0)

    if score <= 20:
        return "Faible"
    if score <= 45:
        return "Moyenne"
    if score <= 75:
        return "Élevée"
    return "Critique"


def generer_crime_spvm(numero):
    quartier = random.choice(QUARTIERS_SPVM)
    categorie = random.choices(
        CATEGORIES_SPVM,
        weights=[22, 20, 24, 15, 12, 4, 3],
        k=1,
    )[0]
    signalements_30j = random.choice(
        [random.randint(0, 3), random.randint(4, 7), random.randint(8, 15)]
    )
    recurrence_lieu = "oui" if signalements_30j >= 8 or random.random() < 0.18 else "non"
    proximite_ecole = "oui" if random.random() < 0.22 else "non"

    centre = CENTRES_QUARTIERS_SPVM[quartier]
    latitude = round(centre["latitude"] + random.uniform(-0.018, 0.018), 6)
    longitude = round(centre["longitude"] + random.uniform(-0.025, 0.025), 6)
    date_evenement = date(2026, 6, 1) - timedelta(days=random.randint(0, 365))

    crime = {
        "crime_id": f"SPVM-{numero:04d}",
        "date_evenement": date_evenement.isoformat(),
        "quart": random.choice(["Jour", "Soir", "Nuit"]),
        "quartier": quartier,
        "pdq": random.randint(1, 49),
        "categorie": categorie,
        "longitude": longitude,
        "latitude": latitude,
        "signalements_30j": signalements_30j,
        "proximite_ecole": proximite_ecole,
        "recurrence_lieu": recurrence_lieu,
        "description": DESCRIPTIONS_SPVM[categorie],
    }
    crime["priorite_reference"] = determiner_priorite_crime_reference(crime)
    return crime


def main():
    random.seed(42)
    incidents = [generer_incident(numero) for numero in range(1, 201)]
    df = pd.DataFrame(incidents)
    df.to_csv("incidents_ti_synthetiques.csv", index=False)
    print("Fichier incidents_ti_synthetiques.csv généré avec 200 incidents.")

    crimes_spvm = [generer_crime_spvm(numero) for numero in range(1, 301)]
    df_crimes = pd.DataFrame(crimes_spvm)
    df_crimes.to_csv("crimes_spvm_synthetiques.csv", index=False)
    print("Fichier crimes_spvm_synthetiques.csv généré avec 300 crimes SPVM synthétiques.")


if __name__ == "__main__":
    main()
