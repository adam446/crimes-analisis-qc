def analyser_incident(incident):
    """Analyse un incident et retourne la priorité, le score, les règles et l'explication."""
    score = 0
    regles_declenchees = []
    raisons = []

    nombre_utilisateurs = int(incident["nombre_utilisateurs_touches"])
    anciennete = int(incident["anciennete_incident_h"])

    if incident["risque_securite"] == "oui":
        score += 50
        regles_declenchees.append("R1 : risque de sécurité = oui (+50)")
        raisons.append("présente un risque de sécurité")

    if incident["service_bloque"] == "oui":
        score += 30
        regles_declenchees.append("R2 : service bloqué = oui (+30)")
        raisons.append("bloque un service")

    if nombre_utilisateurs >= 20:
        score += 30
        regles_declenchees.append("R3 : nombre d'utilisateurs touchés >= 20 (+30)")
        raisons.append("touche un grand nombre d'utilisateurs")

    if 5 <= nombre_utilisateurs <= 19:
        score += 15
        regles_declenchees.append("R4 : nombre d'utilisateurs touchés entre 5 et 19 (+15)")
        raisons.append("touche plusieurs utilisateurs")

    if incident["impact_financier"] == "élevé":
        score += 25
        regles_declenchees.append("R5 : impact financier élevé (+25)")
        raisons.append("a un impact financier élevé")

    if incident["impact_financier"] == "moyen":
        score += 10
        regles_declenchees.append("R6 : impact financier moyen (+10)")
        raisons.append("a un impact financier moyen")

    if incident["solution_contournement"] == "non":
        score += 20
        regles_declenchees.append("R7 : aucune solution de contournement (+20)")
        raisons.append("ne dispose pas d'une solution de contournement")

    if anciennete > 24:
        score += 15
        regles_declenchees.append("R8 : ancienneté de l'incident > 24 h (+15)")
        raisons.append("est ouvert depuis plus de 24 heures")

    if incident["solution_contournement"] == "oui":
        score -= 10
        regles_declenchees.append("R9 : solution de contournement disponible (-10)")
        raisons.append("dispose d'une solution de contournement")

    if nombre_utilisateurs == 1:
        score -= 10
        regles_declenchees.append("R10 : un seul utilisateur touché (-10)")
        raisons.append("ne touche qu'un seul utilisateur")

    if incident["departement"] == "Direction" and incident["service_bloque"] == "oui":
        score += 20
        regles_declenchees.append("R11 : Direction touchée et service bloqué (+20)")
        raisons.append("concerne la Direction avec un service bloqué")

    if incident["categorie"] == "Sécurité":
        score += 30
        regles_declenchees.append("R12 : catégorie Sécurité (+30)")
        raisons.append("appartient à la catégorie Sécurité")

    score = max(score, 0)
    priorite_finale = determiner_priorite(score)
    explication = generer_explication(priorite_finale, score, raisons)

    return priorite_finale, score, regles_declenchees, explication


def determiner_priorite(score):
    if score <= 20:
        return "Faible"
    if score <= 45:
        return "Moyenne"
    if score <= 75:
        return "Élevée"
    return "Critique"


def generer_explication(priorite, score, raisons):
    if raisons:
        texte_raisons = ", ".join(raisons)
        return (
            f"La priorité est {priorite}, avec un score de {score}, "
            f"car l'incident {texte_raisons}."
        )

    return (
        f"La priorité est {priorite}, avec un score de {score}, "
        "car aucune règle importante d'aggravation n'a été déclenchée."
    )
