from bs4 import BeautifulSoup
import requests
header = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"}

year = input("In waht year do u want to go YYYY-MM-DD:")
URL = "https://www.billboard.com/charts/hot-100/" + year
content = requests.get(URL, headers=header)
All_DATA = content.text
soup = BeautifulSoup(All_DATA , "html.parser")
song_names_span = soup.select("li ul li h3")
song_names = [song.getText().strip() for song in song_names_span]
with open("song.txt", "w", encoding="utf-8") as file:
     for song in song_names :
         file.write(f"{song}\n")