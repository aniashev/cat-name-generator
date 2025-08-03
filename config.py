"""Configuration settings for Azure OpenAI."""

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class AzureOpenAIWestUSSettings(BaseSettings):
    """Azure OpenAI West US configuration settings."""

    model_config = SettingsConfigDict(env_prefix="azure_openai_westus_")

    openai_api_key: SecretStr = SecretStr("dummy_key")
    api_version: str = "2025-02-01-preview"
    gpt4o_azure_deployment: str = "gpt-4.1"
    embedding_azure_deployment: str = "text-embedding-ada-002"
    azure_openai_endpoint: str = "https://example.openai.azure.com/"


# Глобальный экземпляр настроек
azure_settings = AzureOpenAIWestUSSettings()
