# Jeu d'échec en python

# vecteurs de déplacement
DIRECTION_DAME = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]
DIRECTION_ROI = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]
DIRECTION_TOUR = [(1, 0), (-1, 0), (0, 1), (0, -1)]
DIRECTION_FOU = [(1, 1), (-1, -1), (1, -1), (-1, 1)]
DIRECTION_CAVALIER = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
DIRECTION_PION_B = [(1, 0), (1, 1), (1, -1)]
DIRECTION_PION_N = [(-1, 0), (-1, 1), (-1, -1)]


pieces = {
    "R": chr(0x2654), "D": chr(0x2655), "T": chr(0x2656),
    "F": chr(0x2657), "C": chr(0x2658), "P": chr(0x2659),
    "r": chr(0x265A), "d": chr(0x265B), "t": chr(0x265C),
    "f": chr(0x265D), "c": chr(0x265E), "p": chr(0x265F),
}

def dans_echequier(ligne, col):
    return 0 <= ligne < 8 and 0 <= col < 8


def mouvement_dame(ligne, col):
    for direction in DIRECTION_DAME:
        r, c = ligne + direction[0], col + direction[1]
        while dans_echequier(r, c):


#def obstacle():
 #   if déplacement()
    
#def déplacement(ligne, col):
 #   case = input("Entrez la case sur laquelle vous voulez aller : ")
  #  return case

#def pion_b():
    # déplacement
 #   if déplacement(col) + 1 == "":
  #      y += 1


echequier = [["t","c","f","r","d","f","c","t"]
             ,["p","p","p","p","p","p","p","p"]
             ,["","","","","","","",""]
             ,["","","","","","","",""]
             ,["","","","","","","",""]
             ,["","","","","","","",""]
             ,["P","P","P","P","P","P","P","P"]
             ,["T","C","F","R","D","F","C","T"]]



a = ""
for y in range(1,9):
    a =str(y)+ " "
    for x in range(1,9):
        s = (x+y)%2
        if echequier[y-1][x-1] != "":
            a = a + echequier[y-1][x-1] + "   "
        elif s == 1:
            a = a + "⬜  "
        else:
            a = a + "⬛  "
    print(a)     