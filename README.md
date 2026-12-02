# TEAM TESNI 

<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** … 3 étudiants  · **Mention et niveau :** M1 - IGGLIA

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| THIA Félicien | @FelixTh007 |
| RAHELIARINIRINA Valisoa Julie | @Valisoa11(FelixTh007) |  car manque de materiel donc obligee d'etre ensemble pour l'assemblage et autres
| RANDRIANARIVELO Tesni | @tesnirandr |

| | |
|---|---|
| **Dépôt** | https://github.com/FelixTh007/TEAM-TESNI-ALGO-AV-M1 |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui  |
| **Date du dernier commit** | 02/12/2026 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python 3. |
| **Bibliothèques utilisées** (et pourquoi) | bibliothèque standard (`json`, `random`, `math`, `csv`, `pathlib`) pour les algorithmes ; `matplotlib` pour la courbe ; `reportlab` pour le rapport PDF. |
| **Générateur pseudo-aléatoire** | `random.Random(graine)`, initialisé séparément pour chaque graine et chaque réglage. |
| **Graines** | 101, 202 et 303. |
| **Tentatives par graine et par réglage** | 300 tentatives par graine et par réglage, soit 900 tentatives par réglage. |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
python -m pip install -r requirements.txt
python main.py
```

`main.py` lance les trois parties, produit les CSV, la courbe PNG et le rapport PDF dans `resultats/`. c'est a dire que le dossie resultats est entierment suprimable

Organisation du dépôt (un mot par fichier ou dossier) :

```text
Partie_1/algorithmes.py       Validation, tentative uniforme, solveur à budget
Partie_2/strategies.py        Qualités, normalisation, glouton, Softmax
Partie_3/experiences.py      Expériences reproductibles sur compromis_10
instances/                    Instances JSON fournies
resultats/                    CSV, courbe comparative et rapport PDF
main.py                       Point d'entrée unique
generer_livrables.py          Génération du graphique et du PDF
brouillon.py                  Notes et expérimentations d'apprentissage
```



Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

…

---- `partie1_cours3.csv` : instance, graine, tentatives, succès, taux.
---- `verification_tirage_cours3.csv` : objet, probabilité théorique, fréquence observée, nombre de tirages.
---- `partie2_qualite6.csv` : instance, politique, température, graine, tentatives, succès, taux.
---- `partie3_compromis10.csv` : une ligne par réglage et par graine ; politique, température, graine, tentatives, succès, taux.

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 7 | 12 | Invalide : capacité 6 dépassée |
| (1, 0, 0) | {A}  | 4 | 7 | Invalide : valeur 10 non atteinte |
| (0, 1, 1) | {B, C} | 6 | 10 | Valide : capacité respectée et cible atteinte |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :
      une tentative réussit si elle commence par B ou C. Si elle commence par A, les deux autres objets ne tiennent plus. Si elle commence par
      B ou C, l'autre objet de poids 3 devient le seul objet restant admissible. La probabilité de succès est donc **2/3 ≈ 66,67 %**.
…

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : Les objets sont stockés dans les fichiers JSON sous forme de couples `[poids, valeur]`, et les décisions sous forme de listes d'indices commençant à zéro
- Ce que vérifie notre fonction de validation, dans quel ordre : `valider` vérifie le type et les bornes des indices, l'absence de doublons, la capacité et la cible.
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête : `tentative_uniforme` part du sac vide, choisit uniformément parmi les objets non sélectionnés qui tiennent encore, et s'arrête dès que la cible est atteinte ou qu'aucun objet n'est admissible.

### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| 101 | 300 | 196 | 65.33 % |
| 202 | 300 | 198 | 66.00 % |
| 303 | 300 | 201 | 67.00 % |
| **Total** | | **900** | **595** | **66.11 %** |


…

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :


**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

…
le solveur renvoie `OUI` dès qu'il trouve un témoin validé. Après 300 échecs, il renvoie `INCONNU`.

Pour `impossible_3`, la cible 11 dépasse l'optimum fourni (10), donc aucune s0olution n'existe.
Cependant, la règle générale du solveur reste correcte : un échec d'une recherche aléatoire bornée ne suffit pas à prouver l'impossibilité ; il justifie `INCONNU`, pas `NON`.


---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- **Glouton par valeur :** il choisit d'abord A (valeur 19). Il ne reste qu'une capacité de 1, donc aucun petit objet ne peut être ajouté ; la cible 25 n'est pas atteinte.
- **Glouton par densité :** les petits objets ont une densité de 2,5, contre environ 2,111 pour A. Il privilégie les petits objets ; cinq petits objets atteignent exactement poids 10 et valeur 25.


### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :
Pour les candidats admissibles, le programme calcule la Softmax de leurs scores : division par la température, soustraction du score maximal mis à l'échelle pour stabiliser l'exponentielle, exponentiation puis division par la somme. Un nombre `u` uniforme dans [0,1[ est comparé aux probabilités cumulées. Si un effet d'arrondi empêche le dépassement, le dernier candidat est renvoyé. À T=0, le programme choisit uniformément parmi les candidats dont le score est maximal.
…

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | 1,750000 | 0,534989 | 0,534989 |
| B | 1,666667 | 0,232505 | 0,767495 |
| C | 1,666667 | 0,232505 | 1,000000 |

Somme des probabilités : 1  · Objet tiré pour u = 0,60 : le cumul d'A est insuffisant, celui de B dépasse 0,60 : **B est tiré**.

### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | 0.534989 | 0.5238 |
| B | 0.232505 | 0.2361 |
| C | 0.232505 | 0.2401 |


Mesures sur `qualite_6` (scores normalisés) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| uniforme | 751/900 | 83.44 % |
| glouton_valeur | 0/900 | 0.00 % |
| glouton_densite | 900/900 | 100.00 % |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

…
En general, les glouton suivent toujours leurs regle comme toujours, car il choisit toujours celui qui est le plus massifs sous certain conditions et qui fait que cela produisent comme une choix assez boolean, vrai ou faux 
---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

…
Sur `compromis_10`, le glouton par densité choisit A (car densité maximale 7/4 = 1,75), qui occupe 4 unités de capacité et empêche d'ajouter B ou C (poids 3 chacun) ; la cible 10 n'est pas atteinte. À l'inverse, une politique presque uniforme peut gaspiller les premières places sur les sept objets de poids 3 et valeur 1. La bonne combinaison nécessite de choisir B et C.

Pour cette partie, les densités sont normalisées une seule fois par instance dans [0,1], comme demandé dans le sujet. Le glouton à T=0 choisit le score maximal ; les températures positives utilisent la Softmax.


### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| uniforme | 19/900 | 2.11 % |
| glouton densité | 0/900 | 0.00 % |
| T=0.05 | 341/900 | 37.89 % |
| T=0.15 | 503/900 | 55.89 % |
| T=0.3 | 390/900 | 43.33 % |
| T=0.7 | 121/900 | 13.44 % |
| T=2 | 42/900 | 4.67 % |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](resultats/courbe_temperature.png)

**Meilleur réglage essayé :** …T=0.15 avec **55.89 %** (503/900).

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

…
La température T = 0.15 donne le meilleur taux parmi les réglages testés. Une température trop basse concentre presque tout le poids sur A, qui est un mauvais premier choix pour atteindre la cible. Une température trop élevée rend les petits objets de faible score trop faciles à sélectionner, ce qui réduit la probabilité de tirer B puis C avant de bloquer la capacité. Une température intermédiaire équilibre l'exploration et la préférence pour les objets utiles. Ce résultat est propre à cette instance et à cette liste de températures ; il ne définit pas une température optimale universelle.

---

## 4. Approfondissement (facultatif)

Tableau ou fichier CSV de référence : …

1. Deux cibles sur la même instance : …
2. Les trois tailles à fraction d'optimum fixée : …
3. Comparaison des deux familles : …
4. Effet de la taille, conclusion : …
5. Comment interpréter un taux mesuré de 0 % : …

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

…
Le tirage pondéré par Softmax peut servir à sélectionner le prochain token d'un modèle de langage à partir d'une distribution de probabilités. Les scores proviendraient alors des logits calculés par le réseau neuronal pour chaque token possible.

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

…
Sur `qualite_6`, le glouton par densité atteint 100 % sur 900 tentatives, alors que le glouton par valeur obtient 0 % ; l'uniforme obtient 83.44 %. Sur `compromis_10`, le meilleur réglage essayé est T=0.15 à 55.89 %, devant la référence uniforme (2.11 %) et le glouton densité (0.00 %). Le meilleur compromis dépend de la structure de l'instance et de la cible.

Un taux mesuré de 0 % signifie qu'aucune tentative du budget n'a trouvé de témoin ; il ne prouve pas à lui seul qu'aucune solution n'existe.

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [X] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| THIA Félicien  | ChatGPT (GPT-6) | Explications pédagogiques sur Softmax, température, échantillonnage, débogage, aide à la conception et à la génération de code, tests et rédaction de livrables | Fonctions Softmax et sac à dos, parties 2 et 3, `main.py`, CSV, courbe, rapport et README |
| RAHELIARINIRINA Valisoa julie| ChatGPT (GPT-6) | Explications pédagogiques sur Softmax, température, échantillonnage, débogage
| RANDRIANARIVELO Tesni | Claude | Explications pédagogiques, illustration des concepts par des exemples, clarification des termes techniques et aide à la compréhension des syntaxes de programmation | Première partie du projet : compréhension des notions, des algorithmes et des syntaxes de programmation |



### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. le probleme du sac a dos etant l'objectif, je souhaiterai que tu m'apprene comment me servir par algorihtme  l'utilisation de softmax et sa temperature, afin que je puisse  a la fin l'appliquer sur le probleme du sac a dos, 
mais neamoins, le probleme du sac a dos methode de va etre le niveau 10, les 3 dernier exercices sera la refernce de que dois je savoir maitriser d ici la fin de la journee, je suis un etudiant en Master One en Intelligence artificeiel, gernie logiciele et cybersecurite pour info, le codage c'est mon point fort , on va user de python , et pas de bibliotheque a part celle des maths si besoin

--> https://chatgpt.com/share/6b0cb950-0a34-83ea-8efd-6f3a2dbf002d
--> https://chatgpt.com/share/6b100fbb-7720-83e9-a041-b17488dbec17

(On tient a preciser que ces prompts ont ete faits pour qu'on puisse approfondir le probleme de sac a dos durant un lapse de temps et c'est tres long mais, le brouillon pourrais servir de reference avec)

2. …

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| fichier genere_livrables.py | X | … | … |
| Readme| | X (pour reformuler, et formuler des phrases en francais)| … | … |





### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

…
En general, l'utilisations d'IA etait fait pour nous former a pouvoir maitriser l'exercice, 
mais durant mon apprentissage j'ai eu cette conversation 
4. Une question importante pour vérifier ta compréhension
Imaginons maintenant que la fonction sélectionne D après avoir sélectionné B.
- Poids de B : 3
- Poids de D : 2
- Capacité maximale : 6
Quels seront les prochains candidats admissibles ?

Réponds sans exécuter le code. C'est important pour vérifier que tu maîtrises bien la logique avant de passer à la construction complète du sac à dos.


MOI : normalmenet aucun , il n'y en aura pas

Pas exactement ! Il reste encore C qui est admissible. 😉

Regardons les calculs :
- Capacité maximale : 6
- Poids de B : 3
- Poids de D : 2
- Poids actuel : \(3+2=5\)
- Capacité restante : \(6-5=1\)
Les objets encore disponibles sont :
- A : poids 5 → impossible
- C : poids 3 → impossible
- E : poids 2 → impossible
Tu avais donc raison : aucun candidat n'est admissible.

Petite correction à mon explication précédente : C ne peut pas être ajouté, car il pèse 3 et il ne reste qu'une unité de capacité.
Réponse validée
Tu as bien compris le mécanisme. On peut maintenant passer à l'étape suivante : construire progressivement le sac à dos en répétant cette sélection jusqu'à ce qu'il n'y ait plus de candidat admissible.

-- IL A VU SON ERREUR EN MEME TEMPS ET IL A CORRIGE CELA
---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| Thia | Assemblage des fichiers, (tous, fichiers)|
| Valisoa | Aide pour codes, resolutions,  |
| Tesni | Partie_1 la fonction etait faite et repris, |

PS: la contribution globale etait fait par le goupe mais si certaine fichier ont ete ecris separment c'est qu'il y avait modification a la maison sinon le reste etait discuter presentiellement, comme le fait que le compte de Valisoa ne soit pas mentionnee dans github alors
qu'elle a contribuee
---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…
youtube: https://www.youtube.com/watch?v=oJU6-qW6xZU
              https://www.youtube.com/watch?v=MtcfQoeB5pY


---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| THIA Félicien | 02/12/2026 |
| RAHELIARINIRINA Valisoa Julie | 02/12/2026 |
| RANDRIANARIVELO Tesni | 02/12/2026 |


