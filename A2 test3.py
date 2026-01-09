from tkinter import *
import requests
from PIL import Image, ImageTk  
from io import BytesIO           
import random               
import webbrowser           

root = Tk()
root.title("Artist Music Video")
root.geometry("400x650")

current_artist_id = None

artists_list = [
    "Coldplay", "Radiohead", "Queen", "Daft Punk", "The Beatles", 
    "Dua Lipa", "Taylor Swift", "The Weeknd", "Billie Eilish", 
    "Arctic Monkeys", "Gorillaz", "Tame Impala", "Drake"
]

def getArtist():
    global current_artist_id
    search_term = random.choice(artists_list)
    
    url = f"https://www.theaudiodb.com/api/v1/json/2/search.php?s={search_term}"
    response = requests.get(url)
    data = response.json()
    
    if data["artists"]:
        artist_info = data["artists"][0]
        current_artist_id = artist_info['idArtist'] 
        
        
        artist_label.config(text=artist_info['strArtist'])
        
        img_res = requests.get(artist_info['strArtistThumb'])
        if img_res.status_code == 200:
            img = Image.open(BytesIO(img_res.content)).resize((220, 220))
            photo = ImageTk.PhotoImage(img)
            image_label.config(image=photo)
            image_label.image = photo 
    
        genre_label.config(text=f"Genre: {artist_info['strGenre']}")
        track_btn.config(state=NORMAL)

def getRandomTrack():
    if current_artist_id:
        
        video_url = f"https://www.theaudiodb.com/api/v1/json/2/mvid.php?i={current_artist_id}"
        response = requests.get(video_url)
        video_data = response.json()
        
        if video_data.get("mvids"):
            random_song= random.choice(video_data["mvids"])
            youtube_link = random_song.get('strMusicVid', '')
            track_name = random_song.get('strTrack', 'Unknown Track')
            
            if youtube_link:
                print(f"Opening: {track_name}")
                webbrowser.open(youtube_link)
                



artist_label = Label(root, text="Pick an Artist First", font=("Arial", 16, "bold"))
artist_label.pack(pady=10)

image_label = Label(root)
image_label.pack(pady=10)

genre_label = Label(root)
genre_label.pack(pady=10)


artist_btn = Button(root, text="1. Get Random Artist", command=getArtist, width=20, bg="lightblue")
artist_btn.pack(pady=5)


track_btn = Button(root, text="2. Play a Music Video", command=getRandomTrack, width=20, bg="lightgreen", state=DISABLED)
track_btn.pack(pady=5)

root.mainloop()