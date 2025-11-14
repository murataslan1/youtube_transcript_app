# YouTube Transcript Extractor

A simple command-line tool to extract transcripts from YouTube videos.

## Features

- Extract transcripts from YouTube videos using video URL or video ID
- Multiple output formats: plain text, detailed (with timestamps), or JSON
- Language selection support
- Save to file or print to stdout
- Comprehensive error handling

## Installation

1. Clone this repository:
```bash
git clone <repository-url>
cd youtube_transcript_app
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Extract transcript from a YouTube video:
```bash
python transcript_extractor.py https://www.youtube.com/watch?v=VIDEO_ID
```

Or use just the video ID:
```bash
python transcript_extractor.py VIDEO_ID
```

### Output Formats

**Plain text (default):**
```bash
python transcript_extractor.py VIDEO_ID
```

**Detailed with timestamps:**
```bash
python transcript_extractor.py VIDEO_ID --format detailed
```

**JSON format:**
```bash
python transcript_extractor.py VIDEO_ID --format json
```

### Language Selection

Specify preferred language codes:
```bash
python transcript_extractor.py VIDEO_ID --language en es fr
```

### Save to File

Save transcript to a file:
```bash
python transcript_extractor.py VIDEO_ID --output transcript.txt
```

### Complete Example

```bash
python transcript_extractor.py https://www.youtube.com/watch?v=dQw4w9WgXcQ \
  --format detailed \
  --language en \
  --output my_transcript.txt
```

## Command Line Arguments

- `video` - YouTube video URL or video ID (required)
- `-f, --format` - Output format: `text`, `detailed`, or `json` (default: text)
- `-l, --language` - Preferred language codes (e.g., en es fr)
- `-o, --output` - Output file path (default: print to stdout)
- `-h, --help` - Show help message

## Supported URL Formats

The tool supports various YouTube URL formats:
- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `VIDEO_ID` (just the ID)

## Error Handling

The tool handles common errors gracefully:
- Transcripts disabled for the video
- No transcript available
- Video unavailable
- Network errors

## Requirements

- Python 3.6+
- youtube-transcript-api

## License

MIT License