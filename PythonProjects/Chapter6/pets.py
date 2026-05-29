pet_0 = {'animal' : 'dog','owner' : 'pamela'}

pet_1 = {'animal' : 'parrot','owner' : 'ashley'}

pet_2 = {'animal' : 'plattapus','owner' : 'david'}

pets = [pet_0,pet_1,pet_2]

for pet in pets:
    print(f"The animal is a {pet['animal']}. The owner is {pet['owner'].title()}.")

