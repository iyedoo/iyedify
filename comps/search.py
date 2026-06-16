import lyricsgenius, threading, itertools, time, sys

# REMOVE ME
API_TOKEN = "JoLwICc_RT8V7HIGcWOQj8BjUDnorU8cAnsdIx-9K29vRYPCxAzqm9Q8I8DHkGDz"

genius = lyricsgenius.Genius(API_TOKEN)

def loading_spinner(stop_event, text="Searching"):
    spinner = itertools.cycle(["|", "/", "-", "\\"])

    while not stop_event.is_set():
        sys.stdout.write(f"\r{text}... {next(spinner)}")
        sys.stdout.flush()
        time.sleep(0.1)

    sys.stdout.write("\r" + " " * 30 + "\r")

def search_song(query: str):
    stop_event = threading.Event()
    thread = threading.Thread(target=loading_spinner, args=(stop_event, "Searching song"))
    thread.start()

    try:
        song = genius.search_song(query)
    finally:
        stop_event.set()
        thread.join()

    if song is None:
        return None
    
    return {
        "name": song.title,
        "artist": song.artist,
        "album": song.album,
        "lyrics": song.lyrics,
    }