
from types import SimpleNamespace

import pytest
from pydantic import SecretStr

import app.services.llm_service as llm_module


class FakeModels:
    """Simulates Gemini's models API."""

    def __init__(self, response_text):
        self.response_text = response_text
        self.received_model = None
        self.received_prompt = None

    def generate_content(self, model, contents):
        self.received_model = model
        self.received_prompt = contents
        return SimpleNamespace(text=self.response_text)


class FakeClient:
    """Simulates the Gemini client."""

    def __init__(self, response_text):
        self.models = FakeModels(response_text)


def configure_fake_gemini(monkeypatch, response_text):
    """Replace the real Gemini client with a fake client."""

    fake_client = FakeClient(response_text)

    fake_settings = SimpleNamespace(
        GEMINI_API_KEY=SecretStr("test-api-key"),
        GEMINI_MODEL="gemini-test-model"
    )

    monkeypatch.setattr(
        llm_module,
        "get_settings",
        lambda: fake_settings
    )

    monkeypatch.setattr(
        llm_module.genai,
        "Client",
        lambda api_key: fake_client
    )

    return fake_client


def test_generate_text_success(monkeypatch):
    """Test successful text generation."""

    fake_client = configure_fake_gemini(
        monkeypatch,
        "Welcome to Goa!"
    )

    gemini = llm_module.GeminiService()

    response = gemini.generate_text("Suggest a Goa itinerary")

    assert response == "Welcome to Goa!"
    assert fake_client.models.received_model == "gemini-test-model"
    assert fake_client.models.received_prompt == "Suggest a Goa itinerary"


def test_missing_api_key(monkeypatch):
    """Test behavior when the API key is missing."""

    fake_settings = SimpleNamespace(
        GEMINI_API_KEY=None,
        GEMINI_MODEL="gemini-test-model"
    )

    monkeypatch.setattr(
        llm_module,
        "get_settings",
        lambda: fake_settings
    )

    with pytest.raises(ValueError, match="GEMINI_API_KEY"):
        llm_module.GeminiService()


def test_empty_gemini_response(monkeypatch):
    """Test behavior when Gemini returns no text."""

    configure_fake_gemini(monkeypatch, None)

    gemini = llm_module.GeminiService()

    with pytest.raises(RuntimeError, match="empty response"):
        gemini.generate_text("Test prompt")


def test_gemini_api_failure(monkeypatch):
    """Test handling of Gemini API failures."""

    fake_client = configure_fake_gemini(
        monkeypatch,
        "unused"
    )

    def raise_api_error(model, contents):
        raise Exception("Simulated API failure")

    monkeypatch.setattr(
        fake_client.models,
        "generate_content",
        raise_api_error
    )

    gemini = llm_module.GeminiService()

    with pytest.raises(
        RuntimeError,
        match="Gemini request failed"
    ):
        gemini.generate_text("Test prompt")
