import logging
import requests

from url_utils import generate_filename
from firecrawl_client import FireCrawlClient
from file_manager import save_result
from data_validator import validate_data
from data_transformer import transform_data


logging.basicConfig(
    filename="errors.log",
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def log_error(message):
    print(message)
    logging.error(message)


client = FireCrawlClient()

websites = [
    "https://openai.com",
    "https://github.com",
    "https://microsoft.com",
    "https://azure.microsoft.com"
]


def main():

    for website in websites:

        try:
            data = client.scrape(website)

            if data is None:
                message = f"Failed to scrape {website}"
                print(message)
                logging.error(message)
                continue

            transformed_data = transform_data(data)

            if not validate_data(transformed_data):
                print(f"Validation failed for {website}")
                continue

            step1 = website.replace("https://", "")
            step2 = step1.split(".")[0]
            filename = step2 + ".json"

            save_result(transformed_data, filename)

        except Exception as e:
            print(f"Error processing {website}: {e}")
            logging.error(f"Error processing {website}: {e}")
            continue


if __name__ == "__main__":
    main()
