import requests
from bs4 import BeautifulSoup

date=input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD:")

URL="https://www.billboard.com/charts/hot-100/" + date
headers={"User-Agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/136.0.0.0 Safari/537.36"}
response= requests.get(url=URL,headers=headers)
response.raise_for_status()
data=response.text

soup=BeautifulSoup(data,"html.parser")

songs = soup.select("li ul li h3")

song_names=[song.getText().strip() for song in songs]





#credentials
CLIENT_ID = "daddb195d8464ea8bdf1b68868458326"
CLIENT_SECRET ="8ae617656a834116be15eacfbc275e99"
REDIRECT_URL="https://example.org/callback"
USERNAME="31bac6lla3mn3c7dvss6lhclz7gu"

# scope for creating private playlists
scope= "playlist-modify-private"



import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope=scope,
        redirect_uri=REDIRECT_URL,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET,
        show_dialog=True,
        cache_path="token.txt",
        username=USERNAME,
    )
)
user_id = sp.current_user()["id"]


#use the same old date

song_uris=[]
year = date.split("-")[0]

for song in song_names:
    result = sp.search(q=f"track:{song} year:{year}",type="track")
    print(result)
    try:
        uri= result["tracks"]["items"][0]["uri"]
        song_uris.append(uri)
    except IndexError:
        print(f"{song} dosen't exist in spotify.Skipped")

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
        scope=scope,
        redirect_uri=REDIRECT_URL,
        client_id= CLIENT_ID,
        client_secret=CLIENT_SECRET,
        show_dialog=True,
        cache_path="token.txt"
    )

)

user_id = sp.current_user()["id"]

playlist= sp.user_playlist_create(user=user_id,name=f"{date} Billboard 100",public = False)

#print(playlist)

sp.playlist_add_items(playlist_id=playlist["id"],items=song_uris)