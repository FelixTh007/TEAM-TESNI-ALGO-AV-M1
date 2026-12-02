#Pour cette premiere partie, on a utiliser le LLM pour nous aider a mieux comprendre le foncionnement en illusrtant a des plusieurs 
#exemples pour nous aider a mieux comprendre et surtout les mots compliques. et de plus pour nous faire souvenir aussi certains 
#code car on a tendance toujours a melanger la facon dont on ecrit les codes alors certains langage c est different de l autre

import csv
import random
from fonction import valider,tentative,solveurBudget,tauxSucce
#Instance cours3
noms = ["A","B","C"]
w = [4,3,3]     
v = [7,5,5]      
K =6              
V =10             
V2 =11           
 
graines = [101,202,303]
nbTemtative=300
budget =50        
 

print("cours 3 (K=6,V=10)")
decision = [(1,1,0),(1,0,0),(0,1,1)]
for x in decision:
    indice=[]
    pris =[]
    poid =0
    valeur =0
    for i in range(3):
        if x[i] == 1:
            indice.append(i)
            pris.append(noms[i])
            poid = poid+w[i]
            valeur = valeur + v[i]
    ok, raison = valider(w,v,K,V,indice)
    print("x =",x,"ensemble {"+",".join(pris)+"}",
          "poid=",poid,"valeur =",valeur,"=>",ok,raison)
 
#tentative uniforme amin'ny cours3
print("\nPremier contrôle:cours3, tentative uniforme")
lignes = []
totalSucce =0
totalTentative =0
for graine in graines:
    succe =tauxSucce(w,v,K,V,graine,nbTemtative)
    taux =succe/nbTemtative
    lignes.append(["cours3",graine,nbTemtative,succe,taux])
    totalSucce = totalSucce + succe
    totalTentative = totalTentative + nbTemtative
    print("graine",graine,":",succe,"/",nbTemtative,"=",round(taux,4))
print("Total :",totalSucce, "/",totalTentative,"=",
      round(totalSucce / totalTentative, 4), "(prédiction 2/3 =", round(2 / 3, 4), ")")
 
#Solveur a budget
print("\nsolveur à budget (budget =", budget, ", graine 101)")
rng = random.Random(101)
reponse, temoin, utilise = solveurBudget(w,v,K,V,budget,rng)
print("cours3 :",reponse,"budget utilisé=",utilise,"témoin =",temoin)
 
rng = random.Random(101)
reponse,temoin,utilise = solveurBudget(w,v,K,V2,budget,rng)
print("impossible3 :",reponse,"budget utilisé=",utilise,"témoin=",temoin)
 
#impossible3 sy tentative uniforme
print("\nimpossible3 : tentative uniforme")
for graine in graines:
    succe = tauxSucce(w,v,K,V2,graine,nbTemtative)
    taux = succe/nbTemtative
    lignes.append(["impossible3", graine, nbTemtative, succe, taux])
    print("graine",graine,":",succe,"/",nbTemtative)
 
#Fichier csv
fichier = open("resultats_partie1.csv","w",newline="")
ecrire = csv.writer(fichier)
ecrire.writerow(["instance","graine","tentative","succe","taux"])
for ligne in lignes:
    ecrire.writerow(ligne)
fichier.close()

 