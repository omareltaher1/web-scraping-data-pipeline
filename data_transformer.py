import re


def deduplicate_content(content):
    print("Removing Duplicate Content...")

    lines = content.split("\n")

    seen = set()
    unique_lines = []

    for line in lines:
        line = line.strip()

        if not line:
            continue

        if line not in seen:
            seen.add(line)
            unique_lines.append(line)

    return "\n".join(unique_lines)


def transform_data(data):

    print("Transforming Data...")

    content = data["data"]["markdown"]

    # Remove images
    content = re.sub(
        r'!\[.*?\]\(.*?\)',
        '',
        content,
        flags=re.DOTALL
    )

    # Remove video fallback text
    content = re.sub(
        r'Your browser does not support the video tag\.',
        '',
        content
    )

    # Convert Markdown links to text only
    content = re.sub(
        r'\[(.*?)\]\((.*?)\)',
        r'\1',
        content,
        flags=re.DOTALL
    )

    # Remove unnecessary backslashes
    content = re.sub(
        r'\\+',
        '',
        content
    )

    # Remove horizontal rules
    content = re.sub(
        r'^\s*-{3,}\s*$',
        '',
        content,
        flags=re.MULTILINE
    )

    # Normalize new lines
    content = re.sub(
        r'\n+',
        '\n',
        content
    )

    content = content.strip()
    content = deduplicate_content(content)
    transformed_data = {
        "url": data["data"]["metadata"]["sourceURL"],
        "title": data["data"]["metadata"]["title"],
        "status_code": data["data"]["metadata"]["statusCode"],
        "content_type": data["data"]["metadata"]["contentType"],
        "language": data["data"]["metadata"].get("language"),
        "content": content
    }

    return transformed_data
