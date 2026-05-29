favorite_languages = {
'jen' : 'python',
'sarah' : 'c',
'edward': 'ruby',
'phil' : 'java',
'canton' : 'java'

}


should_take = ['kayla', 'jen', 'sarah', 'alexi', 'presley', 'canton', 'zeus']

for person in should_take:
    if person in sorted(favorite_languages):
        print(f"\nDear {person.title()}, thank you for taking the poll.")

    else:
        print(f"\nDear {person.title()}, we invite you to take the poll.")