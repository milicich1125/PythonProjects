def build_person(first_name, last_name, age = '', profession = ''):
    """Return a dictionary of information about a person."""

    person = {'first': first_name, 'last': last_name}

    if age:
        person['age'] = age

    if profession:
        person['profession'] = profession    

    return person

musician = build_person('jimi', 'hendrix', age=27, profession = 'doctor')
print(musician)

