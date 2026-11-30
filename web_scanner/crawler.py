import time 
from collections import deque

from web_scanner.request_handler import fetch_page
from web_scanner.parser import parse_html, extract_links, extract_page_title, extract_forms, extract_javascript_files
from web_scanner.url_utils import resolve_url, is_internal_url, normalize_url


def crawl_website(target_url, max_pages=50, max_depth=3, timeout=10, delay=1):
    """
    Crawl internal pages starting from the target URL.
    Respect the maximum number of pages and crawling depth.
    """

    target_url = normalize_url(target_url)
    if target_url is None:
        raise ValueError("Invalid target URL")

    queue = deque()
    visited_urls = set()
    queued_urls = set()
    discovered_urls = set()

    # Final output
    crawl_results = {
        "target_url" : target_url,
        "pages" : [],
        "discovered_urls" : []
    }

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
        redirected_url = page_data["redirected_url"]
        is_redirect = page_data["status_code"] in (301, 302, 303, 307, 308)
        
        page_result = {
            "url" : current_url,
            "final_url" : page_data["final_url"],
            "status_code" : page_data["status_code"],
            "redirected_url" : redirected_url,
            "is_redirected" : is_redirect,
            "title" : None,
            "links" : [],
            "forms" : [],
            "javascript_files" : [],
            "error" : page_data["error"]
        }
        crawl_results["pages"].append(page_result)

        # Handle HTTP redirects
        if is_redirect:
            absolute_redirect_url = resolve_url(redirected_url, current_url)
            if absolute_redirect_url is None:
                continue
            if not is_internal_url(absolute_redirect_url, target_url):
                continue
            discovered_urls.add(absolute_redirect_url)
            if current_depth < max_depth:
                if (
                    absolute_redirect_url not in visited_urls
                    and absolute_redirect_url not in queued_urls
                ):
                    queue.append((absolute_redirect_url, current_depth+1))
                    queued_urls.add(absolute_redirect_url)
            continue

        if not page_data["ok"] or not page_data["body"]:
            continue

        content_type = page_data["content_type"] or ""
        if content_type and "html" not in content_type.lower():
            continue

        parsed_html = parse_html(page_data["body"])

        page_result["title"] = extract_page_title(parsed_html)
        page_result["forms"] = extract_forms(parsed_html)
        page_result["javascript_files"] = extract_javascript_files(parsed_html)
        
        extracted_links = extract_links(parsed_html)

        for link_info in extracted_links:
            absolute_url = resolve_url(link_info["url"], current_url)

            if absolute_url is None:
                continue
            if not is_internal_url(absolute_url, target_url):
                continue

            page_result["links"].append(absolute_url)
            discovered_urls.add(absolute_url)

            if current_depth >= max_depth:
                continue

            if absolute_url not in visited_urls and absolute_url not in queued_urls:
                queue.append((absolute_url, current_depth + 1))
                queued_urls.add(absolute_url)
    
    crawl_results["discovered_urls"] = sorted(discovered_urls)
    return crawl_results
