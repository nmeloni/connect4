# coding: utf-8
COEF_POSITION = 0.1
COEF_1 = 0.1
COEF_2 = 1.0
COEF_3 = 5.0
COEF_DIRECT_THREAT = 5.0
COEF_ODD_THREAT = 10.0
COEF_EVEN_THREAT = 8.0
COEF_DOUBLE_THREAT = 7.0
COEF_EMPTY_THREAT = 0.0
COEF_DOUBLE_DIRECT_THREAT = 50.0
lcoef = [0, COEF_1, COEF_2, COEF_3]

def evalPos(grille, trait):
    grilleVal = [[0]*6 for i in range(0,7)]
    positionJ1, positionJ2 = 0.0, 0.0
    evalThreatJ1, evalThreatJ2 = 0.0, 0.0
    threatListJ1, threatListJ2 =[],[]
    for lig in range(0,6):
        for col in range(0,7):
            grilleVal[col][lig]=[0,0]
            v1 = grilleVal[col][lig][0] = evalCase(grille,col,lig,1)
            v2 = grilleVal[col][lig][1] = evalCase(grille,col,lig,-1)
            positionJ1 += v1 * lcoef[v1]
            positionJ2 += v2 * lcoef[v2]
            if v1 == 3: threatListJ1.append([col,lig])
            if v2 == 3: threatListJ2.append([col,lig])
    for jeton in threatListJ1:
        col, lig = jeton[0], jeton[1]
        if lig != 0:
            if grille[col][lig -1] != 0:
            #Si la case du dessous n'est pas vide
            #victoire instantané ou menace directe
                if trait == 1:
                    return float("inf")
                else:
                    grilleVal[col][lig][0] = 4
            else:
                if lig % 2 == 0:
                    grilleVal[col][lig][0] = 5
                else:
                    grilleVal[col][lig][0] = 6
    for jeton in threatListJ2:
        col, lig = jeton[0], jeton[1]
        if lig != 0:
            if grille[col][lig -1] != 0:
            #Si la case du dessous n'est pas vide
            #victoire instantané ou menace directe
                if trait == -1:
                    return float("-inf")
                else:
                    grilleVal[col][lig][1] = 4
            else:
                if lig % 2 == 0:
                    grilleVal[col][lig][1] = 5
                else:
                    grilleVal[col][lig][1] = 6
    directThreatsJ1, directThreatsJ2 = 0,0                
    for jeton in threatListJ1:
        col, lig = jeton[0], jeton[1]
        if grilleVal[col][lig][0] == 4:
            directThreatsJ1 += 1
        elif grilleVal[col][lig][0] == 5:
            t2 = findAdvThreat(grilleVal, col, lig, 1)
            if t2 not in [4,6]:
                if grilleVal[col][lig-1][0] >= 3:
                    evalThreatJ1 += COEF_DOUBLE_THREAT
                else:
                    evalThreatJ1 += COEF_ODD_THREAT
            else:
                evalThreatJ1 += COEF_EMPTY_THREAT
        if directThreatsJ1 >= 2:
            evalThreatJ1 += COEF_DOUBLE_DIRECT_THREAT
    for jeton in threatListJ2:
        col, lig = jeton[0], jeton[1]
        if grilleVal[col][lig][1] == 4:
            directThreatsJ2 += 1
        elif grilleVal[col][lig][1] == 6:
            t1 = findAdvThreat(grilleVal, col, lig, 0)
            if t1 not in [4,5]:
                if grilleVal[col][lig-1][1] >= 3:
                    evalThreatJ2 += COEF_DOUBLE_THREAT
                else:
                    evalThreatJ2 += COEF_EVEN_THREAT
            else:
                evalThreatJ2 += COEF_EMPTY_THREAT
        if directThreatsJ2 >= 2:
            evalThreatJ2 += COEF_DOUBLE_DIRECT_THREAT
    return (positionJ1-positionJ2)*COEF_POSITION + (evalThreatJ1-evalThreatJ2)


def findAdvThreat(grilleVal, col, lig, adv):
    while lig - 1 >= 0:
        lig -= 1
        if grilleVal[col][lig][adv] != 0:
            return grilleVal[col][lig][adv]
    return 0
#
# evalCase():
# ----------
#
# On mesure si la case appartient a un ensemble
# de case de longueur au moins 4 et on compte 
# le nombre de case pleine 
def evalCase(grille, col, lig, trait):
    case = grille[col][lig]
    if case !=0:
        return 0
    ligmax, dmmax, ddmax = 0, 0, 0
    connect, connectm, connectd = 0, 0, 0
    connectlig, connectdiagm, connectdiagd = 0, 0, 0
    cmax = min( col + 4, 7 )
    c, lm, ld =col - 3, lig - 3, lig + 3
    while c < 0: 
        c, lm, ld = c+1, lm+1, ld-1
    while c<cmax:
        #on evalue les lignes
        if grille[c][lig] == trait:
            connect += 1
            connectlig += 1
        elif grille[c][lig] == 0:
            connect += 1
        else:
            connect, connectlig = 0 ,0
        if connect == 4:
            connect = 3
            if connectlig > ligmax:
                ligmax = connectlig
            connectlig -= abs(grille[c-3][lig])
        #On evalue les diags montantes
        if (lm < 6) and (lm >= 0):
            if grille[c][lm] == trait:
                connectm += 1
                connectdiagm +=1
            elif grille[c][lm] == 0:
                connectm += 1
            else:
                connectm, connectdiagm = 0, 0
            if connectm == 4:
                connectm = 3
                if connectdiagm > dmmax:
                    dmmax = connectdiagm
                connectdiagm -= abs(grille[c-3][lm-3])
        #On evalue les diags descendantes
        if (ld < 6) and (ld >= 0):
            if grille[c][ld] == trait:
                connectd += 1
                connectdiagd +=1
            elif grille[c][ld] == 0:
                connectd += 1
            else:
                connectd, connectdiagd = 0, 0
            if connectd == 4:
                connectd = 3
                if connectdiagd > ddmax:
                    ddmax = connectdiagd
                connectdiagd -= abs(grille[c-3][lm-3])
        c += 1
        lm += 1
        ld -=1    

    return max(ligmax, dmmax, ddmax)
   


######## test #############
if __name__ == "__main__":
    grilleVide =[[0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0],
                 [0, 0, 0, 0, 0, 0]]
     
    # Trait au joueur, meilleur coup 
    grilleTest1 =[[0, 0, 0, 0, 0, 0],
                  [0, 0, 0, 0, 0, 0],
                  [1, -1, 1, 0, 0, 0],
                  [1, -1, 1, 1, 1, -1],
                  [-1, -1, 0, 0, 0, 0],
                  [0, 0, 0, 0, 0, 0],
                  [-1, 0, 0, 0, 0, 0]]

    # Trait au joueur, ia gagne en 8 coups
    grilleTest2 =[[-1, -1, -1, 1, -1, 0],
                 [0, 0, 0, 0, 0, 0],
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
    #print([evalCase(grilleTest1,1,i,-1) for i in range(0,6)])
    print( evalPos(grilleTest3, -1) )
    
