#############################################################################################
import pygame                                                                               #
import time                                                                                 #
import math                                                                                 #
import os                                                                                   #
pygame.init()                                                                               #
current_dir=os.path.dirname(__file__)                                                       #
screen=pygame.display.set_mode((953, 593))                                                  #
clock=pygame.time.Clock()                                                                   #
                                                                                            #
#############################################################################################
#Images :                                                                            #
def load_image(nomi):                                                                #                                      
    return pygame.image.load(os.path.join(current_dir, '..', 'Images', nomi))        #
#Images du du menu                                                                   #
imenufond=load_image('menufond.png')                                                 #
iroue=load_image('roue.png')                                                         #
iaiguille=load_image('aiguille.png')                                                 #
istarter=load_image('starter.png')                                                   #
ijunior=load_image('junior.png')                                                     #
imaster=load_image('master.png')                                                     #
iexpert=load_image('expert.png')                                                     #
isouris=load_image('souris.png')                                                     #
isoursselec=load_image('sourisselec.png')                                            #
ifleche=load_image('flèches.png')                                                    #
iflechesselect=load_image('flèchesselect.png')                                       #
#Images du jeu                                                                       #
ifond=load_image('Fond.jpg')                                                         #
ifondfleche=load_image('fondfleche.png')                                             #
ireset=load_image('btnReset.png')                                                    #
felicitation=load_image('felicitation.png')                                          #
iobstacle=load_image('obstacle.png')                                                 #
ivirus=load_image('Virus.png')                                                       #
iblue2=load_image('Blue_2.png')                                                      #
iblue3=load_image('Blue_3.png')                                                      #
igreen2=load_image('Green_2.png')                                                    #
igreen3=load_image('Green_3.png')                                                    #
igreen32=load_image('Green_32.png')                                                  #
igreen33=load_image('Green_33.png')                                                  #
iorange3=load_image('Orange_3.png')                                                  #
iorange32=load_image('Orange_32.png')                                                #
iorange33=load_image('Orange_33.png')                                                #
ipink2=load_image('pink_2.png')                                                      #
iviolet3=load_image('Purple_3.png')                                                  #
iviolet32=load_image('Purple_32.png')                                                #
iyellow3=load_image('Yellow_3.png')                                                  #
                                                                                     #
#Points du plateaux :                                                                #
a1=[268,88];a3=[268,228];a5=[268,368];a7=[268,508]                                   #
b2=[338,158];b4=[338,298];b6=[338,438]                                               #
c1=[408,88];c3=[408,228];c5=[408,368];c7=[408,508]                                   #
d2=[478,158];d4=[478,298];d6=[478,438]                                               #
e1=[548,88];e3=[548,228];e5=[548,368];e7=[548,508]                                   #
f2=[618,158];f4=[618,298];f6=[618,438]                                               #
g1=[688,88];g3=[688,228];g5=[688,368];g7=[688,508]                                   #
allpoint=[[268, 88], [268, 228], [268, 368], [268, 508], [338, 158], [338, 298],     #
[338, 438], [408, 88], [408, 228], [408, 368], [408, 508], [478, 158], [478, 298],   #
[478, 438], [548, 88], [548, 228], [548, 368], [548, 508], [618, 158], [618, 298],   #
[618, 438], [688, 88], [688, 228], [688, 368]]                                       #
######################################################################################
#Classe pour les differents objets du menu:
class Menu:
    def __init__(self,image,coordonee,niveau=None):
        self.image=image
        self.coordonee=coordonee
        self.niveau=niveau
    def afficher(self):
        screen.blit(self.image,self.coordonee) 
    def get_coordonee(self):
        return self.coordonee
    def get_niveau(self):
        return self.niveau
    def get_image(self):
        return self.image

starter=Menu(istarter,[121,315],1)
junior=Menu(ijunior,[121,226],3)
expert=Menu(iexpert,[555,226],5)
master=Menu(imaster,[556,315],7)
souris=Menu(isouris,[522,459])
sourisselect=Menu(isoursselec,[522,459])
fleche=Menu(ifleche,[310,465])
flecheselect=Menu(iflechesselect,[310,465])
###################################################################################################################################################################
#Créations de la classe pour différentes mollecules du jeu:
class Mollecules:
    def __init__(self,image,deplacable,coordonee,p1,p2=None,p3=None):
        self.image=image
        self.deplacable=deplacable
        self.p1=p1
        self.p2=p2
        self.p3=p3
        self.coordonee=coordonee
        self.affiche=[coordonee[0]-p1[0],coordonee[1]-p1[1]]
        if self.p2 is not None:
                self.p2_position=[coordonee[0]+p2[0]-p1[0],coordonee[1]+p2[1]-p1[1]]
        if self.p3 is not None:
                self.p3_position=[coordonee[0]+p3[0]-p1[0],coordonee[1]+p3[1]-p1[1]]
        
    #permet d'afficher l'objet pas au coin supérieur gauche de l'image mais plutôt au centre du point p1 de la pièce
    def afficher(self):
        screen.blit(self.image,self.affiche)
    #change les coordonees de la pièces en mouvement/déplacé et donc également sont emplacement d'affichage et de l'emplacement des points de la pièces sur le plateau
    def set_coordonee(self,coordonee):
        self.coordonee=coordonee
        self.affiche=[self.coordonee[0]-self.p1[0],self.coordonee[1]-self.p1[1]]
        if self.p2 is not None:
                self.p2_position=[coordonee[0]+self.p2[0]-self.p1[0],coordonee[1]+self.p2[1]-self.p1[1]]
        if self.p3 is not None:
                self.p3_position=[coordonee[0]+self.p3[0]-self.p1[0],coordonee[1]+self.p3[1]-self.p1[1]]
    #permet de faire les déplacement en diagonales en fonction du sens qui est émis tout en verifiant si ça ne sort pas du plateau
    def deplacer(self,sens,objet,verif=False):
        if (self.coordonee[1]>88) and (self.p2 is None or self.p2_position[1]>88) and (self.p3 is None or self.p3_position[1]>88) :             #Verifie la ligne haute du plateau
            if (sens=="hd" and verif==False) or (sens=="bg" and verif==True):
                if (self.coordonee[0]<687) and (self.p2 is None or self.p2_position[0]<687) and (self.p3 is None or self.p3_position[0]<687) :   #Verifie la ligne droite du plateau
                    self.set_coordonee([self.coordonee[0]+14,self.coordonee[1]-14])
            elif (sens=="hg" and verif==False) or (sens=="bd" and verif==True):
                if (self.coordonee[0]>268) and (self.p2 is None or self.p2_position[0]>268) and (self.p3 is None or self.p3_position[0]>268):    #Verifie la ligne gauche du plateau
                    self.set_coordonee([self.coordonee[0]-14,self.coordonee[1]-14])
        
        if (self.coordonee[1]<508) and (self.p2 is None or self.p2_position[1]<508) and (self.p3 is None or self.p3_position[1]<508):            #Verifie la ligne basse du plateau
            if (sens=="bd" and verif==False) or (sens=="hg" and verif==True):
                if (self.coordonee[0]<687) and (self.p2 is None or self.p2_position[0]<687) and (self.p3 is None or self.p3_position[0]<687):    #Verifie la ligne droite du plateau
                    self.set_coordonee([self.coordonee[0]+14,self.coordonee[1]+14])
            elif (sens=="bg" and verif==False) or (sens=="hd" and verif==True):
                    if(self.coordonee[0]>268) and (self.p2 is None or self.p2_position[0]>268) and (self.p3 is None or self.p3_position[0]>268): #Verifie la ligne gauche du plateau
                        self.set_coordonee([self.coordonee[0]-14,self.coordonee[1]+14])
        collision(objet,sens)
    def get_image(self):
        return self.image 
    def get_deplacable(self):
        return self.deplacable                                                                                                  #Verifie les collisions avec le reste des pièces
    def get_coordonee(self):
        return self.coordonee
    def get_p1(self):
        return self.p1
    def get_p2(self):
        return self.p2
    def get_p3(self):
        return self.p3
    def get_p2_position(self):
        return self.p2_position
    def get_p3_position(self):
        if self.p3 is not None :
            return self.p3_position
        
#Création des différentes pièces/objet avec ses différentes carractéristiques nécessaires
obstacle1=Mollecules(iobstacle,False,e5,[50,50])
obstacle2=Mollecules(iobstacle,False,f4,[50,50])
virus=Mollecules(ivirus,True,c3,[50,50],[120,120])
blue2=Mollecules(iblue2,True,b2,[120,50],[50,120])
blue3=Mollecules(iblue3,True,g3,[50,50],[50,190],[50,330])
green2=Mollecules(igreen2,True,b2,[50,50],[190,50])
green3=Mollecules(igreen3,True,d2,[50,50],[50,190],[120,260])
green32=Mollecules(igreen32,True,d2,[120,50],[120,190],[50,260])
green33=Mollecules(igreen33,True,d2,[50,120],[190,120],[260,50])
orange3=Mollecules(iorange3,True,d2,[50,120],[120,50],[190,120])
orange32=Mollecules(iorange32,True,d2,[120,50],[50,120],[120,190])
orange33=Mollecules(iorange33,True,b4,[50,50],[120,120],[190,50])
pink2=Mollecules(ipink2,True,e5,[50,50],[50,190])
violet3=Mollecules(iviolet3,True,b2,[50,50],[190,50],[190,190])
violet32=Mollecules(iviolet32,True,b2,[50,50],[190,50],[50,190])
yellow3=Mollecules(iyellow3,True,d4,[120,50],[50,120],[50,260])

###################################################################################################################################################################
#Trouver le point le plus proche des coordonées données
def pointproche(coord_actuelle):
    min_distance=float('inf')
    meilleur_point=None
    for point in allpoint:
        distance=((point[0]-coord_actuelle[0])**2+(point[1]-coord_actuelle[1])**2)**0.5
        if distance<min_distance:
            min_distance=distance
            meilleur_point=point
    return meilleur_point

#Verifie si il y a des collision entres les points de chaques pièces (on calcule si la distance entre les points est supérieure à 98 car sinon elles se touchent)
def collision(objet, sens):
    for autre in pieces:
        if autre == objet:
            continue
        # Liste des centres de l'autre objet
        centres_autre = [autre.get_coordonee()]
        if autre.get_p2() is not None:  
            centres_autre.append(autre.get_p2_position())
        if autre.get_p3() is not None:
            centres_autre.append(autre.get_p3_position())
        # Liste des centres de l'objet en mouvement
        centres_objet = [objet.get_coordonee()]
        if objet.get_p2() is not None:
            centres_objet.append(objet.get_p2_position())
        if objet.get_p3() is not None:
            centres_objet.append(objet.get_p3_position())
        # Vérifier la distance entre chaque centre de l'objet et ceux de l'autre objet
        for centre_objet in centres_objet:
            for centre_autre in centres_autre:
                distance = math.sqrt((centre_objet[0] - centre_autre[0])**2 + (centre_objet[1] - centre_autre[1])**2)
                # Collision si la distance entre les centres est inférieure ou égale à 130 (collision entre objet)
                if distance <= 98:
                    objet.deplacer(sens, objselectione, True)

###################################################################################################################
# Initialisation du menu du jeu
elements=[starter,junior,expert,master]
elements2=[fleche,flecheselect,souris,sourisselect]
Mode="souris"
Niveau=9
running=True
#lancement du menu
while running:
    clock.tick(60)
    screen.blit(imenufond, (0, 0))
    for element in elements:
        element.afficher()
    if Mode=="souris":
        sourisselect.afficher()
        fleche.afficher()
    elif Mode=="fleche":
        souris.afficher()
        flecheselect.afficher()
    screen.blit(iroue, (319, 140))
    screen.blit(iaiguille, (346, 260))
    
    #condition pour que l'on ferme la fenetre de jeu/arrête le programme 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False  
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                running=False
        
        #Verifie la selection de la façon de jouer et la première verification du niveau selectionné 
        elif event.type==pygame.MOUSEBUTTONDOWN:
            mouse_start_pos=event.pos
            #selection n°1 du niveau
            for element in elements:
                contour=element.image.get_rect(topleft=element.get_coordonee()) 
                if contour.collidepoint(mouse_start_pos):
                    selectdown=element
            #selection de la façon de jouer
            for element2 in elements2:
                contour=element2.get_image().get_rect(topleft=element2.get_coordonee())
                if contour.collidepoint(mouse_start_pos):
                    if (element2==souris) or (element2==sourisselect):
                        Mode="souris"
                    if (element2==fleche) or (element2==flecheselect):
                        Mode="fleche"
        #verifie si la selection du mode de jeu est toujour bonne quand on lache la souris ou si on a changé d'avis:
        elif event.type == pygame.MOUSEBUTTONUP:
            mouse_start_pos = event.pos
            for element in elements:
                contour=element.image.get_rect(topleft=element.get_coordonee())   
                if contour.collidepoint(mouse_start_pos):
                    if selectdown==element:
                        Niveau=element.get_niveau()
                        running=False
    
    pygame.display.flip()
                    
###################################################################################################################
#Initialisation du jeu
if Mode=="fleche":
    objselectione = virus
if Mode=="souris":
    objselectione=None
SensInitial=None
running = True
pieces=[]
c=0
#lancement du jeu
while running:
    clock.tick(60)
    if Mode=="souris":
        screen.blit(ifond, (0, 0))
    if Mode=="fleche":
        screen.blit(ifondfleche, (0, 0))
    screen.blit(ireset, (822, 25))
    for piece in pieces:
        piece.afficher()

    #condition pour que l'on ferme la fenetre de jeu/arrête le programme 
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            running=False  
        elif event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE:
                running=False

            # Vérification de la sélection d'objet via le pavé numérique donc tel chiffre correspond a tel pièce (flèches)
            elif Mode=="fleche":
                for S in pieces:
                        if event.key in (pygame.K_0, pygame.K_KP0):
                            if S==virus:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=virus
                        elif event.key in (pygame.K_1, pygame.K_KP1):
                            if S==blue2:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=blue2
                        elif event.key in (pygame.K_2, pygame.K_KP2):
                            if S==blue3:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=blue3
                        elif event.key in (pygame.K_3, pygame.K_KP3):
                            if S==green2:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=green2
                        elif event.key in (pygame.K_4, pygame.K_KP4):
                            if S==green3 or S==green32 or S==green33:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=S
                        elif event.key in (pygame.K_5, pygame.K_KP5):
                            if S==pink2:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=pink2
                        elif event.key in (pygame.K_6, pygame.K_KP6):
                            if S==yellow3:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=yellow3
                        elif event.key in (pygame.K_7, pygame.K_KP7):
                            if S==orange3 or S==orange32 or S==orange33:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=S
                        elif event.key in (pygame.K_8, pygame.K_KP8):
                            if S==violet3 or S==violet32:
                                objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
                                objselectione=S
                        elif event.key in (pygame.K_9, pygame.K_KP9):
                            c=0
                
                #Détection du sens dans lequel la pièce doit se déplacer selon les flèches pressées (avec les flèches)
                if (objselectione is not None):
                    keys=pygame.key.get_pressed()
                    if objselectione.get_coordonee() in allpoint :
                        SensInitial=None
                    if keys[pygame.K_UP]:
                        if keys[pygame.K_RIGHT]:
                            if SensInitial==None:
                                SensInitial="hd"
                            if (SensInitial=="hd") or (SensInitial=="bg"):
                                objselectione.deplacer("hd",objselectione)
                        if keys[pygame.K_LEFT]:
                            if (SensInitial==None):
                                SensInitial="hg"
                            if SensInitial=="hg" or SensInitial=="bd":
                                objselectione.deplacer("hg",objselectione)
                    if keys[pygame.K_DOWN]:
                        if keys[pygame.K_LEFT]:
                            if (SensInitial==None):
                                SensInitial="bg"
                            if SensInitial=="hd" or SensInitial=="bg":
                                objselectione.deplacer("bg",objselectione)
                        if keys[pygame.K_RIGHT]:
                            if (SensInitial==None):
                                SensInitial="bd"
                            if SensInitial=="hg" or SensInitial=="bd":
                                objselectione.deplacer("bd",objselectione)

        #Vérification de la sélections d'objet via les différents points qui le compose (Souris)
        elif (event.type==pygame.MOUSEBUTTONDOWN) and Mode=="souris":
            mouse_start_pos=event.pos
            if ireset.get_rect(topleft=(822,25)).collidepoint(mouse_start_pos):
                    c=0
            for piece in pieces:
                    # Vérifie si le clic est dans un rayon de 50 pixels autour de p1
                    if math.dist(mouse_start_pos,piece.get_coordonee())<=50:
                        objselectione=piece
                    # Vérifie si le clic est dans un rayon de 50 pixels autour de p2 (si p2 existe)
                    if piece.get_p2() is not None:
                        if math.dist(mouse_start_pos,piece.get_p2_position())<=50:
                            objselectione=piece
                            pygame.mouse.set_pos(piece.get_coordonee())
                    # Vérifie si le clic est dans un rayon de 50 pixels autour de p3 (si p3 existe)
                    if piece.get_p3() is not None:
                        if math.dist(mouse_start_pos,piece.get_p3_position())<=50:
                            objselectione=piece
                            pygame.mouse.set_pos(piece.get_coordonee())       
        
        #Le lacher de la pièce où l'on reinitialise toutes les stat de mouvement (pièce selectionées, le sens dans lequel elle se déplaçais) et positionne la pièce au point le plus proche(souris)
        elif event.type==pygame.MOUSEBUTTONUP and objselectione!=None and Mode=="souris":
            SensInitial=None
            objselectione.set_coordonee(pointproche(objselectione.get_coordonee()))
            objselectione=None  

        #La détection du sens dans lequel la pièce selectionée doit se déplacer (souris)
        elif event.type==pygame.MOUSEMOTION and objselectione!=None and Mode=="souris" and objselectione.get_deplacable()==(True):         
            if objselectione.get_coordonee() in allpoint :
                SensInitial=None
            # si on monte
            if (event.pos[1]<objselectione.get_coordonee()[1]):
                #si on va a droite
                if (event.pos[0]>objselectione.get_coordonee()[0]) :
                    if SensInitial==None:
                            SensInitial="hd"
                    if (SensInitial=="hd") or (SensInitial=="bg"):
                        objselectione.deplacer("hd",objselectione)
                #si on va a gauche      
                if (event.pos[0]<objselectione.get_coordonee()[0]) :
                    if (SensInitial==None):
                            SensInitial="hg"
                    if SensInitial=="hg" or SensInitial=="bd":
                        objselectione.deplacer("hg",objselectione)            
            # si on descend            
            if (event.pos[1]>objselectione.get_coordonee()[1]):
                #si on va a droite
                if (event.pos[0]>objselectione.get_coordonee()[0]):
                    if (SensInitial==None):
                            SensInitial="bd"
                    if SensInitial=="hg" or SensInitial=="bd":
                        objselectione.deplacer("bd",objselectione)                        
                #si on va a gauche        
                if (event.pos[0]<objselectione.get_coordonee()[0]):
                    if (SensInitial==None):
                            SensInitial="bg"
                    if SensInitial=="hd" or SensInitial=="bg":
                        objselectione.deplacer("bg",objselectione)
##########################################################################################################################################################
#Gestion des niveaux :

    if virus.get_coordonee()==a1:
        screen.blit(felicitation, (172, 165))
        pygame.display.flip()
        time.sleep(1.3)
        Niveau += 1
        c=0
        if Mode=="fleche":
            objselectione = virus
        if Mode=="souris":
            objselectione=None
    
    if Niveau==1 and c==0: #ok
        virus.set_coordonee(c3)
        violet32.set_coordonee(b2)
        pieces=[virus,violet32,obstacle1]
        c=1
    elif Niveau==2 and c==0:#ok
        virus.set_coordonee(f4)
        green3.set_coordonee(d2)
        obstacle1.set_coordonee(e3)
        obstacle2.set_coordonee(b6)
        pieces=[virus,green3,obstacle1,obstacle2]
        c=1
    elif Niveau==3 and c==0:#ok
        virus.set_coordonee(f2)
        blue2.set_coordonee(b2)
        obstacle1.set_coordonee(d2)
        obstacle2.set_coordonee(d4)
        pieces=[virus,blue2,obstacle1,obstacle2]
        c=1
    elif Niveau==4 and c==0: #ok
        virus.set_coordonee(a5)
        blue2.set_coordonee(f6)
        pink2.set_coordonee(e3)
        obstacle1.set_coordonee(b4)
        obstacle2.set_coordonee(d4)
        pieces=[virus,blue2,pink2,obstacle1,obstacle2]
        c=1
    elif Niveau==5 and c==0: #ok
        virus.set_coordonee(e1)
        blue2.set_coordonee(f4)
        orange32.set_coordonee(b2)
        obstacle1.set_coordonee(d2)
        obstacle2.set_coordonee(b6)
        pieces=[virus,blue2,orange32,obstacle1,obstacle2]
        c=1
    elif Niveau==6 and c==0: #ok
        virus.set_coordonee(f2)
        violet3.set_coordonee(b2)
        blue2.set_coordonee(g5)
        green33.set_coordonee(c5)
        obstacle1.set_coordonee(e7)
        obstacle2.set_coordonee(c7)
        pieces=[virus,violet3,blue2,green33,obstacle1,obstacle2]
        c=1
    elif Niveau==7 and c==0: #ok
        virus.set_coordonee(d6)
        violet3.set_coordonee(a3)
        obstacle1.set_coordonee(a5)
        obstacle2.set_coordonee(g3)
        green2.set_coordonee(e1)
        green32.set_coordonee(f2)
        pieces=[virus,violet3,green32,green2,obstacle1,obstacle2]
        c=1
    elif Niveau==8 and c==0: #ok
        virus.set_coordonee(d6)
        pink2.set_coordonee(a1)
        blue2.set_coordonee(g3)
        violet32.set_coordonee(c1)
        orange33.set_coordonee(e5)
        green33.set_coordonee(b4)
        pieces=[virus,blue2,pink2,violet32,orange33,green33]
        c=1
    elif Niveau == 9:
        running=False
#############################################
    pygame.display.flip()                   #
pygame.quit()                               #
#############################################