# 🎵 Fancy Synchronized Lyrics Player

A beautiful terminal-based lyrics player with playlist support, multiple format compatibility, and stunning visual themes!

## ✨ Features

### 🎨 Visual Themes
- **Default Theme**: Classic music notes and stars ♪ ★ ✨
- **Fire Theme**: Energetic flames and sparks 🔥 💥 ⚡
- **Space Theme**: Cosmic stars and planets 🌙 ⭐ 🪐

### 📝 Multiple Lyrics Formats
- **LRC**: Standard lyrics format `[MM:SS.ms]Lyric text`
- **SRT**: Subtitle format (commonly used for videos)
- **TXT**: Plain text with timestamps `MM:SS.ms Lyric text`

### 🎶 Playlist Support
- Queue multiple songs
- Auto-advance to next song
- Repeat mode
- Save/load playlists (JSON format)
- Track position display

### 🎭 Fancy Effects
- Animated wave effects `～ 〜 ∼`
- Random emoji and symbols for each line
- Real-time progress bars with custom fill characters
- Live timestamp counter 🕐
- Line counter display
- Centered text alignment
- Unicode borders and decorations

## 📦 Installation

1. Clone this repository:
```bash
git clone https://github.com/Jiglepikle/-lyrics-sync-player.git
cd -lyrics-sync-player
```

2. Create virtual environment and install dependencies:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install pygame
```

## 🚀 Usage

### Play Single Song
```bash
python fancy_player.py song.mp3 lyrics.txt
```

### Play with Theme
```bash
python fancy_player.py song.mp3 lyrics.lrc --theme fire
```

### Play Playlist
```bash
python fancy_player.py --playlist my_playlist.json
```

### Play with Repeat
```bash
python fancy_player.py --playlist my_playlist.json --repeat
```

### Original Simple Player (backwards compatible)
```bash
python lyrics_sync.py song.mp3 lyrics.txt
```

## 📄 Lyrics Format Examples

### LRC Format (`.lrc`)
```
[00:12.50]First line of lyrics
[00:15.30]Second line of lyrics
[00:18.00]Third line of lyrics
```

### SRT Format (`.srt`)
```
1
00:00:12,500 --> 00:00:15,300
First line of lyrics

2
00:00:15,300 --> 00:00:18,000
Second line of lyrics
```

### Plain Text Format (`.txt`)
```
0:12.500 First line of lyrics
0:15.300 Second line of lyrics
0:18.000 Third line of lyrics
```

## 🎵 Playlist Format

Create a JSON file with your songs:

```json
{
  "name": "My Awesome Playlist",
  "songs": [
    {
      "audio": "path/to/song1.mp3",
      "lyrics": "path/to/song1.lrc",
      "title": "Song Title 1"
    },
    {
      "audio": "path/to/song2.mp3",
      "lyrics": "path/to/song2.srt",
      "title": "Song Title 2"
    }
  ],
  "current_index": 0
}
```

## 📥 Download Lyrics

Use the included lyrics downloader:

```bash
python download_lrc.py "Artist Name" "Song Title"
```

Example:
```bash
python download_lrc.py "Jon Bellion" "Guillotine"
```

This downloads synced lyrics from [lrclib.net](https://lrclib.net)

## ⚙️ Configuration

Edit `config.json` to customize:

```json
{
  "theme": "default",
  "repeat": false,
  "display": {
    "show_progress_bar": true,
    "show_timestamp": true,
    "show_line_counter": true,
    "uppercase_lyrics": true,
    "animation_speed": 0.01
  }
}
```

## 📁 Files

- `fancy_player.py` - Enhanced player with themes and playlist support
- `lyrics_sync.py` - Original simple player (backwards compatible)
- `lyrics_parser.py` - Multi-format lyrics parser (LRC, SRT, TXT)
- `playlist.py` - Playlist management
- `download_lrc.py` - Download synced lyrics from lrclib.net
- `config.json` - Configuration file
- `example_playlist.json` - Example playlist format
- `example_lyrics.srt` - Example SRT format
- `example_lyrics.txt` - Example plain text format
- `guillotine_lyrics.txt` - Example LRC format

## 🎮 Controls

- `Ctrl+C` - Stop playback

## 🎨 Available Themes

1. **default** - Classic music theme
   - Notes: ♪ ♫ ♬ ♩ ♭ ♮ ♯
   - Stars: ✦ ✧ ★ ☆ ✨ ✪ ✫ ✬
   - Emoji: 🎵 🎶 🎤 🎧 🎼

2. **fire** - Energetic fire theme
   - Symbols: 🔥 💥 ⚡ ✨
   - Stars: 🌟 💫 ⭐ 🌠

3. **space** - Cosmic space theme
   - Symbols: 🌙 ⭐ 🌟 💫
   - Emoji: 🚀 🛸 🌙 ⭐ 🪐

## 📋 Requirements

- Python 3.6+
- pygame library

## 📝 License

MIT License - Feel free to use and modify!

## 🙏 Credits

Created with [Claude Code](https://claude.com/claude-code)

Lyrics source: [lrclib.net](https://lrclib.net)

## 🐛 Troubleshooting

**Colors not showing?**
- Your terminal might not support ANSI color codes
- Try using a different terminal (iTerm2, VS Code terminal, etc.)

**Audio not playing?**
- Make sure pygame is installed: `pip install pygame`
- Check audio file format is supported (MP3, WAV, OGG)

**Lyrics not syncing?**
- Verify timestamp format matches the lyrics file format
- Check that timestamps are in ascending order
- Use the lyrics parser to test: `python -c "from lyrics_parser import LyricsParser; print(LyricsParser.parse('your_file.lrc'))"`

## 🚀 Coming Soon

- Interactive playlist creator
- Volume controls
- Seek/skip functionality
- Karaoke mode with highlighting
- Custom theme creator
- Lyrics editor