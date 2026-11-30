from urllib.parse import urljoin, urlsplit, urlunsplit

def normalize_url(url):
    """
    - Remove fragments.
    - Convert default ports.
    - Add / when the path is empty.
    - Preserve query parameters.
    """
    
    if not isinstance(url, str) or not url.strip():
        return None
    
    try:
        parsed_url = urlsplit(url.strip())

        scheme = parsed_url.scheme.lower()
        hostname = parsed_url.hostname
        # Allow only http, https links.
        if scheme not in ("http", "https") or not hostname:
            return None
        # Rejcet URLs contain username or passwords.
        if parsed_url.username is not None or parsed_url.password is not None:
            return None

        # normalize hostname
        hostname = hostname.lower()

        port = parsed_url.port
        # Remove defaulr ports.
        if ( scheme == "http" and port == 80) or \
        ( scheme == "https" and port == 443):
            port = None

        # IPv6 ex.https://[2001:db8::1]:8080/
        if ":" in hostname:
            hostname = f"[{hostname}]"

        # rebuild after normalizing
        if port is not None:
            network_location = f"{hostname}:{port}"
        else:
            network_location = hostname

        # Use / when there is no path
        path = parsed_url.path or "/"

        normalized_url = urlunsplit((
            scheme, 
            network_location,
            path,
            parsed_url.query,
            "" # to remove fragment
        ))
        return normalized_url

    except ValueError:
        return None


def resolve_url(link_url, base_url):
    if not isinstance(link_url, str) or not link_url.strip():
        return None
    normalized_base_url = normalize_url(base_url)
    if normalized_base_url is None:
        return None
    # convert a relative URL into an absolute then normalize it
    try:
        absolute_url = urljoin(normalized_base_url, link_url.strip())
        return normalize_url(absolute_url)
    except ValueError:
        return None


def is_internal_url(url, target_url):
    """
    Check wheather a URL belongs to same origin as the target ()
    - same scheme.
    - same hostname.
    - same port.
    """
    normalized_url = normalize_url(url)
    normalized_target = normalize_url(target_url)

    if normalized_url is None or normalized_target is None:
        return False
    parsed_url = urlsplit(normalized_url)
    parsed_target = urlsplit(normalized_target)
    #compare origin
    return (
        parsed_url.scheme == parsed_target.scheme
        and parsed_url.hostname == parsed_target.hostname
        and parsed_url.port == parsed_target.port
    )


def remove_duplicate_urls(urls, base_url=None):
    # Normalize URLs and remove duplicates.
    # if base_url is provided, relative urls are resolved first.
    # Invalid URLs are skipped.

    unique_urls = []
    visited_urls = set()

    for url in urls:
        if base_url is not None:
            normalized_url = resolve_url(url, base_url)
        else:
            normalized_url = normalize_url(url)
        
        if normalized_url is None:
            continue

        if normalized_url not in visited_urls:
            visited_urls.add(normalized_url)
            unique_urls.append(normalized_url)
    return unique_urls

