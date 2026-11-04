from random import randint

print("================================")
print("   PIERRE - PAPIER - CISEAUX")
print("================================\n")

jouer = "oui"

while jouer == "oui" :
    choix = ["pierre", "papier", "ciseau"]
    manche = 1
    k = randint(0, 2) # ici on tire le nombre aléatoire entre 1 et 3 pour aller chercher le choix dans le tableau plus tard
    score_j = 0
    score_ordi = 0

    while manche < 6:
        print("Manche ", manche, "/5\n")
        mon_choix = input("Votre choix : ") # ici on prend le choix de l'utilisateur que l'on va comparer apres
        print("Choix de l'ordinateur : ", choix[k],'\n')
        if mon_choix == choix[k]:
            print("Match nul!")
        elif mon_choix == "pierre" and choix[k] == "ciseau":
            print("Bravo ! Vous avez gagné cette manche.\n")
            score_j += 1
        elif mon_choix == "pierre" and choix[k] == "papier":
            print("Vous avez perdu cette manche.\n")
            score_ordi += 1
        elif mon_choix == "papier" and choix[k] == "ciseau":
            print("Vous avez perdu cette manche.\n")
            score_ordi += 1
        elif mon_choix == "papier" and choix[k] == "pierre":
            print("Bravo ! Vous avez gagné cette manche.\n")
            score_j += 1
        elif mon_choix == "ciseau" and choix[k] == "pierre":
            print("Vous avez perdu cette manche.\n")
            score_ordi += 1
        elif mon_choix == "ciseau" and choix[k] == "papier":
            print("Bravo ! Vous avez gagné cette manche.\n")
            score_j += 1
        manche += 1
        k = randint(0, 2)



    print("================================")
    print("SCORE FINAL")
    print("================================\n")

    print("Joueur : ", score_j, "point(s)")
    print("Ordinateur : ", score_ordi, "point(s)\n")

    if score_j > score_ordi:
        print("Résultat : Bravo vous avez gagné !\n")
    elif score_j < score_ordi:
        print("Résultat : Mince vous avez perdu !\n")
    else :
        print("Résultat : Match nul !\n")
    jouer = input("Rejouer ? : ")
    if jouer == "oui":
        print("\n\n===============")
        print("Nouvelle partie")
        print("===============\n\n")




