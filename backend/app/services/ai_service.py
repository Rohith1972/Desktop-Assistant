from openai import OpenAI

from app.config.settings import GROQ_API_KEY

# Initialize Groq client
client = OpenAI(
    api_key=GROQ_API_KEY,

    base_url="https://api.groq.com/openai/v1"
)

def generate_ai_response(user_message: str):

    try:

        response = client.chat.completions.create(

            model="llama-3.3-70b-versatile",

            messages=[

                {
                    "role": "system",

                    "content": """
                    You are an advanced desktop AI assistant.

                    Capabilities:
                    - coding help
                    - desktop automation
                    - productivity
                    - research
                    - file assistance
                    - software guidance

                    Respond clearly and professionally.
                    """
                },

                {
                    "role": "user",

                    "content": user_message
                }
            ]
        )

        return response.choices[0].message.content

    except Exception as e:

        return f"AI Error: {str(e)}"