from urllib.parse import urlparse


def generate_filename(url):
    parsed_url = urlparse(url)

    hostname = parsed_url.hostname

    if not hostname:
        raise ValueError(f"Invalid URL: {url}")

    hostname = hostname.replace("www.", "")

    domain = hostname.split(".")[0]

    return f"{domain}.json"
