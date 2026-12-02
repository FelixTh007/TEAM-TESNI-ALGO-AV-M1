
"""
Génération de la courbe comparative PNG et du rapport PDF.

Ce fichier doit être placé à la racine du projet,
au même niveau que main.py.

toute codes qui se trouve ici est entierment creer par IA , par manque de temps 
"""

from pathlib import Path
import csv

import matplotlib.pyplot as plt

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)


# ============================================================
# CONFIGURATION
# ============================================================

RACINE = Path(__file__).resolve().parent
DOSSIER_RESULTATS = RACINE / "resultats"


# ============================================================
# LECTURE DES CSV
# ============================================================

def lire_csv(nom_fichier):

    chemin = DOSSIER_RESULTATS / nom_fichier

    if not chemin.exists():
        raise FileNotFoundError(
            f"Fichier introuvable : {chemin}\n"
            "Exécute d'abord main.py pour générer les CSV."
        )

    with open(chemin, "r", newline="", encoding="utf-8-sig") as fichier:
        return list(csv.DictReader(fichier))


# ============================================================
# AGRÉGATION DES RÉSULTATS DE LA PARTIE 3
# ============================================================

def agreger_partie3(lignes):

    groupes = {}

    for ligne in lignes:

        politique = ligne["politique"]
        temperature = float(ligne["temperature"])

        cle = (politique, temperature)

        if cle not in groupes:
            groupes[cle] = {
                "succes": 0,
                "tentatives": 0
            }

        groupes[cle]["succes"] += int(ligne["succes"])
        groupes[cle]["tentatives"] += int(ligne["tentatives"])

    resultats = []

    for (politique, temperature), valeurs in groupes.items():

        succes = valeurs["succes"]
        tentatives = valeurs["tentatives"]

        taux = (
            succes / tentatives * 100
            if tentatives > 0 else 0
        )

        resultats.append({
            "politique": politique,
            "temperature": temperature,
            "succes": succes,
            "tentatives": tentatives,
            "taux_pct": taux
        })

    return resultats


# ============================================================
# GÉNÉRATION DE LA COURBE COMPARATIVE
# ============================================================

def generer_courbe():

    lignes = lire_csv("partie3_compromis10.csv")

    resultats = agreger_partie3(lignes)

    uniforme = next(
        (r for r in resultats if r["politique"] == "uniforme"),
        None
    )

    glouton = next(
        (r for r in resultats if r["politique"] == "glouton_densite"),
        None
    )

    softmax = sorted(
        [
            r for r in resultats
            if r["politique"] == "softmax_densite"
        ],
        key=lambda r: r["temperature"]
    )

    if not softmax:
        raise ValueError(
            "Aucun résultat Softmax trouvé dans le CSV."
        )

    plt.figure(figsize=(10, 6))

    # Courbe Softmax
    plt.plot(
        [r["temperature"] for r in softmax],
        [r["taux_pct"] for r in softmax],
        marker="o",
        linewidth=2,
        label="Softmax"
    )

    # Référence uniforme
    if uniforme is not None:

        plt.axhline(
            y=uniforme["taux_pct"],
            linestyle="--",
            label=f"Uniforme ({uniforme['taux_pct']:.2f} %)"
        )

    # Référence gloutonne
    if glouton is not None:

        plt.axhline(
            y=glouton["taux_pct"],
            linestyle=":",
            label=f"Glouton densité ({glouton['taux_pct']:.2f} %)"
        )

    plt.xlabel("Température")
    plt.ylabel("Taux de succès (%)")

    plt.title(
        "Comparaison des stratégies — compromis_10"
    )

    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()

    chemin = DOSSIER_RESULTATS / "courbe_temperature.png"

    plt.savefig(
        chemin,
        dpi=180
    )

    plt.close()

    return chemin, resultats


# ============================================================
# OUTIL DE CRÉATION DES TABLEAUX PDF
# ============================================================

def creer_tableau(donnees):

    tableau = Table(
        donnees,
        repeatRows=1
    )

    tableau.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#DCE6F1")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.HexColor("#172B4D")
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "ALIGN",
                (0, 0),
                (-1, -1),
                "CENTER"
            ),
            (
                "VALIGN",
                (0, 0),
                (-1, -1),
                "MIDDLE"
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "BOTTOMPADDING",
                (0, 0),
                (-1, -1),
                7
            ),
            (
                "TOPPADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    return tableau


# ============================================================
# GÉNÉRATION DU RAPPORT PDF
# ============================================================

def generer_pdf():

    chemin_courbe = DOSSIER_RESULTATS / "courbe_temperature.png"

    if not chemin_courbe.exists():
        generer_courbe()

    styles = getSampleStyleSheet()

    chemin_pdf = DOSSIER_RESULTATS / "rapport_resultats.pdf"

    document = SimpleDocTemplate(
        str(chemin_pdf),
        pagesize=A4,
        rightMargin=1.5 * cm,
        leftMargin=1.5 * cm,
        topMargin=1.5 * cm,
        bottomMargin=1.5 * cm
    )

    contenu = []

    # --------------------------------------------------------
    # TITRE
    # --------------------------------------------------------

    contenu.append(
        Paragraph(
            "HACKATHON — PROBLÈME DU SAC À DOS 0-1",
            styles["Title"]
        )
    )

    contenu.append(
        Paragraph(
            "TEAM TESNI — Algorithmique avancée — Master 1",
            styles["Normal"]
        )
    )

    contenu.append(Spacer(1, 15))

    # --------------------------------------------------------
    # PROTOCOLE
    # --------------------------------------------------------

    contenu.append(
        Paragraph(
            "Protocole expérimental",
            styles["Heading2"]
        )
    )

    contenu.append(
        Paragraph(
            "Les résultats sont regroupés à partir des CSV produits "
            "par le programme principal. Les taux sont calculés par "
            "le rapport entre le nombre total de succès et le nombre "
            "total de tentatives.",
            styles["BodyText"]
        )
    )

    contenu.append(Spacer(1, 12))

    # --------------------------------------------------------
    # PARTIE 1
    # --------------------------------------------------------

    p1 = lire_csv("partie1_cours3.csv")

    contenu.append(
        Paragraph(
            "Partie 1 — Validation et tirage uniforme",
            styles["Heading2"]
        )
    )

    donnees = [
        ["Graine", "Tentatives", "Succès", "Taux"]
    ]

    total_succes = 0
    total_tentatives = 0

    for ligne in p1:

        donnees.append([
            ligne["graine"],
            ligne["tentatives"],
            ligne["succes"],
            f'{float(ligne["taux_pct"]):.2f} %'
        ])

        total_succes += int(ligne["succes"])
        total_tentatives += int(ligne["tentatives"])

    taux_total = (
        total_succes / total_tentatives * 100
        if total_tentatives else 0
    )

    donnees.append([
        "TOTAL",
        str(total_tentatives),
        str(total_succes),
        f"{taux_total:.2f} %"
    ])

    contenu.append(creer_tableau(donnees))
    contenu.append(Spacer(1, 15))

    # --------------------------------------------------------
    # PARTIE 2
    # --------------------------------------------------------

    p2 = lire_csv("partie2_qualite6.csv")

    contenu.append(
        Paragraph(
            "Partie 2 — Qualités, gloutons et Softmax",
            styles["Heading2"]
        )
    )

    groupes = {}

    for ligne in p2:

        politique = ligne["politique"]

        if politique not in groupes:
            groupes[politique] = [0, 0]

        groupes[politique][0] += int(ligne["succes"])
        groupes[politique][1] += int(ligne["tentatives"])

    donnees = [
        ["Politique", "Succès / tentatives", "Taux"]
    ]

    for politique, valeurs in groupes.items():

        succes, tentatives = valeurs

        taux = (
            succes / tentatives * 100
            if tentatives else 0
        )

        donnees.append([
            politique,
            f"{succes}/{tentatives}",
            f"{taux:.2f} %"
        ])

    contenu.append(creer_tableau(donnees))
    contenu.append(Spacer(1, 15))

    # --------------------------------------------------------
    # PARTIE 3
    # --------------------------------------------------------

    p3 = lire_csv("partie3_compromis10.csv")

    resultats = agreger_partie3(p3)

    contenu.append(
        Paragraph(
            "Partie 3 — Recherche du meilleur compromis",
            styles["Heading2"]
        )
    )

    donnees = [
        ["Réglage", "Succès / tentatives", "Taux"]
    ]

    for resultat in resultats:

        politique = resultat["politique"]
        temperature = resultat["temperature"]

        if politique == "uniforme":
            nom = "Tirage uniforme"

        elif politique == "glouton_densite":
            nom = "Glouton densité"

        elif politique == "softmax_densite":
            nom = f"Softmax T={temperature:g}"

        else:
            nom = politique

        donnees.append([
            nom,
            f'{resultat["succes"]}/{resultat["tentatives"]}',
            f'{resultat["taux_pct"]:.2f} %'
        ])

    contenu.append(creer_tableau(donnees))
    contenu.append(Spacer(1, 15))

    # --------------------------------------------------------
    # COURBE
    # --------------------------------------------------------

    contenu.append(
        Paragraph(
            "Courbe comparative",
            styles["Heading2"]
        )
    )

    contenu.append(
        Image(
            str(chemin_courbe),
            width=16 * cm,
            height=9.6 * cm
        )
    )

    contenu.append(Spacer(1, 10))

    # --------------------------------------------------------
    # MEILLEURE TEMPÉRATURE
    # --------------------------------------------------------

    softmax = [
        r for r in resultats
        if r["politique"] == "softmax_densite"
    ]

    if softmax:

        meilleur = max(
            softmax,
            key=lambda r: r["taux_pct"]
        )

        contenu.append(
            Paragraph(
                f"Meilleure température testée : "
                f"T = {meilleur['temperature']:g}, "
                f"avec un taux de succès de "
                f"{meilleur['taux_pct']:.2f} % "
                f"({meilleur['succes']}/"
                f"{meilleur['tentatives']}).",
                styles["BodyText"]
            )
        )

    contenu.append(Spacer(1, 12))

    # --------------------------------------------------------
    # CONCLUSION
    # --------------------------------------------------------

    contenu.append(
        Paragraph(
            "Conclusion",
            styles["Heading2"]
        )
    )

    contenu.append(
        Paragraph(
            "La température influence directement le comportement "
            "de la sélection Softmax. Une température faible "
            "favorise les candidats ayant les meilleurs scores, "
            "tandis qu'une température élevée favorise davantage "
            "l'exploration. Le meilleur réglage dépend de "
            "l'instance étudiée et ne constitue pas une valeur "
            "universelle.",
            styles["BodyText"]
        )
    )

    contenu.append(Spacer(1, 8))

    contenu.append(
        Paragraph(
            "Un échec après un nombre limité de tentatives ne "
            "démontre pas mathématiquement l'impossibilité d'une "
            "solution. Il signifie uniquement qu'aucun témoin "
            "n'a été trouvé pendant le budget expérimental.",
            styles["BodyText"]
        )
    )

    document.build(contenu)

    return chemin_pdf


# ============================================================
# EXÉCUTION DIRECTE DU GÉNÉRATEUR
# ============================================================

if __name__ == "__main__":

    DOSSIER_RESULTATS.mkdir(
        parents=True,
        exist_ok=True
    )

    chemin_png, resultats = generer_courbe()

    chemin_pdf = generer_pdf()

    print("Courbe générée :", chemin_png)
    print("Rapport PDF généré :", chemin_pdf)
