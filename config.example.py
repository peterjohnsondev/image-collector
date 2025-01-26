"""
Example configuration for image_crawler. Copy to `config.py` and fill in
your API credentials and destination path.
"""

# Google Custom Search
APIKEY = "YOUR_API_KEY_HERE"
SEID = 'YOUR_SEARCH_ENGINE_ID'

# absolute path where downloaded datasets will be stored
DESTINATION = r"/absolute/path/to/output_folder/"

# optional: restrict searches to these sites
WEBSITES = ["eol.org", "species.wikimedia.org", "wikipedia.org"]

# query format: [search term, class folder name, number of pages]
class_queries = [
    [r'Acnistus arborescens', "Acnistus arborescens", 10],
    # add your own queries here
]
