#print(f"Distance :  {distance:.2f} KM")
article = input("Article :")
prix = float(input("Prix :"))
quantite = int(input("Quantité :"))
remise = float (input("Remise en %:"))

print(quantite, " X" ,article )
total_brut = prix * quantite
Remise = total_brut * 10/ 100
total = print(f"Total :  {(quantite *  prix):.2f} ",  "DH")
total_final = total_brut - Remise


print("Remise :", Remise,  "DH")
print("A payer :", total_final , "DH")

