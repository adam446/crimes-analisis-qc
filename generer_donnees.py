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


def main():
    random.seed(42)
    incidents = [generer_incident(numero) for numero in range(1, 201)]
    df = pd.DataFrame(incidents)
    df.to_csv("incidents_ti_synthetiques.csv", index=False)
    print("Fichier incidents_ti_synthetiques.csv généré avec 200 incidents.")


if __name__ == "__main__":
    main()
