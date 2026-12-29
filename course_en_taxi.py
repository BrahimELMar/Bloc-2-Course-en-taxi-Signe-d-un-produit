''' example 
Prix au compteur : 10
Heure (0 à 23) : 20
À payer : 15.00 DH '''

price = float(input("Prix au compteur : "))
hours = int(input("Heure (0 à 23) : "))

if price < 0:
    print(f"Erreure : Le prix est négatif {price}")
elif hours <= 23 or hours >= 0:
    if hours >= 20 or hours <= 5:
        price *= 1.5
    print(f"À payer : {price:.2f} DH")
else:
    print(f"Erreure : L'heure de 0 à 23 et non {hours}")