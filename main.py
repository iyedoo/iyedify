from comps.search import search_song
from comps.data import song_data

def start():
    print("Iyedify Music Lib\n===================================")

def main():
    start()

    query = input("Search song...\n> ")

    song = search_song(query)

    if song is None:
        print("Song not found!")
        return
    
    song_data(song)

if __name__ == "__main__":
    main()