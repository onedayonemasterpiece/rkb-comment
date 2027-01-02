import pytest

import google_ai.client as client_module
from google_ai import GoogleAIClient, ReservationError


class FakeSecretsProvider:
    def __init__(self, value):
        self.value = value
        self.names = []

    def get_secret(self, name):
        self.names.append(name)
        return self.value


class FakeSDK:
    def __init__(self, sdk_client):
        self.sdk_client = sdk_client
        self.api_keys = []

    def Client(self, *, api_key):
        self.api_keys.append(api_key)
        return self.sdk_client


def test_live_sdk_client_uses_injected_secret_and_fails_closed(monkeypatch):
    fake_key = "offline-only-test-secret"
    sdk_client = object()
    secrets = FakeSecretsProvider(fake_key)
    sdk = FakeSDK(sdk_client)
    client = GoogleAIClient(secrets_provider=secrets)
    client._genai_new = sdk

    missing_secrets = FakeSecretsProvider(None)
    missing_sdk = FakeSDK(object())
    missing_client = GoogleAIClient(secrets_provider=missing_secrets)
    missing_client._genai_new = missing_sdk

    monkeypatch.setattr(client_module.os, "getenv", lambda *_args, **_kwargs: None)

    assert client._build_live_sdk_client() is sdk_client
    assert secrets.names == [client.default_env_var_name]
    assert sdk.api_keys == [fake_key]

    with pytest.raises(ReservationError, match="API key not found"):
        missing_client._build_live_sdk_client()
    assert missing_secrets.names == [missing_client.default_env_var_name]
    assert missing_sdk.api_keys == []


@pytest.mark.parametrize("sdk_state", ["missing", "non-callable"])
def test_live_sdk_client_fails_closed_when_constructor_unavailable(monkeypatch, sdk_state):
    fake_sdk = FakeSDK(object())
    secrets = FakeSecretsProvider("offline-only-test-secret")
    live_client = GoogleAIClient(secrets_provider=secrets)
    live_client._genai_new = None
    if sdk_state == "missing":
        monkeypatch.setattr(GoogleAIClient, "genai_new", property(lambda _self: None))
    else:
        live_client._genai_new = fake_sdk
        fake_sdk.Client = None
    monkeypatch.setattr(client_module.os, "getenv", lambda *_args, **_kwargs: None)

    with pytest.raises(client_module.ProviderError) as error:
        live_client._build_live_sdk_client()

    assert error.value.error_type == "provider_sdk_unavailable"
    assert error.value.retryable is False
    assert fake_sdk.api_keys == []
