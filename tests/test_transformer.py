from data_transformer import transform_data


def test_transform_markdown_content():

    data = {
        "data": {
            "markdown": "Hello\n\n[Google](https://google.com)",
            "metadata": {
                "sourceURL": "https://example.com",
                "title": "Example",
                "statusCode": 200,
                "contentType": "text/html"
            }
        }
    }

    result = transform_data(data)

    assert result["content"] == "Hello\nGoogle"
    assert result["language"] is None


def test_remove_images_and_video_text():

    data = {
        "data": {
            "markdown": (
                "Hello\n"
                "![image](https://example.com/image.png)\n"
                "Your browser does not support the video tag.\n"
                "World"
            ),
            "metadata": {
                "sourceURL": "https://example.com",
                "title": "Example",
                "statusCode": 200,
                "contentType": "text/html"
            }
        }
    }

    result = transform_data(data)

    assert "image" not in result["content"]
    assert "Your browser does not support the video tag." not in result["content"]
    assert result["content"] == "Hello\nWorld"


def test_remove_duplicate_lines():

    data = {
        "data": {
            "markdown": "Hello\nHello\nWorld\nWorld",
            "metadata": {
                "sourceURL": "https://example.com",
                "title": "Example",
                "statusCode": 200,
                "contentType": "text/html"
            }
        }
    }

    result = transform_data(data)

    assert result["content"] == "Hello\nWorld"
