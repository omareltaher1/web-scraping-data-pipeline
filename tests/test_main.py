from unittest.mock import patch

from main import main


@patch("main.save_result")
@patch("main.validate_data")
@patch("main.transform_data")
@patch("main.client.scrape")
def test_main_success(
    mock_scrape,
    mock_transform,
    mock_validate,
    mock_save
):
    mock_scrape.return_value = {
        "data": {
            "markdown": "Hello"
        }
    }

    transformed_data = {
        "url": "https://example.com",
        "title": "Example",
        "status_code": 200,
        "content_type": "text/html",
        "language": "en",
        "content": "Hello"
    }

    mock_transform.return_value = transformed_data
    mock_validate.return_value = True

    with patch("main.websites", ["https://example.com"]):
        main()

    mock_scrape.assert_called_once_with("https://example.com")
    mock_transform.assert_called_once()
    mock_validate.assert_called_once_with(transformed_data)
    mock_save.assert_called_once()


@patch("main.logging.error")
@patch("main.save_result")
@patch("main.validate_data")
@patch("main.transform_data")
@patch("main.client.scrape")
def test_main_scrape_returns_none(
    mock_scrape,
    mock_transform,
    mock_validate,
    mock_save,
    mock_log_error
):
    mock_scrape.return_value = None

    with patch("main.websites", ["https://example.com"]):
        main()

    mock_log_error.assert_called_once_with(
        "Failed to scrape https://example.com"
    )

    mock_transform.assert_not_called()
    mock_validate.assert_not_called()
    mock_save.assert_not_called()


@patch("main.save_result")
@patch("main.validate_data")
@patch("main.transform_data")
@patch("main.client.scrape")
def test_main_validation_fails(
    mock_scrape,
    mock_transform,
    mock_validate,
    mock_save
):
    mock_scrape.return_value = {
        "data": {
            "markdown": "Hello"
        }
    }

    transformed_data = {
        "url": "https://example.com",
        "title": "Example",
        "status_code": 200,
        "content_type": "text/html",
        "language": "en",
        "content": "Hello"
    }

    mock_transform.return_value = transformed_data
    mock_validate.return_value = False

    with patch("main.websites", ["https://example.com"]):
        main()

    mock_scrape.assert_called_once_with("https://example.com")
    mock_transform.assert_called_once_with(mock_scrape.return_value)
    mock_validate.assert_called_once_with(transformed_data)
    mock_save.assert_not_called()


@patch("main.logging.error")
@patch("main.client.scrape")
def test_main_handles_exception(mock_scrape, mock_log_error):
    mock_scrape.side_effect = Exception("Test Error")

    with patch("main.websites", ["https://example.com"]):
        main()

    mock_log_error.assert_called_once_with(
        "Error processing https://example.com: Test Error"
    )


@patch("main.save_result")
@patch("main.validate_data")
@patch("main.transform_data")
@patch("main.client.scrape")
def test_main_continues_after_exception(
    mock_scrape,
    mock_transform,
    mock_validate,
    mock_save
):
    websites = [
        "https://failed.com",
        "https://success.com"
    ]

    mock_scrape.side_effect = [
        Exception("Test Error"),
        {"data": {"markdown": "Hello"}}
    ]

    transformed_data = {
        "url": "https://success.com",
        "title": "Success",
        "status_code": 200,
        "content_type": "text/html",
        "language": "en",
        "content": "Hello"
    }

    mock_transform.return_value = transformed_data
    mock_validate.return_value = True

    with patch("main.websites", websites):
        main()

    assert mock_scrape.call_count == 2

    mock_transform.assert_called_once()
    mock_validate.assert_called_once_with(transformed_data)
    mock_save.assert_called_once()
