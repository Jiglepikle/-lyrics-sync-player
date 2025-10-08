# 🎵 Synchronized Lyrics Player

A fancy terminal-based lyrics player that displays synchronized lyrics while playing your favorite songs!

## Features

✨ **Fancy Display:**
- Beautiful Unicode borders and symbols (★ ✨ ♪ ♫)
- Real-time progress bar showing song completion
- Live timestamp counter
- Line counter (current/total)
- Random music notes and stars on each line
- Lyrics displayed in UPPERCASE for emphasis

## Installation

1. Clone this repository
2. Create a virtual environment and install dependencies:

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install pygame
```

## Usage

### Basic Usage

```bash
python lyrics_sync.py <audio_file> <lyrics_file>
```

Example:
```bash
python lyrics_sync.py song.mp3 lyrics.txt
```

### Lyrics File Format

Create a text file with timestamps in LRC format:

```
[00:09.86]Sleep on me
[00:13.84]Feel the rhythm in my chest, just breathe
[00:17.85]I will stay
[00:23.19]So the lantern in your heart won't fade
```

Format: `[MM:SS.ms] Lyric text`

## Download Lyrics (Optional)

Use the included `download_lrc.py` script to download synced lyrics:

```bash
python download_lrc.py "Artist Name" "Song Title"
```

Example:
```bash
python download_lrc.py "Jon Bellion" "Guillotine"
```

## Files

- `lyrics_sync.py` - Main player script with fancy display
- `download_lrc.py` - Download synced lyrics from lrclib.net
- `guillotine_lyrics.txt` - Example lyrics file
- `example_lyrics.txt` - Template lyrics file

## Controls

- Press `Ctrl+C` to stop playback

## Requirements

- Python 3.6+
- pygame library

## License

MIT License - Feel free to use and modify!

## Credits

Created with Claude Code