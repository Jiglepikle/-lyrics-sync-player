#!/usr/bin/env python3
"""
LRC Lyrics Downloader
Downloads synchronized lyrics in LRC format from lrclib.net

Usage:
    python download_lrc.py "Artist Name" "Song Title"
    python download_lrc.py "Jon Bellion" "Guillotine"
"""

import sys
import json
import urllib.request
import urllib.parse


def search_lyrics(artist, title):
    """Search for lyrics on lrclib.net"""
    # URL encode the parameters
    params = urllib.parse.urlencode({
        'artist_name': artist,
        'track_name': title
    })

    url = f"https://lrclib.net/api/get?{params}"

    try:
        print(f"Searching for: {artist} - {title}")
        print(f"Fetching from: {url}\n")

        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'Mozilla/5.0')

        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode())
            return data

    except urllib.error.HTTPError as e:
        if e.code == 404:
            print("No lyrics found for this song.")
        else:
            print(f"HTTP Error {e.code}: {e.reason}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None


def save_lrc(data, filename):
    """Save LRC data to file"""
    if 'syncedLyrics' in data and data['syncedLyrics']:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(data['syncedLyrics'])
        print(f"✓ Synced lyrics saved to: {filename}")
        return True
    elif 'plainLyrics' in data and data['plainLyrics']:
        with open(filename.replace('.lrc', '.txt'), 'w', encoding='utf-8') as f:
            f.write(data['plainLyrics'])
        print(f"⚠ Only plain lyrics available (no timestamps)")
        print(f"✓ Saved to: {filename.replace('.lrc', '.txt')}")
        return False
    else:
        print("No lyrics data available")
        return False


def convert_lrc_to_sync_format(lrc_file, output_file):
    """Convert LRC format to our lyrics_sync.py format"""
    try:
        with open(lrc_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        converted = []
        for line in lines:
            line = line.strip()
            # LRC format: [mm:ss.xx] or [mm:ss.xxx]
            # Our format: [MM:SS.ms]
            if line.startswith('[') and ']' in line:
                # Keep as is, formats are compatible
                converted.append(line)

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write('\n'.join(converted))

        print(f"✓ Converted to sync format: {output_file}")
        return True
    except Exception as e:
        print(f"Conversion error: {e}")
        return False


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        print("\nAlternatively, try these sources:")
        print("  • https://lrclib.net")
        print("  • https://www.megalobiz.com/search/lrc")
        print("  • https://www.rentanadviser.com/en/subtitle-downloader.aspx")
        sys.exit(1)

    artist = sys.argv[1]
    title = sys.argv[2]

    # Search for lyrics
    data = search_lyrics(artist, title)

    if not data:
        print("\nTry searching manually at:")
        print("  • https://lrclib.net")
        print("  • https://www.megalobiz.com/search/lrc")
        sys.exit(1)

    # Show info
    print(f"Found: {data.get('artistName', 'Unknown')} - {data.get('trackName', 'Unknown')}")
    if 'albumName' in data and data['albumName']:
        print(f"Album: {data['albumName']}")
    if 'duration' in data and data['duration']:
        print(f"Duration: {data['duration']}s")
    print()

    # Save LRC file
    lrc_filename = f"{artist.replace(' ', '_')}-{title.replace(' ', '_')}.lrc"
    has_synced = save_lrc(data, lrc_filename)

    # Convert to our format if we have synced lyrics
    if has_synced:
        sync_filename = lrc_filename.replace('.lrc', '_synced.txt')
        convert_lrc_to_sync_format(lrc_filename, sync_filename)
        print(f"\nUse with: python lyrics_sync.py song.mp3 {sync_filename}")


if __name__ == "__main__":
    main()