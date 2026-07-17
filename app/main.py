import os
from fastapi import FastAPI
from pydantic import BaseModel

try:
    from openai import OpenAI
except ImportError:
    OpenAI=None

app=FastAPI(title="AI Code Reviewer")

class ReviewRequest(BaseModel):
    code:str

@app.get("/")
def health():
    return {"status":"ok"}

@app.post("/review")
def review(req:ReviewRequest):
    if OpenAI is None:
        return {"error":"Install openai package"}

    client=OpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url=os.getenv("OPENAI_BASE_URL","https://api.openai.com/v1")
    )

    prompt=f"""
You are an expert Python reviewer.

Review this code.

Return JSON with:
- summary
- bugs
- improvements
- security
- complexity
- refactored_code

Code:
{req.code}
"""

    resp=client.chat.completions.create(
        model=os.getenv("MODEL_NAME","gpt-4.1-mini"),
        messages=[{"role":"user","content":prompt}],
        temperature=0.2
    )

    return {"review":resp.choices[0].message.content}
