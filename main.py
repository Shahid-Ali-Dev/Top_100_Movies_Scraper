import requests
from bs4 import BeautifulSoup
import lxml
URL = "https://web.archive.org/web/20200518073855/https://www.empireonline.com/movies/features/best-movies-2/"

response = requests.get(URL)
response.encoding= "utf-8"
webscrape = response.text
soup = BeautifulSoup(webscrape, "lxml")
movies = soup.find_all(name="h3")
with open("movies.txt","w") as f:
    for i in range(-1,-101,-1):
        f.write(movies[i].text + "\n")
        print(movies[i].text)