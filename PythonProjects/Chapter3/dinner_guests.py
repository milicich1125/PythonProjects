guests = ['john von neumann', 'robert oppeinheimer', 'nat king cole']

guests[2] = 'woody allen'

no_show = 'nat king cole'

guests.insert(0, 'billy joel')
guests.insert(2, 'nelson mandela')
guests.append('billy idol')

del guests[3]
del guests[4]
del guests [-2]

excluded_guests = [guests.pop(0),guests.pop(1),  guests.pop(-1)]


for guest in excluded_guests:
    print(f"Sorry {guest.title()}, I cannot have you over for dinner tonight.")


for guest in guests:
    print(f"\nDear {guest.title()}, you are invited to have dinner at my humble abode tonight.")




print(f"\n\tUnfortunately {no_show.title()} cannot make it tonight.")

print("\nGood news everyone, I have found a bigger dinner table.")

print("Update: I can only invite two people after all. Sorry.")

print(guests)