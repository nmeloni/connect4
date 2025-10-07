# coding: utf-8
#############################################
# Jeu du Puissance 4                        #
# avec Intelligence Artificielle            #
#                                           #
# (C) Nicolas Meloni (Toulon, France)       #
#                                           #
# Version du 05/11/2013 - Licence :GPL      #
#############################################

C4_LARGEUR_CASE = 92
C4_LNG_GRILLE = 7
C4_HTR_GRILLE = 6
C4_WIDTH = C4_LARGEUR_CASE * C4_LNG_GRILLE
C4_HEIGHT = C4_LARGEUR_CASE * C4_HTR_GRILLE

from tkinter import *
from copy import deepcopy
from ai import *
from tkinter import messagebox

class BarreMenu(Menu):
    def __init__(self, boss=None):
        Menu.__init__(self)
        self.boss =boss

        # Creation du menu Jouer
        menuJouer =Menu(self, tearoff =0)
        menuJouer.add_command(label ="Nouvelle partie",
                              command =self.boss.newGame)
        menuJouer.add_command(label ="Annuler coup",
                              command =self.boss.undo)
        menuJouer.add_command(label ="Refaire coup",
                              command =self.boss.redo)
        menuJouer.add_command(label ="Quitter",
                              command =self.boss.quit)
        self.add_cascade(label ="Jouer", menu =menuJouer)

        # Creation du menu options
        menuOptions =Menu(self, tearoff =0)
        menuDifficulte =Menu(menuOptions, tearoff =0)
        menuModeJeu =Menu(menuOptions, tearoff =0)
        menuOptions.add_cascade(label ="Difficulte",
                                menu = menuDifficulte)
        menuOptions.add_cascade(label ="Mode de jeu",
                                menu = menuModeJeu)
        self.add_cascade(label ="Options", menu =menuOptions)
        # Sous menu difficulte      
        self.lvl =IntVar()
        self.lvl.set(1)
        menuDifficulte.add_radiobutton(label="facile", 
                                       command=self.boss.difficulte,
                                       variable=self.lvl, value=2)
        menuDifficulte.add_radiobutton(label="normal", 
                                       command=self.boss.difficulte,
                                       variable=self.lvl, value=4)
        menuDifficulte.add_radiobutton(label="difficile", 
                                       command=self.boss.difficulte,
                                       variable=self.lvl, value=6)
        menuDifficulte.add_radiobutton(label="hardcore", 
                                       command=self.boss.difficulte,
                                       variable=self.lvl, value=8)
        # Sous menu premier joueur
        self.modeJeu =IntVar()
        self.modeJeu.set(0)
        menuModeJeu.add_radiobutton(label="Humain vs Humain",
                                          command=self.boss.modeJeu,
                                          variable=self.modeJeu, value=0)
        menuModeJeu.add_radiobutton(label="Humain vs IA",
                                          command=self.boss.modeJeu,
                                          variable=self.modeJeu, value=1)
        menuModeJeu.add_radiobutton(label="IA vs Humain",
                                          command=self.boss.modeJeu,
                                          variable=self.modeJeu, value=2)
        # Création du menu aide
        menuAide = Menu(self, tearoff =0)
        menuAide.add_command(label ="A propos",
                             command =self.boss.apropos)
        self.add_cascade(label ="Aide", menu =menuAide)
        

class Grille(Canvas):
    def __init__(self, boss=None):
        Canvas.__init__(self, width = C4_WIDTH, height = C4_HEIGHT,
                        bg='navy')
        self.boss =boss
        self.reInit()
        self.bind("<Motion>", self.mouseMotion)
        self.bind("<ButtonRelease-1>", self.click)
        
    def reInit(self):
        self.grille =self.initGrille()
        self.jetons =self.initDessin()
        self.partie =[]
        self.difficulte = self.boss.lvl
        self.joueurs = deepcopy(self.boss.joueurs)
        self.trait = 1
        self.caseActive = None
        if "IA" in [self.joueurs[1][0],self.joueurs[2][0]]:
            self.ia()
            
    def ia(self):
        if self.trait != 0 and self.joueurs[self.trait][0] == "IA":
            ai = IA(self.grille)
            col = ai.negaMaxRoot(self.trait, self.difficulte)
            caseJouee = self.getCase(col)
            coul = self.joueurs[self.trait][1]
            lig =caseJouee[1]
            self.grille[col][lig] = self.trait
            self.dessineJeton(col,lig,coul)
            if not self.checkWinner(self.trait):
                self.trait *= -1
                self.caseActive = None
            else:
                if messagebox.askyesno("Rejouer","Voulez-vous rejouer?"):
                    self.boss.newGame()
        print("Waiting for player to play...")
        self.boss.after(2000,self.ia)

    def click(self,event):
        if self.joueurs[self.trait][0] != "humain":
            return
        col =event.x // C4_LARGEUR_CASE
        if col < 0 or col >= C4_LNG_GRILLE:
            col = None
        coul = self.joueurs[self.trait][1]
        caseJouee = self.getCase(col)
        if caseJouee != None:
            lig =caseJouee[1]
            self.grille[col][lig] = self.trait
            self.dessineJeton(col,lig,coul)
            
            if not self.checkWinner(self.trait):
                self.trait *= -1
            else:
                if messagebox.askyesno("Rejouer","Voulez-vous rejouer?"):
                    self.boss.newGame()
            newCase =self.getCase(col)
            self.caseActive = newCase
            if newCase !=None and self.joueurs[self.trait][0] == "humain":
                coul = self.joueurs[self.trait][2]
                self.dessineJeton(newCase[0], newCase[1], coul)
           
    def mouseMotion(self,event):
        if self.joueurs[self.trait][0] != "humain":
            return
        col =event.x // C4_LARGEUR_CASE
        case =self.caseActive
        if col < 0 or col >= C4_LNG_GRILLE:
            col = None
        coul = self.joueurs[self.trait][2]
        newCase = self.getCase(col)
        if newCase != case:
            if case != None:
                 self.dessineJeton(case[0], case[1], 'ivory')
            if newCase != None:
                 self.dessineJeton(newCase[0], newCase[1], coul)
            self.caseActive = newCase
        

    def getCase(self, col):
        if col ==None: 
            return None
        elif self.grille[col][C4_HTR_GRILLE-1] != 0:
            return None
        else:
            return (col, self.grille[col].index(0))

    def initGrille(self):
        return [[0]*C4_HTR_GRILLE for i in range(C4_LNG_GRILLE)]

    def initDessin(self):
        "Initialise le dessin de la grille de connect4"
        dessin =self.initGrille()
        coul, rayon = 'ivory', C4_LARGEUR_CASE//2 - 6
        for col in range(C4_LNG_GRILLE):
            x =col*C4_LARGEUR_CASE+C4_LARGEUR_CASE//2
            for lig in range(C4_HTR_GRILLE):
                y =(C4_HTR_GRILLE -lig-1)*C4_LARGEUR_CASE \
                    +C4_LARGEUR_CASE//2
                dessin[col][lig] =self.create_oval(x-rayon, y-rayon,
                                                   x+rayon, y+rayon,
                                                   fill =coul)
        return dessin

    def dessineJeton(self, col, lig, coul):
        "Dessine un Jeton aux coordonnees <col,lig> de couleur <coul>"
        self.itemconfigure(self.jetons[col][lig], fill =coul)
  
    def checkWinner(self, trait):
        "Verifie si le joueur ayant le trait a gagne"
        winner =2
        for col in range(7):
            if self.grille[col][5] == 0:
                winner =0
                break
        for col in range(7):
            for lig in range(6):
                if self.checkLineWin(col, lig, trait) or\
                   self.checkColWin(col, lig, trait) or\
                   self.checkDiagGaucheWin(col, lig, trait) or\
                   self.checkDiagDroiteWin(col, lig, trait):
                    winner =trait
        if winner in [-1,1]:
            print("Winner =", trait)
            self.trait =0
            #print(self.grille)
            return True
        elif winner ==2:
            print("Draw")
            self.trait =0
            return True
        else:
            return False

    def checkLineWin(self, col,lig, trait):
        "verifie la victoire en ligne depuis les coordonnees"\
        "<col,lig> de la gauche vers la droite"
        if col > 3 or trait != self.grille[col][lig]:
            return False
        else:
            return trait == self.grille[col+1][lig]\
                and trait == self.grille[col+2][lig]\
                and trait == self.grille[col+3][lig]

    def checkColWin(self, col,lig, trait):
        "verifie la victoire en colonne depuis les coordonnees"\
        "<col,lig> du haut vers le bas"
        if lig < 3 or trait != self.grille[col][lig]:
            return False
        else:
            return trait == self.grille[col][lig-1]\
                and trait == self.grille[col][lig-2]\
                and trait == self.grille[col][lig-3]

    def checkDiagGaucheWin(self, col,lig, trait):
        "verifie la victoire en diagonale depuis les coordonnees"\
        "<col,lig> de la gauche vers la droite"
        if lig < 3 or col > 3 or trait != self.grille[col][lig]:
            return False
        else:
            return trait == self.grille[col+1][lig-1]\
                and trait == self.grille[col+2][lig-2]\
                and trait == self.grille[col+3][lig-3]

    def checkDiagDroiteWin(self, col,lig, trait):
        "verifie la victoire endiagonale depuis les coordonnees"\
        "<col,lig> de la droite vers la gauche"
        if lig < 3 or col < 3 or trait != self.grille[col][lig]:
            return False
        else:
            return trait == self.grille[col-1][lig-1]\
                and trait == self.grille[col-2][lig-2]\
                and trait == self.grille[col-3][lig-3]
        
class Raccourcis(Menu):
    def __init__(self, boss =None):
        Menu.__init__(self)

class Connect4(Frame):
    def __init__(self):
        Frame.__init__(self)
        self.joueurs = [[0,0],["humain","red", "light coral"],
                        ["humain","yellow", "khaki"]]
        self.lvl =1
        self.menu =BarreMenu(self)
        self.master.title("Connetc 4")
        self.master.config(menu =self.menu)
        self.grille =Grille(self)
        self.grille.pack()
        self.pack()

    def newGame(self):
        self.grille.reInit()
        
    def difficulte(self):
        self.lvl =self.menu.lvl.get()
                
    def apropos(self):print("apropos")
    def modeJeu(self):
        mode =self.menu.modeJeu.get()
        if mode == 0:
            self.joueurs[1][0] = "humain"
            self.joueurs[2][0] = "humain"
        if mode == 1:
            self.joueurs[1][0] = "humain"
            self.joueurs[2][0] = "IA"
        if mode == 2:
            self.joueurs[1][0] = "IA"
            self.joueurs[2][0] = "humain"
        
    
    def undo(self):print("undo")
    def redo(self):print("redo")

    
######## Lancement du jeu ##########
if __name__ == '__main__':
    root = Connect4()
    root.mainloop()
