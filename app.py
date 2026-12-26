import os
from exa_py import Exa

exa = Exa(api_key=os.environ["EXA_API_KEY"])

query = input("What are you looking for? ")
site = input("Only this site (e.g. tiktok.com, Enter to skip): ").strip()
category = input("Category (research paper, news, Enter to skip): ").strip()
after = input("Published after (YYYY-MM-DD, Enter to skip): ").strip()

options = {"num_results": 5, "contents": {"highlights": True}}
if site:
    options["include_domains"] = [site]
if category:
    options["category"] = category
if after:
    options["start_published_date"] = after

results = exa.search(query, **options).results
for r in results:
    print(f"\n{r.title}\n{r.url}")
    if r.highlights:
        print(r.highlights[0][:200])
if not results:
    print("No results. Try removing a filter.")