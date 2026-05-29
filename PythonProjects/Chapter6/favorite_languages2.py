favorite_languages = {

'geofrrey' : ['ruby', 'java'],
'diana' : ['python'],
'jobber' : ['c', 'c++'],
'kyle' : ['python', 'java'],
'cleopatra' : ['r'],

}


for name, languages in favorite_languages.items():
    if len(languages) == 1:
        print(f"{name.title()}'s favorite language is:")
    else:    
        print(f"\n{name.title()}'s favorite languages are:")

    for language in languages:
        print(f"\t{language.title()}")