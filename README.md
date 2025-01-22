# image_crawler

Small utility to build image datasets (image files + XML metadata) using the
Google Custom Search API. The project downloads images for search queries and
stores a matching XML file with basic metadata for each image.

Project layout
- `crawler.py` — main script that runs the configured queries.
- `config.py` — configuration: API key, search engine id (SEID), destination
  folder and the list of queries to run.
- `DataLayer/` — dataset and data-model helpers.
- `Crawler/` — download helpers, threading and dataset dumping logic.

Dataset structure

output_folder/
  ClassName/
    <uuid>.jpg
    <uuid>.xml
    ...

Requirements
- Python 3.8+ recommended
- Libraries: `Pillow`, `google-api-python-client`, `six`

Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pillow google-api-python-client six
```

Configuration
1. Open `config.py` and set `APIKEY` and `SEID` (Google Custom Search API key
   and Search Engine ID).
2. Set `DESTINATION` to the absolute path where datasets should be saved.
3. Edit `class_queries` to add or change search terms, target class folder
   names and number of pages to fetch (each page is ~10 results).

Usage

Run the crawler script which will execute the queries defined in
`config.py`:

```bash
python crawler.py
```

Notes and tips
- Google Custom Search has quota limits; keep `no_pages` and query volume in
  mind to avoid exhausting your quota.
- `DESTINATION` must be writable. The script creates class subfolders
  automatically.
- If you plan to run large downloads, ensure `Pillow` has libjpeg support on
  your platform.

Contributing
- Feel free to open issues or pull requests for improvements (e.g., adding
  retry/backoff, better error logging, or alternative image sources).

Questions?
- Tell me what else you'd like in this README (examples, expected XML
  schema, sample dataset), and I will add it.
