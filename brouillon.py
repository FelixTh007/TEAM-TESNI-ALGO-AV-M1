""" NOTRE UTILISATION DE L'IA se presente par le fait qu'on l'utilise pour bien apprendre au lieu de faire notre boulot meme les plus faciles a notre place,
      cette section et dedier sur l'exploration des foncitons en python, la source de certaine code, et aussi l'apprentissage des methodes, greedy et softmax sur les
      decisions

      le prompt etait, de nous apprendre ce que voudrais dire les mots compliquee, comme graines et le reste, et puis de donnner une serie d'exercice de niveau 1 a 10 
      pour pouvoir etre indepandant des IA durant la conception 
 """



import random
import math 
diction = {
      "poids/val" : [[5,15],[3,10],[2,6],[4,8]],
      "name" : ["A","B","C","D"]
}

#  for key in diction:
#       print(diction[key][1])

def scoreVal(dictionaire):
      scoreValeur = []
      for val in diction["poids/val"]:
            scoreValeur.append(val[1])
      # print(scoreValeur)
      return scoreValeur





# for i, key in enumerate(diction["name"]):
      # print(f"|------{key} --- | ----- {stock1[i]} -----|-----{stock2[i]}------|")


#  exercice 2 , 



def normalisationIntervalle(score):
      newScore = []
      maximumX = max(score)
      minimumX = min(score)

      if maximumX == minimumX:
            for x in score:
                  newScore.append(1)
            return newScore

      for x in score:
            newScore.append((x - minimumX) / (maximumX - minimumX))

      return newScore



# print(stock3)

score = [3,2,1]

def softmax(litesScores, temperatures=1):
      if (temperatures <= 0):
            raise ValueError("toutes temperatures devrait etre strictement positif non nul")
      if len(litesScores) == 0:
            raise ValueError("La liste des scores ne peut pas etre vide")

      newScores = [x / temperatures for x in litesScores]
      maximum = max(newScores)
      
      exponentiel_socres = [(math.exp(y - maximum)) for y in newScores]
      somme = sum(exponentiel_socres)

      probablites = [x / somme for x in exponentiel_socres]

      return probablites


def choisir(candidats, probabilites,u):
      if not(0 <= u  and u < 1):
            raise ValueError("u devrait toujorus comprise entre [0:1[")
      if len(candidats) != len(probabilites):
            raise ValueError("Les listes doivent avoir la meme longueur")
      cumul = 0

      for candidat, x in zip( candidats, probabilites):
            cumul += x 
            if u < cumul :
                  return candidat 

      return candidats[len(candidats)-1]

resultats = {
      "A": 0,
      "B": 0,
      "C": 0
}
candidats = ["A", "B", "C"]
probabilites = [0.5, 0.3, 0.2]

objets = {
    "A": [5, 12],
    "B": [3, 8],
    "C": [3, 8],
    "D": [2, 3],
    "E": [2, 3],
}

def scoreDensite(dicitonnaire):
      valeurRetour = []
      for val in dicitonnaire:
            valeurRetour.append(dicitonnaire[val][1]/dicitonnaire[val][0])
      # print(valeurRetour)
      return(valeurRetour)

def objetAdmissible(dictionnaire, objetDejaCible,poidsActuel,capacite):
      objetRetour= []
      newDictio = dictionnaire.copy()
      if (objetDejaCible):
            for alpha in objetDejaCible:
                  newDictio.pop(alpha,None)

      capaciteRestante= capacite - poidsActuel
      for alphabet in newDictio :  
            if  capaciteRestante >= newDictio[alphabet][0] :
                  objetRetour.append(alphabet)

 
      return objetRetour 


def scoreCandidatsAdmissibles(objets, candidats):    
      return [(objets[alpha][1] / objets[alpha][0]) for alpha in candidats]
      

def probabilitesCandidats(objets, candidats, temperature=1):
      score = scoreCandidatsAdmissibles(objets=objets,candidats=candidats)
      softmaxScore  = softmax(score,temperatures=temperature)
      return softmaxScore

def AssemblageMethode(objets,objetsDejaSelect,poidsActuel,capaciteMaximal,temperature):
      newObjet = objetAdmissible(objets,objetDejaCible=objetsDejaSelect,poidsActuel=poidsActuel,capacite=capaciteMaximal)
      if not newObjet:
            return None
      newProbabiliteCandidat = probabilitesCandidats(objets=objets,candidats=newObjet,temperature=temperature)
      return choisir(candidats=newObjet,probabilites=newProbabiliteCandidat,u=random.random())


objets = {
    "A": [5, 12],
    "B": [3, 8],
    "C": [3, 8],
    "D": [2, 3],
    "E": [2, 3]
}

print(AssemblageMethode(
      objets=objets,
      objetsDejaSelect=["B"],
      poidsActuel=3,
      capaciteMaximal=6,
      temperature=0.2
))
      