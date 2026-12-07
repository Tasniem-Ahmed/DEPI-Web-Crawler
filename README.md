# Web Crawler & Directory Discovery

## Overview

This module is part of the **DEPI Automated Vulnerability Scanner** graduation project.

It is responsible for discovering internal web pages, collecting useful web resources, and performing basic directory and path discovery using a predefined or custom wordlist.

The module provides structured scan results that can be consumed by the backend and other project components during the web security assessment process.

## Features

- Send HTTP GET requests and collect response information.
- Crawl internal pages within the target website.
- Respect configurable maximum page count and crawling depth.
- Normalize URLs and remove fragments and duplicate URLs.
- Detect HTTP redirects and restrict crawling to the target scope.
- Extract page titles and internal links.
- Extract HTML forms and their input fields.
- Extract external JavaScript file references.
- Discover directories and paths using a predefined or custom wordlist.
- Collect HTTP status codes and request errors.
- Return structured Python dictionaries suitable for JSON serialization.

## Project Structure

```text
DEPI-Web-Crawler/
├── web_scanner/
│   ├── __init__.py
│   ├── request_handler.py
│   ├── parser.py
│   ├── url_utils.py
│   ├── crawler.py
│   ├── directory_discovery.py
│   └── web_scan.py
├── requirements.txt
└── README.md
```

## Requirements

- Python 3
- Requests
- BeautifulSoup4

## Installation

Clone or download the repository.

Navigate to the project root directory:

```bash
cd DEPI-Web-Crawler
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Running the Module

The module provides an integrated web scan function that combines crawling and directory discovery.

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

To run the module directly from the project root:

```bash
python -m web_scanner.web_scan
```

This command runs the example configuration if the module includes a main execution block.

## Main Function

The main integration function is:

`run_web_scan()`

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

The `run_web_scan()` function returns a dictionary containing the target information, crawler results, directory discovery results, and a summary.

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
| `final_url` | URL associated with the HTTP response |
| `status_code` | HTTP response status code |
| `redirected_url` | Redirect destination from the Location header, if present |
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
| `found` | Initial indicator based on the HTTP response status |
| `error` | Request error, if any |

**Note:** The `found` field is an initial indicator, not definitive proof that a resource exists. Some websites return soft 404 responses or status codes such as 403 for protected resources.

## Module Responsibilities and Limitations

This module is responsible for web crawling and directory discovery.

It currently does not perform:

- SQL Injection testing.
- Cross-Site Scripting (XSS) testing.
- Vulnerability classification or severity calculation.
- Database storage.
- PDF or HTML report generation.

These responsibilities belong to other project components.

The crawler collects information that can support further vulnerability assessment, including:

- Internal URLs and page structure.
- HTML forms and input fields.
- JavaScript file references.
- Potentially accessible directories and paths.

## Security and Usage Notes

- Only scan websites for which you have explicit authorization.
- The crawler uses HTTP GET requests.
- HTML forms are inspected but not submitted.
- External redirects are not followed.
- Crawling is restricted to the target website's origin.
- Page limits, crawling depth, request timeouts, and delays help control scan activity.

## Integration

The backend can import the main scanning function:

```python
from web_scanner.web_scan import run_web_scan

results = run_web_scan("https://example.com")
```

The returned data can be consumed by the backend and passed to the appropriate project components.

The results are structured as Python dictionaries and lists and can be serialized into JSON when required.

## Project Context

This module was developed as part of the DEPI graduation project:

**Automated Vulnerability Scanner for Web & Network Assets**

The Web Crawling module focuses on web asset discovery and information collection to support the overall security assessment workflow.