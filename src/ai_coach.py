import os
from dotenv import load_dotenv
from google import genai

load_dotenv()


def get_ai_coaching_response(prompt: str) -> str:
    """Generate a placement-coaching response using Gemini."""

    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return (
            "AI Coach is not configured yet. Add your Gemini API key "
            "to the .env file as GEMINI_API_KEY=your_api_key."
        )

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=(
                "You are PlacementPulse DS, a friendly placement coach for "
                "students preparing for Data Analyst and Data Science roles. "
                "Give clear, practical, beginner-friendly guidance. "
                "Use concise bullet points when helpful.\n\n"
                f"Student question: {prompt}"
            ),
        )

        return response.text or "The AI Coach returned an empty response."

    except Exception as error:
        return (
            "AI Coach could not respond. Please check your API key and "
            f"connection. Details: {error}"
        )
