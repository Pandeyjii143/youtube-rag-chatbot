from urllib.parse import urlparse, parse_qs

from youtube_transcript_api import (
    YouTubeTranscriptApi,
    TranscriptsDisabled,
    NoTranscriptFound
)


def extract_video_id(url):
    """
    Extract the video ID from a YouTube URL.
    """

    parsed_url = urlparse(url)

    # Example:
    # https://www.youtube.com/watch?v=Gfr50f6ZBvo

    if parsed_url.hostname in [
        "www.youtube.com",
        "youtube.com"
    ]:

        return parse_qs(
            parsed_url.query
        ).get("v", [None])[0]


    # Example:
    # https://youtu.be/Gfr50f6ZBvo

    elif parsed_url.hostname == "youtu.be":

        return parsed_url.path.lstrip("/")


    return None


def get_transcript(video_id):
    """
    Get the best available transcript.

    Priority:
    English → Hindi → Bengali → Any available language
    """

    api = YouTubeTranscriptApi()

    try:

        # Get available transcripts
        transcript_list = api.list(
            video_id
        )

        available_transcripts = list(
            transcript_list
        )


        if not available_transcripts:

            raise Exception(
                "No transcript is available for this video."
            )


        # Preferred languages
        preferred_languages = [
            "en",
            "hi",
            "bn"
        ]


        selected_transcript = None


        # Find preferred language
        for language in preferred_languages:

            for transcript in available_transcripts:

                if transcript.language_code == language:

                    selected_transcript = transcript

                    break


            if selected_transcript:

                break


        # If preferred languages aren't available,
        # use the first available transcript
        if selected_transcript is None:

            selected_transcript = (
                available_transcripts[0]
            )


        # Fetch transcript
        fetched_transcript = (
            selected_transcript.fetch()
        )


        # Convert to plain text
        transcript_text = " ".join(
            chunk.text
            for chunk in fetched_transcript
        )


        return (
            transcript_text,
            selected_transcript.language
        )


    except TranscriptsDisabled:

        raise Exception(
            "Transcripts are disabled for this video."
        )


    except NoTranscriptFound:

        raise Exception(
            "No transcript was found for this video."
        )