import requests

def fetch_page(url, timeout=10):
    # Send an HTTP GET request and return the response information
    try:
        response = requests.get(url, timeout=timeout, allow_redirects=False)
        return{
            "url" : url,
            "final_url" : response.url,
            "status_code" : response.status_code,
            "ok" : response.ok,
            "content_type" : response.headers.get("Content-Type"),
            "redirected_url" :response.headers.get("Location"),
            "body" : response.text,
            "error" : None
        }
    # 3 Types of errors: Timeout, ConnectionError, RequestException
    except requests.exceptions.Timeout:
        return{
            "url" : url,
            "final_url" : None,
            "status_code" : None,
            "ok" : False,
            "content_type" : None,
            "redirected_url" : None,
            "body" : None,
            "error" : "Request timed out"
        }
    except requests.exceptions.ConnectionError:
        return{
            "url" : url,
            "final_url" : None,
            "status_code" : None,
            "ok" : False,
            "content_type" : None,
            "redirected_url" : None,
            "body" : None,
            "error" : "Connection error"
        }
    except requests.exceptions.RequestException as error:
        return{
            "url" : url,
            "final_url" : None,
            "status_code" : None,
            "ok" : False,
            "content_type" : None,
            "redirected_url" : None,
            "body" : None,
            "error" : str(error)
        }
