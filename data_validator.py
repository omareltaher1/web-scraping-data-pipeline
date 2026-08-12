def validate_data(data):

    print("Validating Data...")

    required_fields = [
        "url",
        "title",
        "status_code",
        "content_type",
        "language",
        "content"
    ]

    # Check required fields
    for field in required_fields:
        if field not in data:
            print(f"Validation Failed: Missing field '{field}'")
            return False

    # Check URL
    if not isinstance(data["url"], str) or not data["url"].strip():
        print("Validation Failed: URL must be a non-empty string")
        return False

    # Check title
    if not isinstance(data["title"], str) or not data["title"].strip():
        print("Validation Failed: Title must be a non-empty string")
        return False

    # Check status code
    if not isinstance(data["status_code"], int):
        print("Validation Failed: Status code must be an integer")
        return False

    if data["status_code"] != 200:
        print(
            f"Validation Failed: Status code is "
            f"{data['status_code']}"
        )
        return False

    # Check content type
    if not isinstance(data["content_type"], str):
        print("Validation Failed: Content type must be a string")
        return False

    # Check language
    if data["language"] is not None and not isinstance(data["language"], str):
        print("Validation Failed: Language must be a string or None")
        return False

    # Check content
    if not isinstance(data["content"], str) or not data["content"].strip():
        print("Validation Failed: Content must be a non-empty string")
        return False

    print("Validation Passed!")
    return True
