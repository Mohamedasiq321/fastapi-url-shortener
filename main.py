from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import string, random

app=FastAPI(title="URL SHORTENER")

urldbase={}

class urlItem(BaseModel):
    originalurl: str

def generateshort(length: int=6):
    chars=string.ascii_letters+string.digits
    return ''.join(random.choice(chars)for _ in range(length))

@app.post("/shortner")
def shorturl(item: urlItem):
    shortid=generateshort()
    urldbase[shortid]=item.originalurl
    return{"shortURL": f"http://localhost:8000/{shortid}"}

@app.get("/{shortid}")
def redirecturl(shortid: str):
    if shortid in urldbase:
        return  {"originalURL": urldbase[shortid]}
    raise HTTPException(status_code=404, detail="URL not found")