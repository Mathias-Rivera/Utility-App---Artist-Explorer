import requests

url = "https://www.theaudiodb.com/api/v1/json/2/search.php?s=coldplay"
response = requests.get(url)
data = response.json()

if data.get("artists"):
    bio = data["artists"][0]["strBiographyEN"]
    print(f"Artist: {data['artists'][0]['strArtist']}")
    print(bio)
    