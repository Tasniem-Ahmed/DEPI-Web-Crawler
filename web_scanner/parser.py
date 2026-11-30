from bs4 import BeautifulSoup

def parse_html(html_content):
    # Convert HTML content into a BeautifulSoup object
    parsed_html = BeautifulSoup(html_content, "html.parser")
    return parsed_html

def extract_page_title(parsed_html):
    # Extract page Title
    if parsed_html.title:
        return parsed_html.title.get_text(strip=True)
    return None

def extract_links(parsed_html):
    # Extract all links 
    extracted_links = []
    for link in parsed_html.find_all("a", href=True):
        link_information = {
            "url" : link.get("href"),
            "text" : link.get_text(strip=True)
        }
        extracted_links.append(link_information)
    return extracted_links

def extract_forms(parsed_html):
    # Extract forms and their input fields
    extracted_forms = []
    for element in parsed_html.find_all("form"):
        extracted_inputs = []
        for input in element.find_all("input"):
            input_information = {
                "name" : input.get("name"),
                "type" : input.get("type", "text"),
                "value" : input.get("value"),
                "required" : input.has_attr("required")
            }
            extracted_inputs.append(input_information)
        form_information = {
            "action" : element.get("action"),
            "method" : element.get("method"),
            "inputs" : extracted_inputs
        }
        extracted_forms.append(form_information)
    return extracted_forms

def extract_javascript_files(parsed_html):
    # Extract Javascript files from script tag
    javascript_files = []
    for script in parsed_html.find_all("script", src=True):
        javascript_files.append(script.get("src"))
    return javascript_files


