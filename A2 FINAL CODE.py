from tkinter import *
import requests
from PIL import Image, ImageTk
from io import BytesIO
import random
import webbrowser

#color variables
BG = "#121212"    
CARD = "#1E1E1E"  
TEXT = "#FFFFFF"

root = Tk()
root.title("Artist Explorer")
root.geometry("400x650")
root.configure(bg=BG)

current_artist_id = None #variable for artist id
artists_list = [
    "Coldplay", "Radiohead", "Queen", "Daft Punk", "The Beatles", 
    "Dua Lipa", "Taylor Swift", "The Weeknd", "Billie Eilish", 
    "Arctic Monkeys", "Gorillaz", "Tame Impala", "Drake"
]

#function for search feature
def search():
    user_input = search_entry.get()
    if user_input:
        getArtist(user_input)

#function for getting artist from API
def getArtist(specific_name=None): 
    global current_artist_id #grants the function access to a variable outside by using global
    if specific_name:
        search_term = specific_name
    else:
        search_term = random.choice(artists_list)
        
    url = f"https://www.theaudiodb.com/api/v1/json/2/search.php?s={search_term}"
    response = requests.get(url) #get data using request.get 
    data = response.json() #convert raw data from API into a format that Python undestands
    
    if data.get("artists"): #check if 'artists' is in the data
        artist_info = data["artists"][0] #get first artist from the list
        current_artist_id = artist_info['idArtist'] #sets the current artist id into the artist's that got randomly picked
        
        artist_label.config(text=artist_info['strArtist'])
        genre_label.config(text=f"Genre: {artist_info['strGenre']}") 
        button2.config(state=NORMAL)
        
        #get image
        img_res = requests.get(artist_info['strArtistThumb'])
        img = Image.open(BytesIO(img_res.content)).resize((250, 250))
        photo = ImageTk.PhotoImage(img)
        image_label.config(image=photo) #set image to label
        image_label.image = photo 
    else:
        artist_label.config(text="Artist not found!") #if artist is not found in API

# funtion to get song and open browser
def getSong():
    if current_artist_id: #check if there's a value inside current_artist_id
        video_url = f"https://www.theaudiodb.com/api/v1/json/2/mvid.php?i={current_artist_id}" #get link with artist id
        response = requests.get(video_url) #get data from API using requests.get
        video_data = response.json() #covert data to a format Python can understand
        if video_data.get("mvids"): #check if mvids is in the data
            random_song = random.choice(video_data["mvids"]) 
            webbrowser.open(random_song.get('strMusicVid', '')) #open default browser
        else:
            artist_label.config(text="No music video available!")

#--- GUI ---

search_frame = Frame(root, bg=BG)
search_frame.pack(pady=20, padx=20, fill=X)

search_entry = Entry(search_frame, font=("Arial", 12), bg=CARD, fg=TEXT, borderwidth=0)
search_entry.pack(side=LEFT, expand=True, fill=X, ipady=8, padx=(0, 5))

button3 = Button(search_frame, text="Search", command=search, fg="black", borderwidth=0)
button3.pack(side=RIGHT, padx=5, ipady=5)

card = Frame(root, bg=CARD, padx=20, pady=20)
card.pack(padx=20, fill=BOTH, expand=True)

image_label = Label(card, bg=CARD)
image_label.pack(pady=10)

artist_label = Label(card, text="Ready?", font=("Arial", 16, "bold"), bg=CARD, fg=TEXT)
artist_label.pack()

genre_label = Label(card, text="Pick an artist", font=("Arial", 10), bg=CARD, fg="yellow")
genre_label.pack()

button1 = Button(root, text="Get Random Artist", command=getArtist, bg="#333333", fg="black", borderwidth=0)
button1.pack(pady=(20, 5), padx=40, fill=X, ipady=10)

button2 = Button(root, text="Play Music Video", command=getSong, fg="black", borderwidth=0, state=DISABLED)
button2.pack(pady=5, padx=40, fill=X, ipady=10)

root.mainloop()