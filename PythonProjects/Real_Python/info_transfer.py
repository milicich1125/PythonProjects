map_1 = dict (

width = 45,
height = 100,
font = 'arial',
color = 'velvet',


)


map_1.update([("api_key", 3427), ("record_score", 9000 )])

map_1.update(color = 'fusha', pixel_qual = '4X')

print(f"\t\nThe old API KEY was: {map_1["api_key"]} ")



map_1.update([("api_key", 5678), ("record_score", 9050 )])
print(f"The new API KEY is: {map_1["api_key"]} ")
