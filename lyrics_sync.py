#!/usr/bin/env python3
"""
Synchronized Lyrics Display
Displays lyrics in sync with a playing song.

Usage:
    python lyrics_sync.py <audio_file> <lyrics_file>

Lyrics file format (one line per lyric):
    [MM:SS.ms] Lyric text
    Example:
    [00:12.50] First line of lyrics
    [00:15.30] Second line of lyrics
"""

import sys
import time
import threading
from pathlib import Path

try:
    from pygame import mixer
except ImportError:
    print("Error: pygame is required. Install with: pip install pygame")
    sys.exit(1)


class LyricsSync:
    def __init__(self, audio_file, lyrics_file):
        self.audio_file = audio_file
        self.lyrics = self.parse_lyrics(lyrics_file)
        self.start_time = None

    def parse_lyrics(self, lyrics_file):
        """Parse lyrics file with timestamps [MM:SS.ms] format"""
        lyrics = []
        try:
            with open(lyrics_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line or not line.startswith('['):
                        continue

                    # Parse timestamp [MM:SS.ms]
                    try:
                        timestamp_end = line.index(']')
                        timestamp = line[1:timestamp_end]
                        lyric_text = line[timestamp_end + 1:].strip()

                        # Convert timestamp to seconds
                        parts = timestamp.split(':')
                        minutes = int(parts[0])
                        seconds = float(parts[1])
                        total_seconds = minutes * 60 + seconds

                        # Only add if there's actual lyric text
                        if lyric_text:
                            lyrics.append((total_seconds, lyric_text))
                    except (ValueError, IndexError):
                        print(f"Warning: Skipping invalid line: {line}")
                        continue

            # Sort by timestamp
            lyrics.sort(key=lambda x: x[0])
            return lyrics
        except FileNotFoundError:
            print(f"Error: Lyrics file '{lyrics_file}' not found")
            sys.exit(1)

    def display_lyrics(self):
        """Display lyrics at the right time with fancy effects"""
        lyric_index = 0

        # Unicode art and symbols
        notes = ['♪', '♫', '♬', '♩', '♭', '♮', '♯']
        stars = ['✦', '✧', '★', '☆', '✨', '✪', '✫', '✬']
        hearts = ['♥', '❤', '💙', '💜', '💚', '💛']

        def get_fancy_border(width=60):
            return '═' * width

        def get_progress_bar(current, total, width=40):
            filled = int((current / total) * width)
            bar = '█' * filled + '░' * (width - filled)
            return f"[{bar}] {int((current/total)*100)}%"

        def center_text(text, width=60):
            padding = (width - len(text)) // 2
            return ' ' * padding + text

        import os
        terminal_width = 80
        try:
            terminal_width = os.get_terminal_size().columns
        except:
            pass

        while mixer.music.get_busy() and lyric_index < len(self.lyrics):
            elapsed = time.time() - self.start_time

            # Check if it's time to show the next lyric
            if lyric_index < len(self.lyrics):
                timestamp, lyric = self.lyrics[lyric_index]

                if elapsed >= timestamp:
                    # Random fancy symbol
                    import random
                    note = random.choice(notes)
                    star = random.choice(stars)

                    # Calculate progress
                    progress_pct = int((lyric_index / len(self.lyrics)) * 100)
                    progress = get_progress_bar(lyric_index, len(self.lyrics), min(40, terminal_width - 20))

                    # Timestamp display
                    mins = int(elapsed // 60)
                    secs = int(elapsed % 60)

                    # Display everything on one fancy line
                    print(f"\n{get_fancy_border(min(60, terminal_width))}", flush=True)
                    print(f"{star} {note} {lyric.upper()} {note} {star}", flush=True)
                    print(f"[{lyric_index + 1}/{len(self.lyrics)}] {progress} 🕐 {mins:02d}:{secs:02d}", flush=True)
                    print(f"{get_fancy_border(min(60, terminal_width))}\n", flush=True)

                    lyric_index += 1

            time.sleep(0.01)  # Check every 10ms for smooth timing

    def play(self):
        """Play the audio and display synced lyrics"""
        try:
            # Initialize mixer
            mixer.init()
            mixer.music.load(self.audio_file)

            print("=" * 60)
            print("SYNCHRONIZED LYRICS PLAYER")
            print("=" * 60)
            print(f"Playing: {Path(self.audio_file).name}")
            print("Press Ctrl+C to stop\n")
            print("=" * 60)
            print()

            # Start playing
            mixer.music.play()
            self.start_time = time.time()

            # Display lyrics in sync
            self.display_lyrics()

            # Wait for song to finish if there are no more lyrics
            while mixer.music.get_busy():
                time.sleep(0.1)

            print("\n\n" + "=" * 60)
            print("Playback finished")
            print("=" * 60)

        except KeyboardInterrupt:
            print("\n\nStopped by user")
            mixer.music.stop()
        except Exception as e:
            print(f"Error: {e}")
            sys.exit(1)
        finally:
            mixer.quit()


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        print("\nExample:")
        print("    python lyrics_sync.py song.mp3 lyrics.txt")
        sys.exit(1)

    audio_file = sys.argv[1]
    lyrics_file = sys.argv[2]

    # Check if audio file exists
    if not Path(audio_file).exists():
        print(f"Error: Audio file '{audio_file}' not found")
        sys.exit(1)

    player = LyricsSync(audio_file, lyrics_file)
    player.play()


if __name__ == "__main__":
    main()