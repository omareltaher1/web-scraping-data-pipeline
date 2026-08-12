# FireCrawl Web Scraper & Data Processing Pipeline

A Python-based web scraping pipeline that uses a local FireCrawl service to scrape websites, clean and transform the returned Markdown content, validate the transformed data, and save the results as structured JSON files.

## Features

- Scrapes website content through a local FireCrawl service.
- Extracts and processes Markdown content.
- Removes images and video fallback text.
- Converts Markdown links to plain text.
- Removes unnecessary backslashes and horizontal rules.
- Normalizes whitespace and line breaks.
- Removes duplicate content lines.
- Handles missing metadata safely.
- Validates transformed data before saving.
- Saves processed data as UTF-8 JSON files.
- Handles HTTP and connection errors.
- Logs processing errors.
- Includes automated tests using pytest.

## Project Structure

```text
Firecrawl-learning/
│
├── main.py
├── firecrawl_client.py
├── data_transformer.py
├── data_validator.py
├── file_manager.py
├── url_utils.py
├── config.py
│
├── tests/
│   ├── test_file_manager.py
│   ├── test_firecrawl_client.py
│   ├── test_main.py
│   ├── test_transformer.py
│   └── test_validator.py
│
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
└── .gitignore

```markdown
## How It Works

The pipeline follows these steps:

1. `main.py` iterates over the configured websites.
2. `FireCrawlClient` sends a scraping request to the FireCrawl service.
3. `data_transformer.py` cleans and transforms the returned Markdown.
4. Duplicate content is removed.
5. `data_validator.py` validates the transformed data.
6. `file_manager.py` saves valid results as JSON files.
7. Errors are handled and logged without stopping the processing of other websites.

## Installation

Clone the repository and create a virtual environment:

```bash
python -m venv .venv


## Configuration

The application uses `config.py` to define the FireCrawl service configuration.

Make sure the FireCrawl service is running locally before executing the scraper.

The application expects the scraping endpoint to be available through the configured base URL and scrape endpoint.

## Running the Project

Start the FireCrawl service first, then run:

```bash
python main.py

The application will process the configured websites and save the results in the output/ directory as JSON files

```markdown
## Running Tests

The project uses `pytest` for automated testing.

Run the complete test suite with:

```bash
pytest

The test suit covers:

- FireCrawl client behavior
- Data transformation
- Data validation
- File management
- Main application workflow
- Error handlin

```markdown
## Technologies

- Python
- Requests
- Pytest
- FireCrawl
- JSON
- Regular Expressions

## Activate the virtual environment

### Windows PowerShell
.venv\Scripts\Activate.ps1

## Install the project dependencies:
pip install -r requirements.txt

## For development and testing:
pip install -r requirements-dev.txt