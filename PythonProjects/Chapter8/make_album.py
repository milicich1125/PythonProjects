def make_album(artist_name, album_title, release_year):

    album_desc = {'artist name' : artist_name.title(), 'album title' : album_title.title(), 'release year' : release_year}

    if release_year:
        album_desc = artist_name, album_title, release_year

    else:
        album_desc = artist_name, album_title    


    return album_desc

while True:
    print("Please enter the name of your favorite album, the artist who made it and the year it came out:  ")

    a_title = input('Album title: ')
    a_name = input('Artist name:  ')
    r_year = input('Release year: ')

    user_fav = make_album (a_title, a_name)

    print(f"Oh snap, {a_title} by {a_name} is a solid pick!")

    


album = make_album('drake', 'scorpion', 2018)

print(album)

album = make_album('kendrick lamar', 'TPAB', 2015)

print(album)

album = make_album('post malone', 'b&b', 2017)


print(album)

album = make_album('kanye west', 'yeezus', 2013)
print(album)