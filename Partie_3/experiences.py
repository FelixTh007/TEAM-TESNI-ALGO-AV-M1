"""Partie 3 : protocole reproductible sur compromis_10."""
import csv
from Partie_2.strategies import mesurer_politique

GRAINES = (101, 202, 303)
TENTATIVES_PAR_GRAINE = 300
TEMPERATURES = (0.05, 0.15, 0.30, 0.70, 2.0)

def executer_experiences(instance, chemin_csv):
    configurations = [
        ("uniforme", 0.0),
        ("glouton_densite", 0.0),
        *[("softmax_densite", t) for t in TEMPERATURES],
    ]
    lignes = []
    for politique, temperature in configurations:
        lignes.extend(mesurer_politique(
            instance, politique, GRAINES, TENTATIVES_PAR_GRAINE, temperature
        ))

    champs = ["instance", "politique", "temperature", "graine",
              "tentatives", "succes", "taux_pct"]
    with open(chemin_csv, "w", newline="", encoding="utf-8") as fichier:
        writer = csv.DictWriter(fichier, fieldnames=champs)
        writer.writeheader()
        writer.writerows(lignes)
    return lignes

def agreger_resultats(lignes):
    groupes = {}
    for ligne in lignes:
        cle = (ligne["politique"], ligne["temperature"])
        groupe = groupes.setdefault(cle, {"tentatives": 0, "succes": 0})
        groupe["tentatives"] += ligne["tentatives"]
        groupe["succes"] += ligne["succes"]
    resultat = []
    for (politique, temperature), valeurs in groupes.items():
        resultat.append({
            "politique": politique, "temperature": temperature,
            "tentatives": valeurs["tentatives"], "succes": valeurs["succes"],
            "taux_pct": 100 * valeurs["succes"] / valeurs["tentatives"]
        })
    return resultat
