from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

# API Keys
GROQ_API_KEY = os.getenv("GROQ_KEY")