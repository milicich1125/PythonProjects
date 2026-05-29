inventory = {"apple" : 100, "orange" : 50 , "pears" : 63,}

inventory.popitem()
("pears", 63)

print(f"\n\t{inventory}")

inventory.popitem()
("orange", 50)

print(f"{inventory}")