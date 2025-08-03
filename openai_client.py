"""Azure OpenAI client module."""

from typing import Any
from openai import AzureOpenAI
from config import azure_settings


class AzureOpenAIClient:
    """Client for Azure OpenAI API."""

    def __init__(self) -> None:
        """Initialize Azure OpenAI client."""
        self.client = AzureOpenAI(
            api_key=azure_settings.openai_api_key.get_secret_value(),
            api_version=azure_settings.api_version,
            azure_endpoint=azure_settings.azure_openai_endpoint,
        )
        self.deployment_name = azure_settings.gpt4o_azure_deployment

    def generate_response(self, prompt: str, max_tokens: int = 1000) -> str:
        """Generate response using Azure OpenAI."""
        try:
            response = self.client.chat.completions.create(
                model=self.deployment_name,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=max_tokens,
                temperature=0.7,
            )

            if response.choices and len(response.choices) > 0:
                message = response.choices[0].message
                if message and message.content:
                    content = message.content.strip()
                    if content:
                        return content
                    else:
                        return "AI returned empty content"
                else:
                    return "No message content in response"
            else:
                return "No choices in API response"

        except Exception as e:
            return f"Error calling Azure OpenAI: {e!s}"


# Global client instance
openai_client = AzureOpenAIClient()
