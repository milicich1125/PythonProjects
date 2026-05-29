favorite_places = {'belinda' : ['florence', 'memphis', 'berlin'],
                   'leonardo' : ['vienna', 'rome', 'monaco'],
                   'foucalt' : ['athens', 'moscow' , 'amsterdam'],
}


for name, places in favorite_places.items():
    print(f"\n{name.title()}'s favorite places are:")

    for place in places:
        print(f"{place.title()}")