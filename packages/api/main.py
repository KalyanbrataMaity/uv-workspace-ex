from fastapi import FastAPI 
import uvicorn
import os
from dotenv import load_dotenv
from core.news import fetch_headlines

load_dotenv()

app = FastAPI()

@app.get("/headlines")
def get_headlines(limit: int=5):
    return {"Headlines": fetch_headlines(limit)}

if __name__ == "__main__":
    uvicorn.run("main:app",
                host=os.getenv("HOST", "0.0.0.0"),
                port=int(os.getenv("PORT", 8000)),
                reload=True)

