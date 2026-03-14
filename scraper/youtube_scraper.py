from youtube_transcript_api import YouTubeTranscriptApi

from utils.chunking import chunk_text
from utils.tagging import tag_topics


def get_video_id(url):
    return url.split("v=")[1]


def scrape_youtube(url):

    try:
        video_id = get_video_id(url)

        transcript = YouTubeTranscriptApi().fetch(video_id)

        text = " ".join([t.text for t in transcript])

        chunks = chunk_text(text)

        tags = tag_topics(text)

        return {
            "source_url": url,
            "source_type": "youtube",
            "author": "",
            "published_date": "",
            "language": "en",
            "region": "global",
            "topic_tags": tags,
            "trust_score": None,
            "content_chunks": chunks
        }

    except Exception as e:
        print("YouTube failed:", e)
        return None