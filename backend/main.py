from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class SummaryRequest(BaseModel):
    text:   str

class SummaryResponse(BaseModel):
    summary:str
    original_length:int

@app.post("/api/summarize",response_model=SummaryResponse)
def summarize(request:SummaryRequest)->SummaryRequest:
    return SummaryResponse(
        summary=request.text[:12],
        original_length=len(request.text),
    )
