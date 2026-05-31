# Audio Downloader

A simple Python script to download and extract audio from YouTube videos using [yt-dlp](https://github.com/yt-dlp/yt-dlp).

## Prerequisites

- Python 3.7+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/)

```bash
pip install yt-dlp
```

## Usage

```bash
python download_audio.py <youtube-url> [-f FORMAT] [-o OUTPUT_DIR]
```

### Options

| Flag | Description | Default |
|------|-------------|---------|
| `-f`, `--format` | Audio format: `wav`, `flac`, `mp3`, `aac`, `opus`, `vorbis`, `m4a` | `wav` |
| `-o`, `--output-dir` | Directory to save the file | `.` (current directory) |

### Examples

```bash
# Download as WAV (default, lossless)
python download_audio.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Download as FLAC
python download_audio.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -f flac

# Download as MP3 to a specific folder
python download_audio.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -f mp3 -o ~/Music
```
