from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.models import SummarizeRequest, HumanizeRequest, TextResponse
from app.summarizer import get_summarizer
from app.humanizer import get_humanizer
from app.utils import get_word_count, format_as_bullets

app = FastAPI(
    title="Text Summarizer AI API",
    description="AI-powered text summarization and humanization API",
    version="1.0.0"
)

# CORS middleware for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to specific domain in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {
        "message": "Text Summarizer AI API",
        "endpoints": {
            "summarize": "/api/summarize",
            "humanize": "/api/humanize",
            "health": "/health"
        }
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/api/summarize", response_model=TextResponse)
async def summarize_text(request: SummarizeRequest):
    """
    Summarize text with specified length and format
    """
    try:
        summarizer = get_summarizer()
        summary, processing_time = summarizer.summarize(request.text, request.length)
        
        # Format output based on request
        if request.format == "bullets":
            summary = format_as_bullets(summary)
        
        return TextResponse(
            original_text=request.text[:200] + "...",  # Truncate for response
            processed_text=summary,
            word_count=get_word_count(summary),
            processing_time=round(processing_time, 2)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Summarization failed: {str(e)}")

@app.post("/api/humanize", response_model=TextResponse)
async def humanize_text(request: HumanizeRequest):
    """
    Humanize/paraphrase text to make it more natural
    """
    try:
        humanizer = get_humanizer()
        humanized, processing_time = humanizer.humanize(request.text)
        
        return TextResponse(
            original_text=request.text,
            processed_text=humanized,
            word_count=get_word_count(humanized),
            processing_time=round(processing_time, 2)
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Humanization failed: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)