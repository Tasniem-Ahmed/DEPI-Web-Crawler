
import time
from urllib.parse import urljoin

from web_scanner.request_handler import fetch_page
from web_scanner.url_utils import normalize_url, resolve_url, is_internal_url


DEFAULT_WORDLIST = [
    "admin",
    "login",
    "robots.txt",
    "sitemap.xml",
    "backup",
    "uploads",
    "api",
    "dashboard"
]


def discover_directories(target_url, wordlist=None, timeout=10, delay=1):
    target_url = normalize_url(target_url)

    if target_url is None:
        raise ValueError("Invalid target URL")

    if wordlist is None:
        wordlist = DEFAULT_WORDLIST

    discovered_paths = []
    tested_urls = set()

    for path in wordlist:
        path_url = urljoin(target_url, path)
        path_url = normalize_url(path_url)
        path_url = resolve_url(path, target_url)

        if path_url is None:
            continue
        if not is_internal_url(path_url, target_url):
            continue
        if path_url in tested_urls:
            continue

        tested_urls.add(path_url)

        if len(tested_urls) > 1:
            time.sleep(delay)

        page_data = fetch_page(path_url, timeout=timeout)

        path_result = {
            "path": path,
            "url": path_url,
            "status_code": page_data["status_code"],
            "found": (
                page_data["status_code"] is not None
                and page_data["status_code"] != 404
            ),
            "error": page_data["error"]
        }
        discovered_paths.append(path_result)
    return discovered_paths



if __name__ == "__main__":

    results = discover_directories(
        "https://httpbin.org/",
        wordlist=[
            "html",
            "json",
            "status/404",
            "anything/admin",
            "html"
        ],
        timeout=10,
        delay=1
    )

    print("\nDirectory Discovery Results:")

    for result in results:
        print(
            "Path:", result["path"],
            "| Status:", result["status_code"],
            "| Found:", result["found"],
            "| Error:", result["error"]
        )

    print("\nTotal Tested:", len(results))
