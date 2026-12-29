num_1 = int(input("Premier nombre : "))
num_2 = int(input("Deuxième nombre : "))

if num_1 == 0 or num_2 == 0:
    print("Produit nul")
elif (num_1 < 0) == (num_2 < 0):
    print("Produit positif")
else:
    print("Produit négatif")