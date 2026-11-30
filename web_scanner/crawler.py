import time 
from collections import deque

from web_scanner.request_handler import fetch_page
from web_scanner.parser import parse_html, extract_links
from web_scanner.url_utils import resolve_url, is_internal_url


def crawl_website(target_url, max_pages=50, max_depth=3, timeout=10, delay=1):
    """
    Crawl internal pages starting from the target URL.
    Respect the maximum number of pages and crawling depth.
    """

    queue = deque()
    visited_urls = set()
    queued_urls = set()

    queue.append((target_url, 0))
    queued_urls.add(target_url)

    while queue and len(visited_urls) < max_pages:
        current_url, current_depth = queue.popleft()

        if current_url in visited_urls:
            continue

        if visited_urls:
            time.sleep(delay)

        visited_urls.add(current_url)

        page_data = fetch_page(current_url, timeout=timeout)

        if not page_data["ok"] or not page_data["body"]:
            continue

        parsed_html = parse_html(page_data["body"])
        extracted_links = extract_links(parsed_html)

        if current_depth >= max_depth:
            continue

        for link_info in extracted_links:
            absolute_url = resolve_url(link_info["url"], current_url)

            if absolute_url is None:
                continue
            if not is_internal_url(absolute_url, target_url):
                continue

            if absolute_url not in visited_urls and absolute_url not in queued_urls:
                queue.append((absolute_url, current_depth + 1))
                queued_urls.add(absolute_url)

    return visited_urls
