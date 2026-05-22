from fastapi import APIRouter, HTTPException

from app.models.chat_models import ChatRequest

from app.services.ai_service import generate_ai_response

router = APIRouter()

@router.post("/chat")
def chat(req: ChatRequest):

    try:

        if not req.message:

            raise HTTPException(
                status_code=400,
                detail="Message cannot be empty"
            )

        # Generate AI response
        ai_response = generate_ai_response(
            req.message
        )

        return {
            "response": ai_response
        }

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )