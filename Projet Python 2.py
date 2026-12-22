"""–––––––––––––––––––––––––––––––– PROJET PYTHON 2 ––––––––––––––––––––––––––––––––"""

import random


""" Vérification des critères de sécurité """

def force(password):
    score = 0 # le score qui sera renvoyé à la fin de la fonction
    compteur = 0 # le compteur nous servivra pour compter la condition, et tant qu'elle sera > 0, on ajoute 1 au score 
    c_str = len(password)
    for k in range(c_str): # on parcourt la chaine de caractére
        if password[k].islower(): # et ensuite on vérifie la condition
            compteur += 1
    if compteur > 0: # on vérifie bien que le compteur est positif, pour incrémenter de 1 le score
        score += 1
    compteur = 0 # on reset le compteur à zéro pour les prochaines étapes
    for k in range(c_str):
        if password[k].isupper():
            compteur += 1
    if compteur > 0:
        score += 1
    compteur = 0
    for k in range(c_str):
        if password[k].isdigit():
            compteur += 1
    if compteur > 0:
        score += 1
    compteur = 0
    for k in range(c_str):
        if not password[k].isalnum():
            compteur += 1
    if compteur > 0:
        score += 1
    compteur = 0
    for k in range(c_str):
        if len(password) > 8:
            compteur += 1
    if compteur > 0:
        score += 1
    compteur = 0
    return score

# print(force("123456789"))


""" Analyse de niveau de sécurité """

def analyse(password):
    if force(password) < 3: # vérification du niveau 0 à 2
        print("The password strength is weak (Score : " +str(force(password))+ "/5 )") # ici on concatenate et transforme le return score en str pour éviter les espace inutiles
    elif force(password) < 5: # vérification du niveau 3 à 4
        print("The password strength is medium (Score : " +str(force(password))+ "/5 )")
    elif force(password) < 6: # vérification du niveau 5
        print("The password strength is strong (Score : " +str(force(password))+ "/5 )")

""" Générateur de mot de passe """

def pass_generator():
    password = ""
    group = [
        ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"],
        ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"],
        ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"],
        ["!", "?", ",", ".", "*", "$", "€", "¥", "£", "%", "=", "+", "-", "(", ")", "&", "@", "#"]
        ]
    pw_range = random.randint(9, 30)
    for k in range(pw_range):
        k = random.choice(random.choice(group)) # random.choice 2 fois ici pour pouvoir aller chercher dans la sous liste
        password += k
    return password
    


""" Interaction avec l'utilisateur """

jouer = True

while jouer:
    password = input("\nEnter a password (to stop, type 'null' or 'gen' to generate password)  : ")
    if password == "null" : # on vérifie si ll'utilisateur veut arreter
        jouer = False 
        break # on sort de la boucle et le programme s'arrete
    elif not password:
        print("No password entered. Try Again")
    elif password == "gen":
        # le f dans print nous permet d'appeler ce qui y entre les {}
        print(f"Your new password has been generated : \n{pass_generator()}")
    else :
        analyse(password)
    
    
