from fastapi import FastAPI, HTTPException
from contextlib import asynccontextmanager
from ml_engine import llm_engine
from schemas import GenerationRequest, GenerationResponse
from dotenv import load_dotenv
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting up the application...")
    llm_engine.load_model()
    yield
    print("Shutting down the application...")
app=FastAPI(title="AI-Phishing-Detection", lifespan=lifespan)
@app.get('/')
def read_root():
    return {"status":"online","model":"Gemini"}
@app.post('/generate',response_model=GenerationResponse)
def generate(request:GenerationRequest):
    try:
        result=llm_engine.generate(
            prompt=request.prompt,
            max_new_tokens=request.max_tokens
        )
        return GenerationResponse(result=result, token_usage=len(result.split()))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
