"""Partie 1 : validation, tentative uniforme et solveur à budget."""
import random

def charger_instance(chemin):
    import json
    with open(chemin, "r", encoding="utf-8") as fichier:
        return json.load(fichier)

def calculer_totaux(objets, indices):
    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids, valeur

def valider(instance, indices):
    """Retourne (valide, raison, poids, valeur). Les indices sont 0-based."""
    objets = instance["objets"]
    capacite = instance["capacite"]
    cible = instance["cible"]

    if not isinstance(indices, (list, tuple)):
        return False, "La décision doit être une liste ou un tuple.", 0, 0
    if any(not isinstance(i, int) or isinstance(i, bool) for i in indices):
        return False, "Un indice n'est pas un entier.", 0, 0
    if any(i < 0 or i >= len(objets) for i in indices):
        return False, "Indice hors limites.", 0, 0
    if len(indices) != len(set(indices)):
        return False, "Un objet est sélectionné plusieurs fois.", 0, 0

    poids, valeur = calculer_totaux(objets, indices)
    if poids > capacite:
        return False, "La capacité est dépassée.", poids, valeur
    if valeur < cible:
        return False, "La valeur cible n'est pas atteinte.", poids, valeur
    return True, "Témoin valide.", poids, valeur

def choisir_uniformement(candidats, rng):
    if not candidats:
        return None
    return rng.choice(candidats)

def tentative_uniforme(instance, rng):
    """Construit un sac depuis le sac vide et s'arrête dès que la cible est atteinte."""
    objets = instance["objets"]
    capacite = instance["capacite"]
    selection = []
    poids = 0
    valeur = 0

    while valeur < instance["cible"]:
        candidats = [
            i for i, (w, _v) in enumerate(objets)
            if i not in selection and poids + w <= capacite
        ]
        if not candidats:
            return None
        selection.append(choisir_uniformement(candidats, rng))
        poids, valeur = calculer_totaux(objets, selection)

    valide, _raison, _p, _v = valider(instance, selection)
    return selection if valide else None

def mesurer_tentatives(instance, graines=(101, 202, 303), tentatives_par_graine=300):
    lignes = []
    for graine in graines:
        rng = random.Random(graine)
        succes = sum(tentative_uniforme(instance, rng) is not None
                     for _ in range(tentatives_par_graine))
        lignes.append({
            "instance": instance["nom"], "graine": graine,
            "tentatives": tentatives_par_graine, "succes": succes,
            "taux_pct": 100 * succes / tentatives_par_graine
        })
    return lignes

def solveur_budget(instance, budget=300, graine=101):
    """Retourne OUI avec témoin, sinon INCONNU (jamais NON par simple échec aléatoire)."""
    rng = random.Random(graine)
    for numero in range(1, budget + 1):
        temoin = tentative_uniforme(instance, rng)
        if temoin is not None:
            return {"reponse": "OUI", "temoin": temoin, "tentative": numero}
    return {"reponse": "INCONNU", "temoin": None, "tentative": budget}
