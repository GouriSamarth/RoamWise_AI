
from google import genai

from app.core.config import get_settings


class GeminiService:
    """
    Service responsible for communicating with Google Gemini.
    """

    def __init__(self):
        settings = get_settings()

        if not settings.GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY is not configured")

        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY.get_secret_value()
        )

        self.model = settings.GEMINI_MODEL

    def generate_text(self, prompt: str) -> str:
        """
        Generate text using Gemini.

        Args:
            prompt: Input prompt for Gemini.

        Returns:
            Generated text.

        Raises:
            RuntimeError: If the API request fails or response is empty.
        """

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt
            )

        except Exception as exc:
            raise RuntimeError(
                "Gemini request failed. Check your API key, model name, "
                "internet connection, or API quota."
            ) from exc

        if not response.text:
            raise RuntimeError("Gemini returned an empty response")

        return response.text
