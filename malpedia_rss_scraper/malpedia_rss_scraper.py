import logging
from typing import List, Optional

import feedparser
import requests
from bs4 import BeautifulSoup


def get_primary_link(url: str) -> Optional[str]:
    try:
        response = requests.get(url)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, 'html.parser')
        specific_link = soup.find('a', string="Open article directly")
        return specific_link['href'] if specific_link else None
    except requests.RequestException as e:
        logging.error(f"Error fetching primary link: {e}")
        return None


def get_latest_articles() -> List[str]:
    feed_url = "https://malpedia.caad.fkie.fraunhofer.de/feeds/rss/latest"
    feed = feedparser.parse(feed_url)
    blog_urls = []

    for entry in feed.entries:
        source = get_primary_link(entry.link)
        blog_urls.append(source)
    
    return blog_urls
