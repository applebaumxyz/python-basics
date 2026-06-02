# python-basics

A small Python learning repo focused on practical scripts.

## Current Scripts

### `task_tracker.py`

A beginner-friendly terminal task tracker. It stores local task data in
`tasks.json`.

Run it with:

```bash
python3 task_tracker.py
```

### `notion_inbox_reader.py`

A tiny Notion API script. It connects to one Notion database and prints the page
titles.

Before running it, create a local `.env` file:

```bash
cp .env.example .env
```

Then edit `.env` and add your real Notion values:

```bash
NOTION_TOKEN=secret_your_real_token
NOTION_DATABASE_ID=your_real_database_id
```

Run it with:

```bash
python3 notion_inbox_reader.py
```

Do not commit `.env`. It contains private API credentials.
