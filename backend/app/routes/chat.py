from fastapi import APIRouter, HTTPException

from app.models.chat_models import ChatRequest

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):

    try:

        if not req.message:

            raise HTTPException(
                status_code=400,
                detail="Message cannot be empty"
            )

        return {
            "response": f"You said: {req.message}"
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )