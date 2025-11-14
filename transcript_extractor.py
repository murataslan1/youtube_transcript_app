#!/usr/bin/env python3
"""
YouTube Transcript Extractor
A simple tool to extract transcripts from YouTube videos.
"""

import sys
import argparse
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import (
    TranscriptsDisabled,
    NoTranscriptFound,
    VideoUnavailable
)


def extract_video_id(url):
    """
    Extract video ID from various YouTube URL formats.

    Args:
        url: YouTube URL or video ID

    Returns:
        Video ID string
    """
    if 'youtube.com/watch?v=' in url:
        return url.split('watch?v=')[1].split('&')[0]
    elif 'youtu.be/' in url:
        return url.split('youtu.be/')[1].split('?')[0]
    else:
        # Assume it's already a video ID
        return url


def get_transcript(video_id, languages=None):
    """
    Get transcript for a YouTube video.

    Args:
        video_id: YouTube video ID
        languages: List of preferred language codes (e.g., ['en', 'es'])

    Returns:
        List of transcript segments
    """
    try:
        api = YouTubeTranscriptApi()
        if languages:
            fetched_transcript = api.fetch(video_id, languages=languages)
        else:
            fetched_transcript = api.fetch(video_id, languages=['en'])
        return fetched_transcript.segments
    except TranscriptsDisabled:
        raise Exception(f"Transcripts are disabled for video: {video_id}")
    except NoTranscriptFound:
        raise Exception(f"No transcript found for video: {video_id}")
    except VideoUnavailable:
        raise Exception(f"Video unavailable: {video_id}")
    except Exception as e:
        raise Exception(f"Error retrieving transcript: {str(e)}")


def format_transcript(transcript, format_type='text'):
    """
    Format transcript data.

    Args:
        transcript: List of transcript segments
        format_type: Output format ('text', 'detailed', 'json')

    Returns:
        Formatted transcript string
    """
    if format_type == 'text':
        return ' '.join([segment['text'] for segment in transcript])
    elif format_type == 'detailed':
        output = []
        for segment in transcript:
            time_str = f"[{segment['start']:.2f}s]"
            output.append(f"{time_str} {segment['text']}")
        return '\n'.join(output)
    elif format_type == 'json':
        import json
        return json.dumps(transcript, indent=2)
    else:
        raise ValueError(f"Unknown format type: {format_type}")


def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description='Extract transcripts from YouTube videos',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s dQw4w9WgXcQ --format detailed
  %(prog)s https://youtu.be/dQw4w9WgXcQ --language en es
  %(prog)s dQw4w9WgXcQ --output transcript.txt
        '''
    )

    parser.add_argument(
        'video',
        help='YouTube video URL or video ID'
    )

    parser.add_argument(
        '-f', '--format',
        choices=['text', 'detailed', 'json'],
        default='text',
        help='Output format (default: text)'
    )

    parser.add_argument(
        '-l', '--language',
        nargs='+',
        help='Preferred language codes (e.g., en es fr)'
    )

    parser.add_argument(
        '-o', '--output',
        help='Output file path (default: print to stdout)'
    )

    args = parser.parse_args()

    try:
        # Extract video ID
        video_id = extract_video_id(args.video)
        print(f"Extracting transcript for video: {video_id}", file=sys.stderr)

        # Get transcript
        transcript = get_transcript(video_id, languages=args.language)

        # Format transcript
        formatted_output = format_transcript(transcript, format_type=args.format)

        # Output result
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(formatted_output)
            print(f"Transcript saved to: {args.output}", file=sys.stderr)
        else:
            print(formatted_output)

        print(f"\nSuccess! Extracted {len(transcript)} transcript segments.", file=sys.stderr)

    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
