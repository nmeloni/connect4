# coding: utf-8
from evalpos import *

class IA():
    "L'intelligence artificielle du puissance 4"
    def __init__(self, grille, boss =None):
        self.boss =boss
        self.grille =grille

    def negaMaxRoot(self, trait, depth):
        "La fonction d'appel de l'algorithme negaMax"
        valeurMax, meilleurCoup =float("-inf"), None
        listeCoups =self.genListeCoups(trait)
        #self.debug_variante =[]
        alpha = float("-inf")
        beta = float("inf")
        for coup in listeCoups:
            lig =self.jouerCoup(coup, trait)
            #self.debug_variante.append(coup)
            if self.checkLocalWinner(coup, lig, trait):
                self.defaireCoup(coup, trait)
                #self.debug_variante.pop()
                return coup
            valeur =-self.negaMax(-trait, -beta, -alpha, depth -1)
            if valeur >= valeurMax:
                valeurMax, meilleurCoup =valeur, coup
            alpha =max(alpha, valeur)
            #print("noeud",coup,"valeur",valeur,"\nalpha :",alpha,"beta :",beta)
            if alpha > beta:# or alpha == float("inf"):
                #self.debug_variante.pop()
                self.defaireCoup(coup, trait)
                break
            #self.debug_variante.pop()
            self.defaireCoup(coup, trait)
            print(coup,":",valeur)
        return meilleurCoup

    def negaMax(self, trait, alpha, beta, depth):
        "La fonction recursive negaMax:"\
            "parcours l'arbre des coups possbiles jusqu'a la"\
            "profondeur <depth>"
        if depth == 0:
            #print(self.debug_variante)
            #self.printGrille()
            evaluation =trait * evalPos(self.grille, trait)
            return evaluation
        valeurMax =float('-inf')
        listeCoups =self.genListeCoups(trait)
        for coup in listeCoups:
            lig =self.jouerCoup(coup,trait)
            #self.debug_variante.append(coup)
            if self.checkLocalWinner(coup, lig, trait):
                self.defaireCoup(coup, trait)
                #print("win :", self.debug_variante)
                #self.debug_variante.pop()
                return float('inf')
            valeur = -self.negaMax(-trait, -beta, -alpha, depth -1)
            if valeur >= valeurMax:
                valeurMax = valeur
            alpha =max(alpha, valeur)
            #print("\nvariante",self.debug_variante,"\nvaleur",valeur,"\nalpha :" ,alpha, "beta :",beta)
            if alpha > beta:# or alpha == float("inf"):
                self.defaireCoup(coup, trait)
                #self.debug_variante.pop()
                break
            #self.debug_variante.pop()
            self.defaireCoup(coup, trait)
        return valeurMax


    #
    # Fonctions d'évaluation d'une position donnée:
    # - ordonneCoups():
    # - evalPosition():
    # - evalCase()
    # - checkLocalWinner(coup, trait):
    #

    def ordonneCoups(self, listeCoups):
        return

    def checkLocalWinner(self, col, lig, trait):
        # lig =self.grille[col].index(trait)
        # On teste la victoire en ligne
        cmin, cmax, consec = max(0, col-3), min(6,col+3), 0
        for c in range(cmin,cmax+1):
            if self.grille[c][lig]== trait:
                consec +=1
                if consec == 4:
                    return True
            else:
                consec =0
        # On teste la victoire en colonne
        l, consec = lig, 0
        while l >= 0 and self.grille[col][l] == trait:
            l -=1
            consec += 1
        if consec >= 4:
            return True
        # On teste la victoire en diagonale montante
        consec,c,l = 1, col-1, lig-1
        while c >=0 and l >= 0 and self.grille[c][l] == trait:
            c -=1
            l -=1
            consec +=1
        c, l =col+1, lig+1
        while c<7 and l <6 and self.grille[c][l] == trait:
            c +=1
            l +=1
            consec +=1
        if consec >= 4:
            return True
        # On teste la victoire en diagonale descendante
        consec,c,l = 1, col-1, lig+1
        while c >=0 and l < 6 and self.grille[c][l] == trait:
            c -=1
            l +=1
            consec +=1
        c, l =col+1, lig-1
        while c<7 and l >=0 and self.grille[c][l] == trait:
            c +=1
            l -=1
            consec +=1
        if consec >= 4:
            return True
        return False


    #
    # Fonctions de gestions des differents coups:
    # - genListeCoups( trait )
    # - jouerCoup( col, trait )
    # - defaireCoup( col, trait )
    #

    def genListeCoups(self, trait):
        "Genere la liste des coups possible pour le joueur <trait>"
        l=[col for col in range(7) if self.grille[col][5] == 0]
        return l

    def jouerCoup(self, col, trait):
        lig =self.grille[col].index(0)
        self.grille[col][lig] =trait
        return lig

    def defaireCoup(self, col, trait):
       # print(grille)
        if self.grille[col][5] == trait:
            lig =5
        else:
            lig = self.grille[col].index(0) - 1
        self.grille[col][lig] =0

    def printGrille(self):
        for l in self.grille:
            print(l)

######## Test de l'ia ##########
if __name__ == '__main__':


    grilleVide =[[0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0]]

    # Trait au joueur, meilleur coup 2
    grilleTest1 =[[0, 0, 0, 0, 0, 0],
                  [0, 0, 0, 0, 0, 0],
                  [1, -1, 1, 0, 0, 0],
                  [1, -1, 1, 1, 1, -1],
                  [-1, -1, 0, 0, 0, 0],
                  [0, 0, 0, 0, 0, 0],
                  [-1, 0, 0, 0, 0, 0]]

    # Trait au joueur, ia gagne en 8 coups
    grilleTest2 =[[-1, -1, -1, 1, -1, 1],
                 [0 , 0, 0, 0, 0, 0],
                 [1, -1, 1, 1, 1, -1],
                 [1, -1, 1, 1, 1, -1],
                 [-1, -1, 1, 1, 1, -1],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0]]


    grilleTest3 =[[0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [1, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0]]

    grilleTest4 =[[0, 0, 0, 0, 0, 0],
                 [-1, 1, -1, 1, -1, 0],
                 [-1, 1, 0, 0, 0, 0],
                 [1, -1, 1, -1, 1, 0],
                 [1, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [-1, 1, 0, 0, 0, 0]]
    ai =IA(grilleTest4)
    print(ai.negaMaxRoot( -1, 6))

#
#|       X
#|       O
#|       O
#|     O O
#|     X X X
#|     O O X   X
#  - - - - - - -



#
#|
#|
#|
#| 0   0     0
#| X   X     X
#| 0   0 X 0 0 X
#  - - - - - - -
