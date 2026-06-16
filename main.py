from rich import print
import os

from comps.search import search_song
from comps.data import song_data

def start():
    print("[bold green]=======================\n   Iyedify Music Lib   \n=======================\n[/bold green]")

def main():
    start()

    query = input("Search song...\n> ")

    print()
    print()

    song = search_song(query)

    if song is None:
        print("[red]Song not found![/red]")
        return
    
    os.system("cls")
    song_data(song)

if __name__ == "__main__":
    main()