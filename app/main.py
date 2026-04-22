from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

memos = []

class Memo(BaseModel):
    text: str

@app.get("/health")
def health():
    return {"status": "ok v2"}

@app.get("/memos")
def get_memos():
    return {"memos": memos}

@app.post("/memos")
def create_memo(memo: Memo):
    memos.append(memo.text)
    return {"message": "memo added", "memos": memos}