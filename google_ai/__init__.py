"""RKB-owned structured Google provider client package."""

from .client import GenerateContentResult, GoogleAIClient, UsageInfo
from .exceptions import ProviderError, RateLimitError, ReservationError, SecretsError
from .limiter_supabase import (
    GoogleAILimiterSupabaseConfigurationError,
    build_google_ai_limiter_supabase_client,
)
from .secrets import SecretsProvider, get_provider


def build_rkb_google_ai_client(
    *,
    consumer: str,
    account_name: str | None = None,
    default_env_var_name: str = "GOOGLE_API_KEY",
) -> GoogleAIClient:
    """Build the standard Gemini/Gemma client on the shared quota ledger."""
    client = GoogleAIClient(
        supabase_client=build_google_ai_limiter_supabase_client(
            require_configured=True,
        ),
        secrets_provider=SecretsProvider(),
        consumer=consumer,
        account_name=account_name,
        default_env_var_name=default_env_var_name,
    )
    client.allow_reserve_fallback = False
    client.allow_local_limiter_fallback = False
    client.allow_local_limiter_on_reserve_error = False
    return client


__all__ = [
    "GenerateContentResult", "GoogleAIClient", "UsageInfo",
    "ProviderError", "RateLimitError", "ReservationError", "SecretsError",
    "GoogleAILimiterSupabaseConfigurationError", "SecretsProvider", "get_provider",
    "build_rkb_google_ai_client",
]
