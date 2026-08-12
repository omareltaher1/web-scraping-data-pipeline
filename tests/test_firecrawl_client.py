import requests
from unittest.mock import Mock, patch

from firecrawl_client import FireCrawlClient


@patch("firecrawl_client.requests.post")
def test_scrape_success(mock_post):

    mock_response = Mock()
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "data": {
            "markdown": "Hello World"
        }
    }

    mock_post.return_value = mock_response

    client = FireCrawlClient()

    result = client.scrape("https://example.com")

    assert result == {
        "data": {
            "markdown": "Hello World"
        }
    }

    mock_post.assert_called_once()


@patch("firecrawl_client.requests.post")
def test_scrape_http_error(mock_post):

    mock_response = Mock()

    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError(
        "500 Server Error"
    )

    mock_post.return_value = mock_response

    client = FireCrawlClient()

    try:
        client.scrape("https://example.com")
        assert False, "Expected HTTPError"
    except requests.exceptions.HTTPError as e:
        assert str(e) == "500 Server Error"


@patch("firecrawl_client.requests.post")
def test_scrape_connection_error(mock_post):

    mock_post.side_effect = requests.exceptions.ConnectionError(
        "Connection failed"
    )

    client = FireCrawlClient()

    try:
        client.scrape("https://example.com")
        assert False, "Expected ConnectionError"
    except requests.exceptions.ConnectionError as e:
        assert str(e) == "Connection failed"
