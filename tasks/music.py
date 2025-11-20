# tasks/music.py

import os
import random
import subprocess

MUSIC_DIR = "E:\\Music"  # Your local music directory
SPOTIFY_PATH = "C:\\Users\\YourUsername\\AppData\\Roaming\\Spotify\\Spotify.exe"  # Replace with your actual Spotify path

def play_music():
    if not os.path.exists(MUSIC_DIR):
        return "Music folder not found."

    songs = [song for song in os.listdir(MUSIC_DIR) if song.endswith(('.mp3', '.wav'))]
    if not songs:
        return "No music files found."

    song = random.choice(songs)
    os.startfile(os.path.join(MUSIC_DIR, song))
    return f"Now playing: {song}"

def play_spotify():
    if os.path.exists(SPOTIFY_PATH):
        subprocess.Popen(SPOTIFY_PATH)
        return "Launching Spotify."
    return "Spotify executable not found."

def stop_music():
    os.system("taskkill /f /im wmplayer.exe")
    return "Music stopped."

def next_song():
    return play_music()

def previous_song():
    return play_music()  # Placeholder
