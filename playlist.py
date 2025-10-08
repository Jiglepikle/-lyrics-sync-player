#!/usr/bin/env python3
"""
Playlist Manager
Handle multiple songs in a playlist
"""

import json
from pathlib import Path


class Playlist:
    """Manage a playlist of songs"""

    def __init__(self, name="My Playlist"):
        self.name = name
        self.songs = []
        self.current_index = 0

    def add_song(self, audio_file, lyrics_file=None):
        """Add a song to the playlist"""
        self.songs.append({
            'audio': str(audio_file),
            'lyrics': str(lyrics_file) if lyrics_file else None,
            'title': Path(audio_file).stem
        })

    def remove_song(self, index):
        """Remove a song from the playlist"""
        if 0 <= index < len(self.songs):
            self.songs.pop(index)
            if self.current_index >= len(self.songs) and self.songs:
                self.current_index = len(self.songs) - 1

    def get_current_song(self):
        """Get current song"""
        if 0 <= self.current_index < len(self.songs):
            return self.songs[self.current_index]
        return None

    def next_song(self):
        """Move to next song"""
        if self.current_index < len(self.songs) - 1:
            self.current_index += 1
            return True
        return False

    def previous_song(self):
        """Move to previous song"""
        if self.current_index > 0:
            self.current_index -= 1
            return True
        return False

    def has_next(self):
        """Check if there's a next song"""
        return self.current_index < len(self.songs) - 1

    def has_previous(self):
        """Check if there's a previous song"""
        return self.current_index > 0

    def shuffle(self):
        """Shuffle the playlist"""
        import random
        current_song = self.songs[self.current_index] if self.songs else None
        random.shuffle(self.songs)
        if current_song:
            self.current_index = self.songs.index(current_song)

    def save(self, file_path):
        """Save playlist to JSON file"""
        data = {
            'name': self.name,
            'songs': self.songs,
            'current_index': self.current_index
        }
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)

    @staticmethod
    def load(file_path):
        """Load playlist from JSON file"""
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        playlist = Playlist(data.get('name', 'My Playlist'))
        playlist.songs = data.get('songs', [])
        playlist.current_index = data.get('current_index', 0)
        return playlist

    def __len__(self):
        """Get number of songs"""
        return len(self.songs)

    def __str__(self):
        """String representation"""
        return f"Playlist: {self.name} ({len(self.songs)} songs)"