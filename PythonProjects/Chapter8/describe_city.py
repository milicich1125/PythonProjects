def describe_city(city_name, country_name = 'the united states of america.'):
    print(f"\n{city_name.title()} is in {country_name.title()}")



describe_city('dallas')
describe_city('seattle') 
describe_city('minnesota')

describe_city(city_name = 'dubai', country_name = 'the united arab emirates.')