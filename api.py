import os
from fastapi import FastAPI, HTTPException
from exa_py import Exa

app = FastAPI()
exa = Exa(api_key=os.environ["EXA_API_KEY"])

@app.get("/search")
def search(q: str, site: str = "", category: str = "", after: str = ""):
    if not q.strip():
        raise HTTPException(400, "Type something to search")

    options = {"num_results": 5, "contents": {"highlights": True}}
    if site:
        options["include_domains"] = [site]
    if category:
        options["category"] = category
    if after:
        options["start_published_date"] = after

    try:
        results = exa.search(q, **options).results
    except Exception as error:
        print(error)
        raise HTTPException(502, "Search failed, please try again")

    return [
        {
            "title": r.title,
            "url": r.url,
            "snippet": r.highlights[0][:200] if r.highlights else "",
        }
        for r in results
    ]
from fastapi.responses import FileResponse

@app.get("/")
def home():
    return FileResponse("index.html")