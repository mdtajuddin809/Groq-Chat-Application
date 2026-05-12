from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import os
from pathlib import Path
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Get the base directory for the application
BASE_DIR = Path(__file__).resolve().parent

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
]
DEFAULT_MODEL = AVAILABLE_MODELS[0]

# Initialize FastAPI app
app = FastAPI(title="Groq Chat Application", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Groq client
groq_api_key = os.getenv("GROQ_API_KEY")
client = None

if not groq_api_key:
    logger.warning("GROQ_API_KEY not found in environment variables")
else:
    try:
        # Initialize Groq client with just the API key
        client = Groq(api_key=groq_api_key)
        logger.info("Groq client initialized successfully")
    except TypeError as e:
        # Handle the proxies argument issue
        logger.warning(f"Groq client initialization issue: {e}, trying alternative initialization...")
        try:
            # Try initializing with minimal parameters
            import httpx
            http_client = httpx.Client()
            client = Groq(api_key=groq_api_key, http_client=http_client)
            logger.info("Groq client initialized with custom HTTP client")
        except Exception as e2:
            logger.error(f"Failed to initialize Groq client: {e2}")
            client = None
    except Exception as e:
        logger.error(f"Failed to initialize Groq client: {e}")
        client = None


# Pydantic models
class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str


class ChatRequest(BaseModel):
    messages: list[ChatMessage]
    model: str = DEFAULT_MODEL
    max_tokens: int = 1024
    temperature: float = 0.7


class ChatResponse(BaseModel):
    response: str
    model: str
    tokens_used: int


# Routes
@app.get("/")
async def root():
    """Serve the main HTML file"""
    return FileResponse(BASE_DIR / "public/index.html", media_type="text/html")


@app.get("/styles.css")
async def serve_styles():
    """Serve CSS file"""
    return FileResponse(BASE_DIR / "public/styles.css", media_type="text/css")


@app.get("/script.js")
async def serve_script():
    """Serve JavaScript file"""
    return FileResponse(BASE_DIR / "public/script.js", media_type="text/javascript")



@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Groq Chat API",
        "groq_api_configured": bool(os.getenv("GROQ_API_KEY")),
    }


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """
    Chat endpoint that uses Groq API
    
    Args:
        request: ChatRequest with messages and model parameters
    
    Returns:
        ChatResponse with the AI response
    """
    try:
        # Validate client
        if not client:
            raise HTTPException(
                status_code=500,
                detail="Groq client is not configured. Please check your .env file and restart the server."
            )
        
        # Validate API key
        if not os.getenv("GROQ_API_KEY"):
            raise HTTPException(
                status_code=500,
                detail="GROQ_API_KEY is not configured. Please set it in the .env file."
            )

        if request.model not in AVAILABLE_MODELS:
            raise HTTPException(
                status_code=400,
                detail=f"Unsupported model '{request.model}'. Please choose one of: {', '.join(AVAILABLE_MODELS)}"
            )
        
        # Prepare messages for Groq API
        messages = [
            {
                "role": msg.role,
                "content": msg.content
            }
            for msg in request.messages
        ]
        
        # Call Groq API
        response = client.chat.completions.create(
            model=request.model,
            messages=messages,
            max_tokens=request.max_tokens,
            temperature=request.temperature,
        )
        
        # Extract response
        assistant_message = response.choices[0].message.content
        
        return ChatResponse(
            response=assistant_message,
            model=request.model,
            tokens_used=response.usage.total_tokens if response.usage else 0,
        )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error in chat endpoint: {e}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing request: {str(e)}"
        )


@app.get("/api/models")
async def available_models():
    """Get list of available Groq models"""
    return {
        "models": AVAILABLE_MODELS,
        "default": DEFAULT_MODEL,
    }




if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host="127.0.0.1",
        port=8000,
        log_level="info"
    )
