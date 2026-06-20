from config import Config

from providers.gemini_provider import (
    GeminiProvider
)

from providers.anthropic_provider import (
    AnthropicProvider
)


class ProviderFactory:

    @staticmethod
    def get_provider():

        provider = (
            Config.PROVIDER
            .lower()
        )

        if provider == "gemini":

            return GeminiProvider()

        if provider == "anthropic":

            return AnthropicProvider()

        if provider == "auto":

            if (
                Config.GEMINI_API_KEY
            ):
                return GeminiProvider()

            if (
                Config.ANTHROPIC_API_KEY
            ):
                return AnthropicProvider()

        raise RuntimeError(
            "No valid provider configured."
        )