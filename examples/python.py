import os

from crawlora_grailed import GrailedClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GrailedClient(api_key=api_key) as client:
    search = client.search(q='denim jacket', limit=3)
    print('search', search)
    categories = client.categories()
    print('categories', categories)
