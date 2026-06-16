import rich, re

def song_data(song):

    # I'm a genius ;-;
    song["lyrics"] = re.sub(
        r"\[.*?\]\n?",
        "",
        song["lyrics"]
    )

    rich.print("[bold]=======================================================[/bold]")
    rich.print("[bright_cyan]Artist[/bright_cyan]:", song["artist"])
    if not song["album"]: rich.print("[bright_yellow]Album[/bright_yellow]:", "Unknown")
    else: rich.print("[bright_yellow]Album[/bright_yellow]:", song["album"]["name"])
    print()
    print("Song Lyrics:\n")
    print(song["lyrics"])
    rich.print("[bold]=======================================================[/bold]")