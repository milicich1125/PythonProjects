profile_01 = {
            
            'first_name': 'danny', 
            'last_name': 'perez', 
            'age': 26, 
            'city':'everman'
              
              }

profile_02 = {
    
            'first_name' : 'jenna',
            'last_name' : 'ortega',
            'age' : 45,
            'city' : 'detroit'

}

profile_03 = {
    
          'first_name' : 'leopold',
          'last_name' : 'humes',
          'age' : 34,
          'city' : 'miami',
}

people = [profile_01, profile_02, profile_03]

for person_info in people:
    
    full_name = person_info['first_name'] + " " + person_info['last_name']
    
    print(f"\nFull name : {full_name.title()}")

    age = person_info['age']

    print(f"\nAge: {age}")

    city = person_info['city']

    print(f"\nLocation: {city.title()}")


