kid_names  = ['dyson', 'jacob', 'yasser', 'manuel', 'benny', 'jewls', 'rex', 'eli', 'aydan']

print("The first three items in the list are:\n")

for name in kid_names [:3]:
    print(name.title())

print("\nThe middle three items in this list are:\n")

for name in kid_names [3:6]:
    print(name.title())

print("\nThe last three names in this list are:\n")
for name in kid_names [-3:]:
    print(name.title())    