import random

def valider(w,v,K,V,indice):
    n=len(w)
    for i in indice:
        if i < 0 or i>=n:
            return False,"indice invalide"
 
    if len(indice) != len(set(indice)):
        return False,"doublon"
 
    poid=0
    valeur=0
    for i in indice:
        poid=poid+w[i]
        valeur=valeur+v[i]
 
    if poid > K:
        return False,"trop lourd"
    if valeur < V:
        return False,"valeur trop petite"
    return True,"valide"
 
def choisir(candidats,rng):
    return rng.choice(candidats)
 
def tentative(w,v,K,V,rng):
    n=len(w)
    x=[0]*n    
    poid=0     
    valeur=0     
 
    while True:
        if valeur >= V:
            temoin=[]
            for i in range(n):
                if x[i] == 1:
                    temoin.append(i)
            ok,raison=valider(w,v,K,V,temoin)
            if ok:
                return temoin
            return None
 
        candidats=[]
        for j in range(n):
            if x[j] == 0 and w[j]+poid <= K:
                candidats.append(j)
 
        if len(candidats) == 0:
            return None

        j=choisir(candidats,rng)
        x[j]=1
        poid=poid+w[j]
        valeur=valeur+v[j]
 
def solveurBudget(w,v,K,V,budget,rng):
    for essai in range(1,budget+1):
        temoin=tentative(w,v,K,V,rng)
        if temoin is not None:
            return "OUI",temoin,essai
    return "inconu",None,budget
 
def tauxSucce(w,v,K,V,graine,nbTentative):
    rng=random.Random(graine)
    succe=0
    for essai in range(nbTentative):
        if tentative(w,v,K,V,rng) is not None:
            succe=succe+1
    return succe
 