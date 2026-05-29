responses = {}

polling_active = True


while polling_active:
    name = input("\nWhat is your name? ")

    response = input("\nWhich mountain would you like to climb someday? ")

    responses[name] = response

    repeat = input("Would you like to let someone else answer the poll? (yes/no) ")

    if repeat == 'no':
        polling_active = False

print("\n---Poll results---")

for name, response in responses.items():
    print(f"{name.title()} would like to climb Mount {response.title()}. ")