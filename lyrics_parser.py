#!/usr/bin/env python3
"""
Multi-format lyrics parser
Supports LRC, SRT, and plain text with timestamps
"""

import re
from pathlib import Path


class LyricsParser:
    """Parse multiple lyrics formats"""

    @staticmethod
    def detect_format(file_path):
        """Detect lyrics file format"""
        ext = Path(file_path).suffix.lower()
        if ext == '.lrc':
            return 'lrc'
        elif ext == '.srt':
            return 'srt'
        else:
            # Try to detect from content
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read(500)
                if re.search(r'\[\d{2}:\d{2}\.\d{2}\]', content):
                    return 'lrc'
                elif re.search(r'\d+\n\d{2}:\d{2}:\d{2},\d{3}', content):
                    return 'srt'
                elif re.search(r'\d{2}:\d{2}\.\d{3}', content):
                    return 'txt'
        return 'unknown'

    @staticmethod
    def parse_lrc(file_path):
        """Parse LRC format: [MM:SS.ms]Lyric text"""
        lyrics = []
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or not line.startswith('['):
                    continue

                # Parse timestamp [MM:SS.ms]
                try:
                    timestamp_end = line.index(']')
                    timestamp = line[1:timestamp_end]
                    lyric_text = line[timestamp_end + 1:].strip()

                    # Skip metadata lines
                    if ':' not in timestamp or any(c.isalpha() for c in timestamp.split(':')[0]):
                        continue

                    # Convert timestamp to seconds
                    parts = timestamp.split(':')
                    minutes = int(parts[0])
                    seconds = float(parts[1])
                    total_seconds = minutes * 60 + seconds

                    if lyric_text:
                        lyrics.append((total_seconds, lyric_text))
                except (ValueError, IndexError):
                    continue

        return sorted(lyrics, key=lambda x: x[0])

    @staticmethod
    def parse_srt(file_path):
        """Parse SRT format (subtitle format)"""
        lyrics = []
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        # SRT format: index \n timestamp --> timestamp \n text
        pattern = r'(\d+)\n(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> \d{2}:\d{2}:\d{2},\d{3}\n(.+?)(?=\n\n|\Z)'
        matches = re.findall(pattern, content, re.DOTALL)

        for match in matches:
            hours, minutes, seconds, milliseconds, text = match[1], match[2], match[3], match[4], match[5]
            total_seconds = int(hours) * 3600 + int(minutes) * 60 + int(seconds) + int(milliseconds) / 1000
            text = text.strip().replace('\n', ' ')
            if text:
                lyrics.append((total_seconds, text))

        return sorted(lyrics, key=lambda x: x[0])

    @staticmethod
    def parse_txt(file_path):
        """Parse plain text with timestamps: MM:SS.ms Lyric text"""
        lyrics = []
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                # Try to match: MM:SS.ms or MM:SS Lyric text
                match = re.match(r'^(\d{1,2}):(\d{2})\.?(\d{0,3})\s+(.+)$', line)
                if match:
                    minutes, seconds, milliseconds, text = match.groups()
                    milliseconds = milliseconds or '0'
                    total_seconds = int(minutes) * 60 + int(seconds) + int(milliseconds) / 1000
                    lyrics.append((total_seconds, text.strip()))

        return sorted(lyrics, key=lambda x: x[0])

    @staticmethod
    def parse(file_path):
        """Auto-detect and parse lyrics file"""
        format_type = LyricsParser.detect_format(file_path)

        if format_type == 'lrc':
            return LyricsParser.parse_lrc(file_path)
        elif format_type == 'srt':
            return LyricsParser.parse_srt(file_path)
        elif format_type == 'txt':
            return LyricsParser.parse_txt(file_path)
        else:
            raise ValueError(f"Unknown lyrics format for file: {file_path}")