from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import routes
from app.routes.chat import router as chat_router

# Create FastAPI app
app = FastAPI(
    title="Desktop Assistant API",
    version="1.0.0"
)

# Enable CORS
app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
def home():

    return {
        "message": "Desktop Assistant Backend Running"
    }

# Health check
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

# Include chat routes
app.include_router(chat_router)