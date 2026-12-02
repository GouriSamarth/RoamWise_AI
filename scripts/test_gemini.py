
from app.services.llm_service import GeminiService


def main():

    print("Initializing Gemini...")

    gemini = GeminiService()

    prompt = """
    You are RoamWise AI, an intelligent travel planning assistant.

    Suggest a 2-day travel itinerary for Goa, India.
    Keep it structured and concise.
    """

    print("\nSending request to Gemini...\n")

    response = gemini.generate_text(prompt)

    print("Gemini Response:")
    print(response)


if __name__ == "__main__":
    main()
