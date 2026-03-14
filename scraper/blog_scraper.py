import requests
from bs4 import BeautifulSoup

from utils.chunking import chunk_text
from utils.tagging import tag_topics


def scrape_blog(url):

    try:
        response = requests.get(url)

        soup = BeautifulSoup(response.text, "html.parser")

        paragraphs = soup.find_all("p")

        text = " ".join(p.get_text() for p in paragraphs)

        chunks = chunk_text(text)

        tags = tag_topics(text)

        return {
            "source_url": url,
            "source_type": "blog",
            "author": [],
            "published_date": "",
            "language": "en",
            "region": "global",
            "topic_tags": tags,
            "trust_score": None,
            "content_chunks": chunks
        }

    except Exception as e:
        print("Blog failed:", e)
        return None