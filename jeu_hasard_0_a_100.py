from random import randint

print("================================")
print("       JEU DU NOMBRE MYSTÈRE")
print("================================")
print("")
print("Devinez un nombre entre 1 et 100.")
print("Vous avez 10 tentatives maximum.")
print("")

h = randint(1, 100)
tentative = 1

while tentative < 11 :
    x = int(input("Tentative " + str(tentative) + "/10 : "))
    if x == h and tentative < 10:
        print("Bravo ! Vous avez trouvé le nombre mystère !\n")
        print("Nombre de tentatives utilisées : " + str(tentative))
        break
    elif x > h and tentative < 10:
        print("C'est plus petit !\n")
    elif x < h and tentative < 10:
        print("C'est plus grand !\n")
    else :
        print("\nVous avez perdu !\nLe nombre mystère était : " + str(h) + ".")
    tentative += 1
    
