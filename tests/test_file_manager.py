import json

from file_manager import save_result


def test_save_result(tmp_path, monkeypatch):

    monkeypatch.chdir(tmp_path)

    data = {
        "url": "https://example.com",
        "title": "Example",
        "content": "Hello World"
    }

    save_result(data, "example.json")

    output_file = tmp_path / "output" / "example.json"

    assert output_file.exists()

    with open(output_file, "r", encoding="utf-8") as f:
        saved_data = json.load(f)

    assert saved_data == data
