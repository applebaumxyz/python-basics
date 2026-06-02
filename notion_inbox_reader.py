"""
Notion Inbox Reader
===================

Goal:
Connect to one Notion database and print the page titles.

Why this is useful:
This is the first tiny building block for a personal automation system. Once
Python can read from Notion, we can later send that information to OpenAI,
summarize it, and turn the output into Todoist tasks.

How to run:

1. Copy .env.example to .env
2. Put your real Notion integration token and database ID in .env
3. Run:

   python3 notion_inbox_reader.py

Important:
Do not commit your .env file. It contains secrets.
"""

import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


ENV_FILE = Path(".env")
NOTION_API_VERSION = "2022-06-28"


def load_env_file():
    """
    Read simple KEY=value lines from .env and put them into os.environ.

    os.environ is where Python can read environment variables. Environment
    variables are a common way to give a program private settings like API keys.
    """

    if not ENV_FILE.exists():
        return

    with ENV_FILE.open("r", encoding="utf-8") as file:
        for line in file:
            clean_line = line.strip()

            if clean_line == "" or clean_line.startswith("#"):
                continue

            key, value = clean_line.split("=", 1)
            os.environ[key] = value


def get_required_setting(name):
    """
    Get one required setting from the environment.

    If the setting is missing, raise an error with a message that tells us what
    needs to be fixed.
    """

    value = os.environ.get(name)

    if value is None or value == "":
        raise RuntimeError(f"Missing {name}. Add it to your .env file.")

    return value


def query_notion_database(token, database_id):
    """
    Ask Notion for pages from a database.

    This function sends an HTTP request. HTTP is the same request/response idea
    your browser uses, but here Python is making the request instead.
    """

    url = f"https://api.notion.com/v1/databases/{database_id}/query"

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Notion-Version": NOTION_API_VERSION,
    }

    body = json.dumps({}).encode("utf-8")
    request = Request(url, data=body, headers=headers, method="POST")

    with urlopen(request) as response:
        response_body = response.read().decode("utf-8")

    return json.loads(response_body)


def get_page_title(page):
    """
    Find the title inside one Notion page object.

    Notion pages have a "properties" dictionary. The title property can have any
    name in your database, so we look for the property whose type is "title".
    """

    properties = page["properties"]

    for property_value in properties.values():
        if property_value["type"] != "title":
            continue

        title_parts = property_value["title"]

        if not title_parts:
            return "Untitled"

        return "".join(part["plain_text"] for part in title_parts)

    return "Untitled"


def print_page_titles(pages):
    """
    Print the title of each Notion page returned from the database.
    """

    if not pages:
        print("No pages found in this Notion database.")
        return

    print("Notion pages:")

    for index, page in enumerate(pages, start=1):
        title = get_page_title(page)
        print(f"{index}. {title}")


def main():
    """
    Run the Notion reader.

    This is the control center:
    1. Load local secrets from .env
    2. Read the Notion token and database ID
    3. Query Notion
    4. Print the page titles
    """

    load_env_file()

    try:
        token = get_required_setting("NOTION_TOKEN")
        database_id = get_required_setting("NOTION_DATABASE_ID")
    except RuntimeError as error:
        print(error)
        print("Tip: copy .env.example to .env, then fill in your Notion values.")
        return

    try:
        data = query_notion_database(token, database_id)
    except HTTPError as error:
        print(f"Notion returned an error: {error.code}")
        print(error.read().decode("utf-8"))
        return
    except URLError as error:
        print(f"Could not connect to Notion: {error.reason}")
        return

    pages = data["results"]
    print_page_titles(pages)


if __name__ == "__main__":
    main()
