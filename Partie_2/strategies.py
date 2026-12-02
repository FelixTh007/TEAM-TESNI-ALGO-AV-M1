"""Partie 2 : qualités, gloutons et tirage Softmax."""
import math
import random

def qualites(objets, critere="densite"):
    if critere == "valeur":
        return [v for _w, v in objets]
    if critere == "densite":
        return [v / w for w, v in objets]
    raise ValueError("Le critère doit être 'valeur' ou 'densite'.")

def normaliser_min_max(scores):
    if not scores:
        raise ValueError("La liste des scores ne peut pas être vide.")
    minimum, maximum = min(scores), max(scores)
    if maximum == minimum:
        return [1.0 for _ in scores]
    return [(s - minimum) / (maximum - minimum) for s in scores]

def softmax(scores, temperature):
    if temperature <= 0:
        raise ValueError("La température doit être strictement positive.")
    if not scores:
        raise ValueError("La liste des scores ne peut pas être vide.")
    scores_echelles = [s / temperature for s in scores]
    maximum = max(scores_echelles)
    exp_scores = [math.exp(s - maximum) for s in scores_echelles]
    total = sum(exp_scores)
    return [x / total for x in exp_scores]

def probabilites_candidats(scores, temperature):
    return softmax(scores, temperature)

def tirer_pondere(candidats, probabilites, rng):
    if len(candidats) != len(probabilites) or not candidats:
        raise ValueError("Candidats et probabilités doivent être non vides et de même taille.")
    u = rng.random()
    cumul = 0.0
    for candidat, probabilite in zip(candidats, probabilites):
        cumul += probabilite
        if u < cumul:
            return candidat
    return candidats[-1]

def choisir(candidats, scores, temperature, rng):
    """T=0 : glouton, égalités départagées uniformément. T>0 : Softmax."""
    if not candidats:
        return None
    if temperature == 0:
        meilleur = max(scores)
        ex_aequo = [c for c, s in zip(candidats, scores) if math.isclose(s, meilleur)]
        return rng.choice(ex_aequo)
    probabilites = softmax(scores, temperature)
    return tirer_pondere(candidats, probabilites, rng)

def tentative_scoree(instance, critere="densite", temperature=0.0,
                     normalisation=False, rng=None):
    if rng is None:
        rng = random.Random()
    objets = instance["objets"]
    scores_tous = qualites(objets, critere)
    if normalisation:
        scores_tous = normaliser_min_max(scores_tous)

    selection, poids, valeur = [], 0, 0
    while valeur < instance["cible"]:
        candidats = [
            i for i, (w, _v) in enumerate(objets)
            if i not in selection and poids + w <= instance["capacite"]
        ]
        if not candidats:
            return None
        scores_candidats = [scores_tous[i] for i in candidats]
        choix = choisir(candidats, scores_candidats, temperature, rng)
        selection.append(choix)
        poids += objets[choix][0]
        valeur += objets[choix][1]
    return selection

def mesurer_politique(instance, politique, graines=(101, 202, 303),
                      tentatives_par_graine=300, temperature=0.0):
    lignes = []
    for graine in graines:
        rng = random.Random(graine)
        succes = 0
        for _ in range(tentatives_par_graine):
            if politique == "uniforme":
                # Tirage uniforme parmi les objets admissibles.
                from Partie_1.algorithmes import tentative_uniforme
                temoin = tentative_uniforme(instance, rng)
            elif politique == "glouton_valeur":
                temoin = tentative_scoree(instance, "valeur", 0.0, False, rng)
            elif politique == "glouton_densite":
                temoin = tentative_scoree(instance, "densite", 0.0, False, rng)
            elif politique == "softmax_densite":
                temoin = tentative_scoree(instance, "densite", temperature, True, rng)
            else:
                raise ValueError("Politique inconnue : " + politique)
            succes += temoin is not None
        lignes.append({
            "instance": instance["nom"], "politique": politique,
            "temperature": temperature, "graine": graine,
            "tentatives": tentatives_par_graine, "succes": succes,
            "taux_pct": 100 * succes / tentatives_par_graine
        })
    return lignes
