# Data Scraping Assignment Report

## Introduction

This project implements a multi-source data scraping system capable of extracting information from blogs, YouTube videos, and PubMed research articles. The goal is to collect structured information from multiple sources and evaluate the credibility of the data using a trust scoring algorithm.

## Data Sources

The scraper collects information from three main sources:

1. Blogs / Web Articles (Wikipedia pages used for testing)
2. YouTube videos (transcripts)
3. PubMed research papers

Each source is processed using a dedicated scraper module.

## Data Processing

After scraping the raw content, the system performs several processing steps:

* Language detection to identify the content language.
* Topic tagging to extract important keywords.
* Content chunking to divide large text into smaller segments.
* Metadata extraction such as author, publication date, and source type.

The processed information is stored in a structured JSON format.

## Trust Score System

To evaluate the reliability of each source, a trust score algorithm is implemented. The score ranges from 0 to 1 and is calculated using the following factors:

* Author credibility
* Citation count
* Domain authority
* Content recency
* Disclaimer presence

Each factor contributes to the final score using weighted averages.

## Edge Case Handling

The system also accounts for potential edge cases such as:

* Missing author information
* Missing publication dates
* Large article sizes
* Different content formats across sources

## Conclusion

The project successfully demonstrates a scalable multi-source data scraping pipeline. By combining data extraction, processing, and credibility scoring, the system produces structured datasets suitable for further analysis or machine learning applications.
