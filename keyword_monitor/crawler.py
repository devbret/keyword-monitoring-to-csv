import logging
from datetime import datetime
from urllib.parse import urlparse, urljoin, urldefrag

import requests
from bs4 import BeautifulSoup

from .config import MAX_LINKS
from .keywords import search_keywords

logger = logging.getLogger(__name__)


def is_internal(url, base):
    return urlparse(url).netloc == urlparse(base).netloc


def is_pdf_link(url):
    return url.lower().endswith(".pdf")


def fetch_website_content(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        logger.error(f"Error fetching {url}: {e}")
        return None


def crawl_site(start_url, max_links=MAX_LINKS):
    visited = set()
    site_alerts = []

    def crawl(url):
        if len(visited) >= max_links:
            return
        if url in visited:
            return
        visited.add(url)
        logger.info(f"Crawling: {url}")

        content = fetch_website_content(url)
        if content:
            soup = BeautifulSoup(content, "html.parser")
            found_keywords = search_keywords(soup.get_text())
            if found_keywords:
                site_alerts.append(
                    {
                        "url": url,
                        "keywords": found_keywords,
                        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    }
                )

            for link in soup.find_all("a", href=True):
                href, _ = urldefrag(urljoin(url, link.get("href")))
                if (
                    is_internal(href, start_url)
                    and href not in visited
                    and not is_pdf_link(href)
                ):
                    crawl(href)

    crawl(start_url)
    return site_alerts, len(visited)
