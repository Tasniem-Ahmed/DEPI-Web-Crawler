# Web Crawler & Directory Discovery

## Overview

This module is part of the DEPI Automated Vulnerability Scanner project.

It is responsible for discovering internal web pages, extracting useful web resources, and testing paths using a predefined or custom wordlist.

The module provides structured results that can be consumed by the backend and other project components.

## Features

- Send HTTP GET requests and collect response information.
- Crawl internal pages within the target website.
- Respect configurable maximum page count and crawling depth.
- Normalize URLs and remove fragments and duplicate URLs.
- Identify and handle HTTP redirects.
- Follow internal redirects while ignoring external redirects.
- Extract page titles and internal links.
- Extract HTML forms and their input fields.
- Extract external JavaScript file references.
- Discover directories and paths using a wordlist.
- Collect HTTP status codes and request errors.
- Return structured Python dictionaries suitable for JSON serialization.

## Project Structure

```text
web_scanner/
├── __init__.py
├── request_handler.py
├── parser.py
├── url_utils.py
├── crawler.py
├── directory_discovery.py
└── web_scan.py

requirements.txt
README.md
```

## Requirements

- Python 3
- Requests
- BeautifulSoup4

## Installation

Clone or download the project repository.

Navigate to the project root directory:

```bash
cd DEPI-Vulnerability-Scanner
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Module

Run the integrated web scan from the project root:

```bash
python -m web_scanner.web_scan
```

This runs the crawler and directory discovery using the example configuration in `web_scan.py`.

## Using the Module in Python

The main integration function is `run_web_scan()`.

Example:

```python
from web_scanner.web_scan import run_web_scan

results = run_web_scan(
    target_url="https://example.com",
    max_pages=50,
    max_depth=3,
    timeout=10,
    delay=1,
    wordlist=["admin", "login", "robots.txt"],
    run_directory_discovery=True
)
```

### Function Parameters

| Parameter | Default | Description |
|---|---|---|
| `target_url` | Required | Website URL to scan |
| `max_pages` | 50 | Maximum number of pages to crawl |
| `max_depth` | 3 | Maximum crawling depth |
| `timeout` | 10 | HTTP request timeout in seconds |
| `delay` | 1 | Delay between requests in seconds |
| `wordlist` | `None` | Custom list of paths for directory discovery |
| `run_directory_discovery` | `True` | Enable or disable directory discovery |

When `wordlist` is not provided, the module uses its default wordlist.

## Output Structure

`run_web_scan()` returns a dictionary containing three main sections:

```python
{
    "target_url": "...",

    "crawler": {
        "target_url": "...",
        "pages": [],
        "discovered_urls": []
    },

    "directory_discovery": {
        "enabled": True,
        "results": []
    },

    "summary": {
        "pages_crawled": 0,
        "urls_discovered": 0,
        "directories_tested": 0
    }
}
```

### Crawler Page Information

Each page result contains:

| Field | Description |
|---|---|
| `url` | Requested page URL |
| `final_url` | URL that received the HTTP response |
| `status_code` | HTTP response status code |
| `redirected_url` | Redirect destination from the Location header |
| `is_redirected` | Indicates whether the response is a redirect |
| `title` | Extracted page title |
| `links` | Discovered internal links |
| `forms` | Extracted HTML forms and input fields |
| `javascript_files` | JavaScript file references |
| `error` | Request error, if any |

### Directory Discovery Results

Each tested path contains:

| Field | Description |
|---|---|
| `path` | Wordlist entry |
| `url` | Full URL tested |
| `status_code` | HTTP response status code |
| `found` | True when a response status exists and is not 404 |
| `error` | Request error, if any |

**Note:** `found` is an initial indicator, not definitive proof that a resource exists. Some websites return soft 404 responses or status codes such as 403 for protected resources.

## Module Responsibilities and Limitations

This module is responsible for web crawling and directory discovery.

It does not currently perform:

- SQL Injection testing.
- Cross-Site Scripting (XSS) testing.
- Vulnerability classification or severity calculation.
- Database storage.
- PDF or HTML report generation.

These responsibilities belong to other project components.

The crawler extracts information that can be used by the vulnerability testing module, such as links, forms, input fields, and JavaScript references.

## Security and Usage Notes

- Only scan websites for which you have explicit authorization.
- The crawler uses HTTP GET requests.
- HTML forms are inspected but not submitted.
- External redirects are not followed.
- Crawling is restricted to the target website's origin.
- Page limits, crawling depth, request timeouts, and delays help control scan activity.

## Integration

Import the main function into the backend:

```python
from web_scanner.web_scan import run_web_scan

results = run_web_scan("https://example.com")
```

The backend can consume the returned dictionary and pass the collected information to the appropriate project components.

The returned data is structured as Python dictionaries and lists and can be serialized into JSON when needed.
