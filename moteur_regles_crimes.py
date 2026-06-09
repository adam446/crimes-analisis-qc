def analyser_crime(crime):
    """Analyse un crime SPVM synthetique et retourne la priorite, le score et l'explication."""
    score = 0
    regles_declenchees = []
    raisons = []

    signalements_30j = int(crime["signalements_30j"])

    if crime["categorie"] in ["Homicide", "Infraction entrainant la mort"]:
        score += 70
        regles_declenchees.append("C1 : crime tres grave (+70)")
        raisons.append("appartient a une categorie tres grave")

    if crime["categorie"] in ["Vol qualifie", "Introduction"]:
        score += 35
        regles_declenchees.append("C2 : crime contre la personne ou intrusion (+35)")
        raisons.append("presente un risque direct pour les personnes ou les lieux")

    if crime["categorie"] in ["Vol de vehicule a moteur", "Vol dans / sur vehicule"]:
        score += 20
        regles_declenchees.append("C3 : crime lie aux vehicules (+20)")
        raisons.append("concerne les vehicules")

    if crime["quart"] == "Nuit":
        score += 15
        regles_declenchees.append("C4 : evenement de nuit (+15)")
        raisons.append("survient durant la nuit")

    if signalements_30j >= 8:
        score += 30
        regles_declenchees.append("C5 : forte recurrence locale sur 30 jours (+30)")
        raisons.append("se produit dans un secteur a forte recurrence recente")
    elif signalements_30j >= 4:
        score += 15
        regles_declenchees.append("C6 : recurrence locale moderee sur 30 jours (+15)")
        raisons.append("se produit dans un secteur avec une recurrence recente")

    if crime["proximite_ecole"] == "oui":
        score += 20
        regles_declenchees.append("C7 : proximite d'une ecole (+20)")
        raisons.append("est situe pres d'une ecole")

    if crime["recurrence_lieu"] == "oui":
        score += 25
        regles_declenchees.append("C8 : lieu recurrent (+25)")
        raisons.append("touche un lieu deja signale plusieurs fois")

    if crime["categorie"] == "Mefait":
        score -= 10
        regles_declenchees.append("C9 : mefait sans aggravant majeur (-10)")
        raisons.append("est un mefait moins prioritaire sans autre aggravant")

    score = max(score, 0)
    priorite = determiner_priorite_crime(score)
    explication = generer_explication_crime(priorite, score, raisons)

    return priorite, score, regles_declenchees, explication


def determiner_priorite_crime(score):
    if score <= 20:
        return "Faible"
    if score <= 45:
        return "Moyenne"
    if score <= 75:
        return "Élevée"
    return "Critique"


def generer_explication_crime(priorite, score, raisons):
    if raisons:
        return (
            f"La priorite est {priorite}, avec un score de {score}, "
            f"car le crime {', '.join(raisons)}."
        )

    return (
        f"La priorite est {priorite}, avec un score de {score}, "
        "car aucun facteur d'aggravation important n'a ete detecte."
    )
