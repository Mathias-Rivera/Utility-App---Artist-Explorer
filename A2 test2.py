from tkinter import *
import requests
from PIL import Image, ImageTk  
from io import BytesIO           
import random               
import webbrowser           

root = Tk()
root.title("Random Artist Player")
root.geometry("400x500")

artists_list = ["Coldplay", "Radiohead", "Queen", "Daft Punk", "The Beatles", "Rihanna"]


def getData():
    
    search_term = random.choice(artists_list)
    
    url = f"https://www.theaudiodb.com/api/v1/json/2/search.php?s={search_term}"
    response = requests.get(url)
    data = response.json()
    
    if data["artists"]:
        artist_data = data["artists"][0]
        
        
        artist_label.config(text=artist_data['strArtist'])
        
        
        image_url = artist_data['strArtistThumb']
        img_res = requests.get(image_url)
        if img_res.status_code == 200:
            img = Image.open(BytesIO(img_res.content)).resize((200, 200))
            photo = ImageTk.PhotoImage(img)
            image_label.config(image=photo) # Update existing label
            image_label.image = photo 

        
        song_link = artist_data.get('strLastFMChart', '')
        if song_link:
            webbrowser.open(song_link)
        else:
            print("Song link not available")


artist_label = Label(root, text="Press to Start", font=("Arial", 16, "bold"))
artist_label.pack(pady=10)


image_label = Label(root)
image_label.pack(pady=10)

btn = Button(root, text="Randomize & Play", command=getData)
btn.pack(pady=20)

root.mainloop()