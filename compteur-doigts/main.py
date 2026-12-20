import cv2
from cv2 import *
import random
import time
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

def LeveRouPlieR(etat) : # 1 ouvert et 0 fermé
    if etat ==  [1, 1 , 0, 0, 0] :
        return "ciseau" # ciseau
    if etat == [1, 1, 1, 1, 1] :
        return "feuille" # feuille
    if etat == [0, 0, 0, 0, 0] :
        return "pierre" # pierre
    return "illisible" # mauvaise main

base_options = python.BaseOptions(model_asset_path = "hand_landmarker.task")
options = vision.HandLandmarkerOptions(
    base_options = base_options,
    running_mode = vision.RunningMode.VIDEO,
    num_hands=1
)
start_time = time.monotonic()

cam = cv2.VideoCapture(0)
bouts = [8, 12, 16, 20]
bases = [6, 10, 14, 18]

etat_jeu = "attente"   # Valeurs possibles : "attente", "decompte", "resultat"
debut_manche = 0
choix_joueur = ""
choix_pc = ""
resultat_manche = ""
var = ""


with vision.HandLandmarker.create_from_options(options) as landmarker:
    while True : 
        
        ret, frame = cam.read()
        if not ret:
            print("Erreur de video")
        else:
            frame = cv2.flip(frame,1) # effet miroir à la vidéo
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
            image_mp = mp.Image(image_format = mp.ImageFormat.SRGB, data = frame_rgb)
            timestamps_ms = int((time.monotonic() - start_time) * 1000)
            resultat = landmarker.detect_for_video(image_mp, timestamps_ms) # résultat de l'analyse 
            
            var = "illisible"
            
            #dessine un point
            if resultat.hand_landmarks :
                compteur = 0
                main = resultat.hand_landmarks[0]
                hauteur,largeur, _ = frame.shape
                etat = [0, 0, 0, 0, 0] # 1 ouvert et 0 fermé | index , majeur , ... , pouce

                for i in range(4): # pour tous les doigts sauf le pouce car le puce depend pas de l'axe y pour savoir si il est levé
                    bout = main[bouts[i]]
                    base = main[bases[i]]

                    if bout.y < base.y:
                        compteur += 1
                        etat[i] = 1

                    
                    x = int(bout.x * largeur)
                    y = int(bout.y * hauteur)
                    cv2.circle(frame, (x, y), 8, (0, 0, 255), -1)
                    
                #Pour le pouce
                # Récupère "Right" ou "Left" pour la première main détectée
                cote_main = resultat.handedness[0][0].category_name

                pouce_bout = main[4]
                pouce_base = main[3]

                if cote_main == "Right":
                    if pouce_bout.x > pouce_base.x:
                        compteur += 1
                        etat[4] = 1
                else:  # "Left"
                    if pouce_bout.x < pouce_base.x:
                        compteur += 1
                        etat[4] = 1

                
                x_p = int(pouce_bout.x * largeur)
                y_p = int(pouce_bout.y * hauteur)
                cv2.circle(frame, (x_p, y_p), 8, (0, 0, 255), -1)

                cv2.putText(frame, f"Doigts : {compteur}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 0, 0), 2)
                
                attaque = "RAS"
                var = LeveRouPlieR(etat)
                if var == "ciseau" :
                    attaque = "Ciseau"
                if var == "feuille" : 
                    attaque = "Feuille"  
                if var == "pierre" :
                    attaque = "Pierre"
                if var == "illisible" :
                    attaque = "Illisible"
                
                cv2.putText(frame, f"Main : " + attaque, (200, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (100, 0, 0), 2)
            
            if etat_jeu == "attente":
                cv2.putText(frame, "ESPACE pour jouer", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

            elif etat_jeu == "decompte":
                ecoule = time.monotonic() - debut_manche
                restant = 3 - int(ecoule)

                if restant > 0:
                    cv2.putText(frame, str(restant), (300, 240), cv2.FONT_HERSHEY_SIMPLEX, 4, (0, 255, 255), 5)
                else:
                    choix_joueur = var
                    choix_pc = random.choice(["pierre", "feuille", "ciseau"])

                    if choix_joueur == "illisible":
                        resultat_manche = "Geste illisible, rejoue"
                    elif choix_joueur == choix_pc:
                        resultat_manche = "Egalite"
                    elif (
                        (choix_joueur == "pierre" and choix_pc == "ciseau") or
                        (choix_joueur == "feuille" and choix_pc == "pierre") or
                        (choix_joueur == "ciseau" and choix_pc == "feuille")
                    ):
                        resultat_manche = "Tu as gagne"
                    else:
                        resultat_manche = "Tu as perdu"

                    etat_jeu = "resultat"

            elif etat_jeu == "resultat":
                cv2.putText(frame, f"Toi : {choix_joueur} | PC : {choix_pc}", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                cv2.putText(frame, resultat_manche, (10, 130), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
                cv2.putText(frame, "ESPACE pour rejouer", (10, 170), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
            
            cv2.imshow("Image", frame)  
               
            touche = cv2.waitKey(1) & 0xFF
            if touche == ord("q"): # 'q' pour quitter
               break
            elif touche == ord(" ") and etat_jeu != "decompte": # 'espace' pour lancer une partie
                etat_jeu = "decompte"
                debut_manche = time.monotonic()
                
 
cam.release()
cv2.destroyAllWindows()