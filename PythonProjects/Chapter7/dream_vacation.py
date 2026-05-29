responses = {}

polling_active = True

while polling_active:

    name = input ("\nWhat is your name? ")

    response = input ("\nDo you care to share your dream vacation? ")

    responses[name] = response

    repeat = input("Would you like to let another person respond to the poll? (yes/no) ")

    if repeat == 'no':
        polling_active = False

print("\n---Poll Results---")

for name , response in responses.items():
    print(f"{name.title()}'s dream vacation is to go to {response.title()}. ")

