# Multi-Source Data Scraper with Trust Scoring

## Overview

This project implements a **multi-source data scraping system** that collects information from different types of sources and evaluates their reliability using a **trust score algorithm**.

The system extracts content from:

* Blogs / Web Articles
* YouTube video transcripts
* PubMed research papers

All scraped data is processed, structured, and saved into a **standardized JSON dataset**.

---

## Features

* Multi-source scraping pipeline
* Blog content extraction
* YouTube transcript scraping
* PubMed research article retrieval
* Language detection
* Topic keyword tagging
* Content chunking for long documents
* Trust score calculation for source reliability
* Structured JSON dataset output

---

## Project Structure

```
Project
│
├── scraper
│   ├── blog_scraper.py
│   ├── youtube_scraper.py
│   └── pubmed_scraper.py
│
├── utils
│   ├── chunking.py
│   └── tagging.py
│
├── scoring
│   └── trust_score.py
│
├── output
│   └── scraped_data.json
│
├── run_scraper.py
└── requirements.txt
```

---

## Installation

Clone the repository and install dependencies:

```
pip install -r requirements.txt
```

---

## Running the Project

Execute the scraper using:

```
python3 run_scraper.py
```

The scraped dataset will be saved in:

```
output/scraped_data.json
```

---

## Output Format

Example JSON structure:

```json
{
 "source_url": "...",
 "source_type": "blog",
 "author": "unknown",
 "published_date": "unknown",
 "language": "en",
 "region": "global",
 "topic_tags": ["machine","learning","data"],
 "trust_score": 0.74,
 "content_chunks": ["text chunk 1", "text chunk 2"]
}
```

---

## Trust Score Algorithm

The trust score ranges from **0 to 1** and is calculated using:

* Author credibility
* Citation count
* Domain authority
* Recency of content
* Medical disclaimer presence

Weighted scoring ensures reliable sources receive higher trust values.

---

## Technologies Used

* Python
* BeautifulSoup
* Newspaper3k
* YouTube Transcript API
* Requests
* LangDetect

---

## Applications

This project can be used for:

* AI dataset preparation
* Content credibility evaluation
* Knowledge aggregation systems
* Research data pipelines

---

## Author

Data Scraping Assignment Project
