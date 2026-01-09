from tkinter import *
import requests
from PIL import Image, ImageTk  
from io import BytesIO           

root = Tk()
root.title("Coldplay")
root.geometry("350x400")

def getData():
    url = f"https://www.theaudiodb.com/api/v1/json/2/search.php?s=coldplay"
    response = requests.get(url)
    data = response.json()
    
    artist = data["artists"][0]['strArtist'] 
    artist_label.config(text=artist)
    
    image_url = data['artists'][0]['strArtistThumb'] 
    image_response = requests.get(image_url)
    
    
    if image_response.status_code == 200:
        image = Image.open(BytesIO(image_response.content)) 
        image = image.resize((150,150))
        image = ImageTk.PhotoImage(image) 
        image_label = Label(root, image=image) 
        image_label.image = image
        
        image_label.place(x=100, y=180)

artist_label= Label(root, text="Press the button to load",font=("Arial", 14))
artist_label.pack(pady=10)

btn = Button(root, text="Get Data", command=getData)
btn.pack(pady=5)

root.mainloop()
