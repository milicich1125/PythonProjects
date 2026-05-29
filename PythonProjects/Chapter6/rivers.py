rivers = {'nile' : 'egypt', 'amazon' : 'brazil', 'niagara' : 'south africa',}

for river, country in rivers.items():
    print(f"\nThe {river.title()} river runs through the country of {country.title()}.")

for river in rivers.keys():
   
    print(f"\n{river.title()}")

for country in rivers.values():
    print(f"\n{country.title()}")        