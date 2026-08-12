from data_validator import validate_data


def valid_data():
    return {
        "url": "https://example.com",
        "title": "Example",
        "status_code": 200,
        "content_type": "text/html",
        "language": None,
        "content": "Hello World"
    }


def test_valid_data():
    data = valid_data()

    assert validate_data(data) is True


def test_missing_url():
    data = valid_data()
    data["url"] = ""

    assert validate_data(data) is False


def test_missing_title():
    data = valid_data()
    data["title"] = ""

    assert validate_data(data) is False


def test_missing_content():
    data = valid_data()
    data["content"] = ""

    assert validate_data(data) is False


def test_invalid_status_code():
    data = valid_data()
    data["status_code"] = 500

    assert validate_data(data) is False


def test_missing_required_field():
    data = valid_data()
    del data["title"]

    assert validate_data(data) is False
