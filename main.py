"""Point d'entrée unique du projet TEAM TESNI."""
from pathlib import Path
from generer_livrables import generer_courbe, generer_pdf
import json
import csv
import random

from Partie_1.algorithmes import (
    valider, mesurer_tentatives, solveur_budget
)
from Partie_2.strategies import (
    qualites, normaliser_min_max, softmax, mesurer_politique
)
from Partie_3.experiences import executer_experiences, agreger_resultats

RACINE = Path(__file__).resolve().parent
DOSSIER_INSTANCES = RACINE / "instances"
DOSSIER_RESULTATS = RACINE / "resultats"

def charger_instance(nom):
    with open(DOSSIER_INSTANCES / f"{nom}.json", encoding="utf-8") as f:
        return json.load(f)

def enregistrer_csv(chemin, lignes, champs):
    with open(chemin, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=champs)
        writer.writeheader()
        writer.writerows(lignes)

def partie1():
    print("\\n" + "="*65 + "\\nPARTIE 1 — VALIDATION ET TENTATIVE UNIFORME\\n" + "="*65)
    cours = charger_instance("cours_3")
    cas = [[0, 1], [0], [1, 2]]
    for indices in cas:
        ok, raison, poids, valeur = valider(cours, indices)
        print(f"Indices {indices} : poids={poids}, valeur={valeur}, "
              f"valide={ok} ({raison})")
    lignes = mesurer_tentatives(cours)
    enregistrer_csv(DOSSIER_RESULTATS/"partie1_cours3.csv", lignes,
                    ["instance","graine","tentatives","succes","taux_pct"])
    total_s = sum(x["succes"] for x in lignes)
    total_t = sum(x["tentatives"] for x in lignes)
    print(f"cours_3 : {total_s}/{total_t} succès = {100*total_s/total_t:.2f}%")
    impossible = charger_instance("impossible_3")
    print("Solveur cours_3 :", solveur_budget(cours))
    print("Solveur impossible_3 :", solveur_budget(impossible))
    print("Rappel : INCONNU signifie qu'aucun témoin n'a été trouvé dans le budget,")
    print("pas que l'impossibilité mathématique a été démontrée.")

def partie2():
    print("\\n" + "="*65 + "\\nPARTIE 2 — QUALITÉS, GLOUTONS ET SOFTMAX\\n" + "="*65)
    cours = charger_instance("cours_3")
    densites = qualites(cours["objets"], "densite")
    probas = softmax(densites, 0.10)
    print("cours_3 — densités brutes :", [round(x, 6) for x in densites])
    print("cours_3 — probabilités T=0.10 :", [round(x, 6) for x in probas])
    print("Somme :", sum(probas))
    cumul = 0
    for nom, p in zip(cours["noms"], probas):
        cumul += p
        print(f"{nom}: P={p:.6f}, cumul={cumul:.6f}")
    print("Pour u=0.60, objet tiré :", next(
        (nom for nom, cumul in _cumuls(cours["noms"], probas) if 0.60 < cumul),
        cours["noms"][-1]
    ))
    
    #Verifications suplementaires
    rng = random.Random(101)
    repetitions = 10000
    comptes = {nom: 0 for nom in cours["noms"]}
    from Partie_2.strategies import tirer_pondere
    for _ in range(repetitions):
        comptes[tirer_pondere(cours["noms"], probas, rng)] += 1
    lignes_freq = [{
        "objet": nom, "probabilite_attendue": probas[i],
        "frequence_observee": comptes[nom]/repetitions,
        "tirages": repetitions
    } for i, nom in enumerate(cours["noms"])]
    enregistrer_csv(DOSSIER_RESULTATS/"verification_tirage_cours3.csv",
                    lignes_freq, ["objet","probabilite_attendue","frequence_observee","tirages"])
    print("Fréquences observées sur 10 000 tirages :", comptes)

    qualite = charger_instance("qualite_6")
    politiques = [
        ("uniforme", "uniforme", 0),
        ("glouton_valeur", "glouton_valeur", 0),
        ("glouton_densite", "glouton_densite", 0)
    ]
    mesures = []
    for nom_affiche, politique, t in politiques:
        mesures.extend(mesurer_politique(qualite, politique, (101,202,303), 300, t))
    enregistrer_csv(DOSSIER_RESULTATS/"partie2_qualite6.csv", mesures,
                    ["instance","politique","temperature","graine","tentatives","succes","taux_pct"])
    for politique in [x[1] for x in politiques]:
        groupe = [x for x in mesures if x["politique"] == politique]
        s, n = sum(x["succes"] for x in groupe), sum(x["tentatives"] for x in groupe)
        print(f"qualite_6 {politique}: {s}/{n} = {100*s/n:.2f}%")

def _cumuls(noms, probabilites):
    total = 0
    result = []
    for nom, p in zip(noms, probabilites):
        total += p
        result.append((nom, total))
    return result

def partie3():
    print("\\n" + "="*65 + "\\nPARTIE 3 — COMPROMIS_10\\n" + "="*65)
    instance = charger_instance("compromis_10")
    lignes = executer_experiences(instance, DOSSIER_RESULTATS/"partie3_compromis10.csv")
    resume = agreger_resultats(lignes)
    for x in resume:
        libelle = "Tirage uniforme" if x["politique"] == "uniforme" else (
            "Glouton densité" if x["politique"] == "glouton_densite" else f"Softmax T={x['temperature']}"
        )
        print(f"{libelle:22s} : {x['succes']}/{x['tentatives']} = {x['taux_pct']:.2f}%")
    return resume

def main():
    DOSSIER_RESULTATS.mkdir(exist_ok=True)
    partie1()
    partie2()
    resume = partie3()

    
    chemin_courbe, points = generer_courbe()
    chemin_pdf = generer_pdf()
    print("\nTous les livrables ont été générés dans :", DOSSIER_RESULTATS)
    print("Courbe :", chemin_courbe.name)
    print("Rapport :", chemin_pdf.name)

if __name__ == "__main__":
    main()
