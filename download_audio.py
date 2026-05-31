#!/usr/bin/env python3
"""Download and extract audio from YouTube videos using yt-dlp."""

import argparse
import subprocess
import sys


def download_audio(url, audio_format="wav", output_dir="."):
    cmd = [
        "yt-dlp",
        "-x",
        "--audio-format", audio_format,
        "--audio-quality", "0",
        "-o", f"{output_dir}/%(title)s.%(ext)s",
        url,
    ]

    if audio_format in ("wav", "flac"):
        cmd.insert(1, "--postprocessor-args")
        cmd.insert(2, "ffmpeg:-c:a copy")

    print(f"Downloading audio from: {url}")
    print(f"Format: {audio_format}")
    print(f"Output directory: {output_dir}\n")

    try:
        subprocess.run(cmd, check=True)
        print("\nDone!")
    except subprocess.CalledProcessError as e:
        print(f"Error: yt-dlp exited with code {e.returncode}", file=sys.stderr)
        sys.exit(1)
    except FileNotFoundError:
        print("Error: yt-dlp not found. Install it with: pip install yt-dlp", file=sys.stderr)
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Download audio from YouTube videos")
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "-f", "--format",
        default="wav",
        choices=["wav", "flac", "mp3", "aac", "opus", "vorbis", "m4a"],
        help="Output audio format (default: wav)",
    )
    parser.add_argument(
        "-o", "--output-dir",
        default=".",
        help="Output directory (default: current directory)",
    )
    args = parser.parse_args()

    download_audio(args.url, args.format, args.output_dir)


if __name__ == "__main__":
    main()
