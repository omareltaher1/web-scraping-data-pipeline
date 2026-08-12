# Python Web Scraping & Data Processing Pipeline

## Overview

A Python-based web scraping and data processing pipeline that collects
website content through FireCrawl, transforms and cleans the scraped
Markdown, removes duplicate content, validates the resulting data, and
saves the final output as structured JSON files.

The project was built with a focus on clear separation of
responsibilities, error handling, validation, and automated testing.

## Problem

Raw scraped web content can contain unnecessary formatting, duplicated
lines, images, fallback text, Markdown links, and incomplete metadata.

A scraping workflow also needs to handle failures gracefully. An HTTP
error or connection problem should not cause the entire batch-processing
program to crash.

## Solution

The project separates the workflow into focused components:

1.  Send scraping requests through a dedicated FireCrawl client.
2.  Transform and clean the returned Markdown content.
3.  Remove duplicate content.
4.  Validate the transformed data.
5.  Save valid results as JSON.
6.  Handle HTTP, connection, and processing errors at the application
    level.
7.  Test the individual components with pytest.

## Architecture

``` text
Website URLs
     |
     v
+----------------------+
|   FireCrawlClient    |
|  HTTP/API handling   |
+----------+-----------+
           |
           v
+----------------------+
|   Data Transformer   |
| Cleaning + Markdown  |
| + Deduplication      |
+----------+-----------+
           |
           v
+----------------------+
|    Data Validator    |
| Required fields +    |
| status/content checks|
+----------+-----------+
           |
           v
+----------------------+
|    File Manager      |
|      JSON output     |
+----------------------+
```

## Key Features

### Web Scraping

Uses a dedicated `FireCrawlClient` class to send POST requests to the
local FireCrawl scraping endpoint and process the JSON response.

### Data Transformation

The transformation layer:

-   extracts Markdown content
-   removes images
-   removes video fallback text
-   converts Markdown links to plain text
-   removes unnecessary backslashes
-   removes horizontal rules
-   normalizes excessive new lines
-   removes duplicate lines

### Data Validation

The validator checks the required output structure and verifies
important values such as:

-   URL
-   title
-   status code
-   content type
-   language
-   content

It also verifies that the HTTP status code is `200` and that required
textual fields are not empty.

### Error Handling

The application handles failures without stopping the processing of the
remaining websites.

The HTTP client allows HTTP exceptions to propagate to the application
layer, where `main.py` handles and logs processing errors.

This keeps networking concerns inside the client while keeping
application-level logging centralized.

### JSON Output

Valid transformed data is saved as UTF-8 JSON with readable indentation
and Unicode support.

### Automated Testing

The project uses pytest for automated tests covering:

-   file management
-   FireCrawl client behavior
-   main application flow
-   data transformation
-   data validation

Current test suite:

**18 tests passing**

## Tech Stack

-   Python
-   Requests
-   FireCrawl
-   Pytest
-   Regular Expressions
-   JSON
-   Git
-   GitHub

## Project Structure

``` text
web-scraping-data-pipeline/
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
├── README.md
├── requirements.txt
├── requirements-dev.txt
├── pytest.ini
└── .gitignore
```

## Testing

The test suite can be run with:

``` bash
pytest
```

Expected result:

``` text
18 passed
```

## GitHub

Repository:

https://github.com/omareltaher1/web-scraping-data-pipeline

## Portfolio Summary

This project demonstrates practical experience with:

-   REST API integration
-   web scraping workflows
-   data cleaning and transformation
-   input/output validation
-   HTTP error handling
-   batch processing
-   JSON persistence
-   automated testing
-   modular Python application design
-   Git and GitHub workflow

## What This Project Demonstrates

The main goal of the project was not only to retrieve web content, but
to build a small, maintainable data pipeline around the scraping
process.

The implementation separates responsibilities between API communication,
transformation, validation, persistence, and application orchestration,
making each component easier to test and maintain.
