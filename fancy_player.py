#!/usr/bin/env python3
"""
Fancy Synchronized Lyrics Player with Playlist Support
Supports multiple formats: LRC, SRT, TXT
"""

import sys
import time
import os
from pathlib import Path

try:
    from pygame import mixer
except ImportError:
    print("Error: pygame is required. Install with: pip install pygame")
    sys.exit(1)

from lyrics_parser import LyricsParser
from playlist import Playlist


class FancyLyricsPlayer:
    """Enhanced lyrics player with fancy visuals"""

    def __init__(self, playlist=None):
        self.playlist = playlist or Playlist()
        self.start_time = None
        self.paused = False
        self.repeat = False

        # Visual themes
        self.themes = {
            'default': {
                'notes': ['♪', '♫', '♬', '♩', '♭', '♮', '♯'],
                'stars': ['✦', '✧', '★', '☆', '✨', '✪', '✫', '✬'],
                'hearts': ['♥', '❤', '💙', '💜', '💚', '💛', '🧡'],
                'emoji': ['🎵', '🎶', '🎤', '🎧', '🎼', '🎹', '🎸'],
                'border': '═',
                'fill': '█',
                'empty': '░'
            },
            'fire': {
                'notes': ['🔥', '💥', '⚡', '✨'],
                'stars': ['🌟', '💫', '⭐', '🌠'],
                'hearts': ['❤️‍🔥', '🧡', '💛'],
                'emoji': ['🔥', '💥', '⚡'],
                'border': '▬',
                'fill': '▰',
                'empty': '▱'
            },
            'space': {
                'notes': ['🌙', '⭐', '🌟', '💫'],
                'stars': ['✨', '🌠', '🪐', '🌌'],
                'hearts': ['💙', '💜', '🖤'],
                'emoji': ['🚀', '🛸', '🌙', '⭐'],
                'border': '─',
                'fill': '▓',
                'empty': '░'
            }
        }
        self.current_theme = 'default'

    def set_theme(self, theme_name):
        """Set visual theme"""
        if theme_name in self.themes:
            self.current_theme = theme_name

    def get_terminal_width(self):
        """Get terminal width"""
        try:
            return os.get_terminal_size().columns
        except:
            return 80

    def get_fancy_border(self, width=60):
        """Get themed border"""
        theme = self.themes[self.current_theme]
        return theme['border'] * width

    def get_progress_bar(self, current, total, width=40):
        """Get animated progress bar"""
        theme = self.themes[self.current_theme]
        filled = int((current / total) * width)
        bar = theme['fill'] * filled + theme['empty'] * (width - filled)
        return f"[{bar}] {int((current/total)*100)}%"

    def center_text(self, text, width=60):
        """Center text"""
        # Remove emoji/unicode for length calculation
        visible_length = len(text)
        padding = max(0, (width - visible_length) // 2)
        return ' ' * padding + text

    def get_wave_animation(self, frame):
        """Create wave animation"""
        waves = ['～', '〜', '∼', '≈', '≋']
        return waves[frame % len(waves)] * 3

    def display_song_header(self, song_info):
        """Display fancy song header"""
        width = min(70, self.get_terminal_width())
        theme = self.themes[self.current_theme]

        print('\n' * 2)
        print(self.get_fancy_border(width))
        print(self.center_text(f"🎵 NOW PLAYING 🎵", width))
        print(self.get_fancy_border(width))
        print(self.center_text(song_info['title'], width))
        if self.playlist and len(self.playlist) > 1:
            print(self.center_text(f"[Song {self.playlist.current_index + 1} of {len(self.playlist)}]", width))
        print(self.get_fancy_border(width))
        print()

    def display_lyrics(self, lyrics, audio_file):
        """Display lyrics with fancy effects"""
        lyric_index = 0
        theme = self.themes[self.current_theme]
        width = min(70, self.get_terminal_width())
        frame = 0

        import random

        while mixer.music.get_busy() and lyric_index < len(lyrics):
            elapsed = time.time() - self.start_time

            if lyric_index < len(lyrics):
                timestamp, lyric = lyrics[lyric_index]

                if elapsed >= timestamp:
                    # Random symbols from theme
                    note = random.choice(theme['notes'])
                    star = random.choice(theme['stars'])
                    emoji = random.choice(theme['emoji'])

                    # Calculate progress
                    progress = self.get_progress_bar(lyric_index, len(lyrics), min(40, width - 20))

                    # Timestamp
                    mins = int(elapsed // 60)
                    secs = int(elapsed % 60)

                    # Wave animation
                    wave = self.get_wave_animation(frame)

                    # Display
                    print(f"\n{self.get_fancy_border(width)}", flush=True)
                    print(self.center_text(f"{wave} {emoji} {lyric.upper()} {emoji} {wave}", width), flush=True)
                    print(self.center_text(f"{star} {note} {star}", width), flush=True)
                    print(self.center_text(f"[{lyric_index + 1}/{len(lyrics)}] {progress} 🕐 {mins:02d}:{secs:02d}", width), flush=True)
                    print(f"{self.get_fancy_border(width)}\n", flush=True)

                    lyric_index += 1
                    frame += 1

            time.sleep(0.01)

    def play_song(self, song_info):
        """Play a single song"""
        try:
            # Initialize mixer
            mixer.init()

            # Load audio
            audio_file = song_info['audio']
            mixer.music.load(audio_file)

            # Parse lyrics
            lyrics = []
            if song_info.get('lyrics'):
                try:
                    lyrics = LyricsParser.parse(song_info['lyrics'])
                except Exception as e:
                    print(f"Warning: Could not parse lyrics: {e}")

            # Display header
            self.display_song_header(song_info)

            # Start playing
            mixer.music.play()
            self.start_time = time.time()

            # Display lyrics
            if lyrics:
                self.display_lyrics(lyrics, audio_file)

            # Wait for song to finish
            while mixer.music.get_busy():
                time.sleep(0.1)

            return True

        except Exception as e:
            print(f"Error playing song: {e}")
            return False
        finally:
            mixer.music.stop()

    def play_playlist(self):
        """Play entire playlist"""
        if not self.playlist or len(self.playlist) == 0:
            print("Playlist is empty!")
            return

        try:
            while True:
                song = self.playlist.get_current_song()
                if not song:
                    break

                # Play current song
                success = self.play_song(song)

                if not success:
                    print(f"Failed to play: {song['title']}")

                # Check if there's a next song
                if not self.playlist.has_next():
                    if self.repeat:
                        self.playlist.current_index = 0
                    else:
                        break
                else:
                    self.playlist.next_song()

                time.sleep(1)  # Brief pause between songs

            print("\n\n" + "=" * 60)
            print("🎵 Playlist finished! 🎵")
            print("=" * 60)

        except KeyboardInterrupt:
            print("\n\n🛑 Stopped by user")
        finally:
            mixer.quit()


def main():
    if len(sys.argv) < 2:
        print("""
Fancy Synchronized Lyrics Player

Usage:
    # Play single song
    python fancy_player.py <audio_file> [lyrics_file]

    # Play playlist
    python fancy_player.py --playlist <playlist.json>

    # Create playlist interactively
    python fancy_player.py --create-playlist

Options:
    --theme <name>    Set theme: default, fire, space
    --repeat          Repeat playlist
        """)
        sys.exit(1)

    # Parse arguments
    theme = 'default'
    repeat = False

    if '--theme' in sys.argv:
        idx = sys.argv.index('--theme')
        if idx + 1 < len(sys.argv):
            theme = sys.argv[idx + 1]

    if '--repeat' in sys.argv:
        repeat = True

    # Create player
    player = FancyLyricsPlayer()
    player.set_theme(theme)
    player.repeat = repeat

    # Handle different modes
    if '--playlist' in sys.argv:
        idx = sys.argv.index('--playlist')
        if idx + 1 < len(sys.argv):
            playlist_file = sys.argv[idx + 1]
            player.playlist = Playlist.load(playlist_file)
            player.play_playlist()
    elif '--create-playlist' in sys.argv:
        print("Playlist creation mode - coming soon!")
    else:
        # Single song mode
        audio_file = sys.argv[1]
        lyrics_file = sys.argv[2] if len(sys.argv) > 2 else None

        if not Path(audio_file).exists():
            print(f"Error: Audio file '{audio_file}' not found")
            sys.exit(1)

        player.playlist.add_song(audio_file, lyrics_file)
        player.play_playlist()


if __name__ == "__main__":
    main()
