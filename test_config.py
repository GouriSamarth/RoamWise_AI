
from app.core.config import get_settings
from app.core.logging import setup_logging

import logging


def test_configuration():
    settings = get_settings()

    assert settings.APP_NAME == "RoamWise AI"
    assert settings.APP_ENV == "development"
    assert settings.OLLAMA_MODEL == "qwen2.5:3b"

    print("Configuration loaded successfully!")


def test_logging():
    setup_logging("INFO")

    logger = logging.getLogger("roamwise.test")

    logger.info("Logging system working!")

    print("Logging configured successfully!")


if __name__ == "__main__":
    test_configuration()
    test_logging()
