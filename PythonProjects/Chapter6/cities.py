cities = {

 'dallas':{
    'country' : 'United States',
    'population' : 1.3,
    'fact' : 'has a posty themed canes',
 },

'houston': {
    'country' : 'United States',
    'population' : 2.4,
    'fact' : 'home to the Astros',
},

'austin': {
    'country' : 'United States',
    'population' : 1,
    'fact' : 'is the capital of Texas.',

},
}

for city, details in cities.items():
    print(f"{city.title()} is in the {details['country']}, has a population of {details['population']} million.")

    print(f"Fact about {city.title()} : {details['fact']}\n")
          
