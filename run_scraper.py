import json

from scraper.blog_scraper import scrape_blog
from scraper.youtube_scraper import scrape_youtube
from scraper.pubmed_scraper import scrape_pubmed
from scoring.trust_score import calculate_trust_score


blogs = [
    "https://en.wikipedia.org/wiki/Machine_learning",
    "https://en.wikipedia.org/wiki/Artificial_intelligence",
    "https://en.wikipedia.org/wiki/Data_science"
]

youtube_videos = [
    "https://www.youtube.com/watch?v=aircAruvnKk",
    "https://www.youtube.com/watch?v=ukzFI9rgwfU"
]

pubmed_id = "31452104"

results = []


for blog in blogs:
    print("Scraping blog:", blog)
    data = scrape_blog(blog)

    if data:
        data["trust_score"] = calculate_trust_score(data)
        results.append(data)


for video in youtube_videos:
    print("Scraping youtube:", video)
    data = scrape_youtube(video)

    if data:
        data["trust_score"] = calculate_trust_score(data)
        results.append(data)


print("Scraping PubMed")
data = scrape_pubmed(pubmed_id)

if data:
    data["trust_score"] = calculate_trust_score(data)
    results.append(data)


with open("output/scraped_data.json", "w") as f:
    json.dump(results, f, indent=4)


print("Scraping completed!")