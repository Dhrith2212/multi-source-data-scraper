import ssl
from Bio import Entrez

from utils.chunking import chunk_text
from utils.tagging import tag_topics

# Fix SSL certificate issue (common on macOS)
ssl._create_default_https_context = ssl._create_unverified_context

# Required by PubMed API
Entrez.email = "your_email@example.com"


def scrape_pubmed(pubmed_id):

    try:
        # Fetch article data from PubMed
        handle = Entrez.efetch(db="pubmed", id=pubmed_id, retmode="xml")

        records = Entrez.read(handle)

        article = records["PubmedArticle"][0]

        title = article["MedlineCitation"]["Article"]["ArticleTitle"]

        abstract = ""

        if "Abstract" in article["MedlineCitation"]["Article"]:

            abstract_parts = article["MedlineCitation"]["Article"]["Abstract"]["AbstractText"]

            abstract = " ".join(str(a) for a in abstract_parts)

        text = title + " " + abstract

        # Process text
        chunks = chunk_text(text)

        tags = tag_topics(text)

        return {
            "source_url": f"https://pubmed.ncbi.nlm.nih.gov/{pubmed_id}/",
            "source_type": "pubmed",
            "author": [],
            "published_date": "",
            "language": "en",
            "region": "global",
            "topic_tags": tags,
            "trust_score": None,
            "content_chunks": chunks
        }

    except Exception as e:

        print("PubMed failed:", e)

        return None