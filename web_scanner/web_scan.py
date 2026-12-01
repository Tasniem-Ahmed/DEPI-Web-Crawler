from web_scanner.crawler import crawl_website
from web_scanner.directory_discovery import discover_directories
from web_scanner.url_utils import normalize_url

def run_web_scan(target_url, max_pages=50, max_depth=3, timeout=10, delay=1, wordlist=None, run_directory_discovery=True):
    target_url = normalize_url(target_url)
    if target_url is None:
        raise ValueError("Invalid target URL")

    crawl_results = crawl_website(target_url=target_url, max_pages=max_pages, max_depth=max_depth, timeout=timeout, delay=delay)

    if run_directory_discovery:
        directory_results = discover_directories(target_url=target_url, wordlist=wordlist, timeout=timeout, delay=delay)
    else:
        directory_results = []

    scan_results = {
        "target_url" : target_url,
        "crawler" : crawl_results,
        "directory_discovery" : {
            "enabled" : run_directory_discovery,
            "results" : directory_results
        },
        "summary" : {
            "pages_crawled" : len(crawl_results["pages"]),
            "urls_discovered" : len(crawl_results["discovered_urls"]),
            "directories_tested" : len(directory_results)
        }
    }
    return scan_results
