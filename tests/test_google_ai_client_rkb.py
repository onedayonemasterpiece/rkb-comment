import asyncio
import logging
from types import SimpleNamespace

import pytest

import google_ai
from google_ai import (
    GoogleAIClient,
    RateLimitError,
    ReservationError,
)


DUMMY_SECRET = "rkb-test-secret-must-not-leak"
LIMITER_CONTRACT = "google_ai_project_model_atomic_v1"
BUCKET_STRATEGY = "rolling_60s_pacific_day_v2"


def test_build_rkb_google_ai_client_uses_required_shared_limiter(monkeypatch):
    shared_limiter = object()
    builder_calls = []

    def build_limiter(**kwargs):
        builder_calls.append(kwargs)
        return shared_limiter

    class FakeSecretsProvider:
        pass

    monkeypatch.setattr(google_ai, "build_google_ai_limiter_supabase_client", build_limiter)
    monkeypatch.setattr(google_ai, "SecretsProvider", FakeSecretsProvider)
    for flag in (
        "GOOGLE_AI_ALLOW_RESERVE_FALLBACK",
        "GOOGLE_AI_LOCAL_LIMITER_FALLBACK",
        "GOOGLE_AI_LOCAL_LIMITER_ON_RESERVE_ERROR",
    ):
        monkeypatch.setenv(flag, "true")

    client = google_ai.build_rkb_google_ai_client(
        consumer="rkb-standard-gemini-test",
        account_name="rkb-test",
    )

    assert builder_calls == [{"require_configured": True}]
    assert client.supabase is shared_limiter
    assert isinstance(client.secrets_provider, FakeSecretsProvider)
    assert client.consumer == "rkb-standard-gemini-test"
    assert client.account_name == "rkb-test"
    assert client.default_env_var_name == "GOOGLE_API_KEY"
    assert client.allow_reserve_fallback is False
    assert client.allow_local_limiter_fallback is False
    assert client.allow_local_limiter_on_reserve_error is False


def _reservation(*, ok=True, contract=LIMITER_CONTRACT, strategy=BUCKET_STRATEGY):
    return {
        "ok": ok,
        "blocked_reason": None if ok else "rpm",
        "api_key_id": "key-record-001" if ok else None,
        "env_var_name": "GOOGLE_API_KEY" if ok else None,
        "key_alias": "GOOGLE_API_KEY" if ok else None,
        "minute_bucket": "2026-12-31T14:00:00Z",
        "day_bucket": "2026-12-31",
        "limits": {"rpm": 10, "tpm": 10000, "rpd": 100},
        "used_after": {"rpm": 1, "tpm": 100, "rpd": 1},
        "quota_scope": "rkb-google-project:gemini-3.5-flash-lite" if ok else None,
        "limiter_contract": contract,
        "bucket_strategy": strategy,
    }


class FakeRPC:
    def __init__(self, events, reservation):
        self.events = events
        self.reservation = reservation
        self.calls = []

    def rpc(self, name, payload):
        self.calls.append((name, dict(payload)))
        if name == "google_ai_reserve":
            self.events.append("reserve")
            assert set(payload) == {
                "p_request_uid", "p_attempt_no", "p_consumer",
                "p_account_name", "p_model", "p_reserved_tpm",
                "p_candidate_key_ids",
            }
            assert payload["p_attempt_no"] == 1
            assert payload["p_candidate_key_ids"] == ["key-record-001"]
            return SimpleNamespace(
                execute=lambda: SimpleNamespace(data=[self.reservation])
            )
        if name == "google_ai_mark_sent":
            self.events.append("mark-sent")
            assert set(payload) == {"p_request_uid", "p_attempt_no"}
            return SimpleNamespace(execute=lambda: SimpleNamespace(data=[{"ok": True}]))
        if name == "google_ai_finalize":
            self.events.append("finalize")
            assert set(payload) == {
                "p_request_uid", "p_attempt_no", "p_usage_input_tokens",
                "p_usage_output_tokens", "p_usage_total_tokens",
                "p_duration_ms", "p_provider_status", "p_error_type",
                "p_error_code", "p_error_message",
            }
            assert payload["p_provider_status"] == "succeeded"
            return SimpleNamespace(execute=lambda: SimpleNamespace(data=[{"ok": True}]))
        raise AssertionError(f"unexpected shared-controller RPC: {name}")


class FakeSecretsProvider:
    def __init__(self, events):
        self.events = events
        self.names = []

    def get_secret(self, name):
        self.events.append("secret")
        self.names.append(name)
        return DUMMY_SECRET


class FakeGoogleSDK:
    def __init__(self, events, response):
        self.events = events
        self.response = response
        self.configured = False

    def configure(self, *, api_key):
        assert api_key == DUMMY_SECRET
        self.configured = True

    def GenerativeModel(self, model_name):
        assert model_name == "models/gemini-3.5-flash-lite"

        sdk = self

        class Model:
            async def generate_content_async(self, prompt, generation_config=None, safety_settings=None):
                assert sdk.configured
                assert prompt == "RKB structured provider test"
                sdk.events.append("provider")
                return sdk.response

        return Model()


def _client(events, reservation):
    rpc = FakeRPC(events, reservation)
    secrets = FakeSecretsProvider(events)
    client = GoogleAIClient(
        supabase_client=rpc,
        secrets_provider=secrets,
        consumer="kaggle",
        account_name="rkb-test",
    )
    function_call = SimpleNamespace(
        name="rkb_search",
        args={"query": "Königsberg trade", "source_ids": []},
        id="native-call-001",
    )
    original_candidate_content = SimpleNamespace(
        parts=[
            SimpleNamespace(function_call=function_call, thought_signature="opaque-signature-sentinel")
        ]
    )
    response = SimpleNamespace(
        candidates=[SimpleNamespace(content=original_candidate_content, finish_reason="STOP")],
        usage_metadata=SimpleNamespace(
            prompt_token_count=12,
            candidates_token_count=8,
            thoughts_token_count=0,
            total_token_count=20,
        ),
        text="",
        id="fake-provider-response",
    )
    sdk = FakeGoogleSDK(events, response)
    client._genai = sdk
    return client, rpc, secrets, sdk, original_candidate_content


def test_structured_client_preserves_content_and_orders_shared_accounting(caplog):
    events = []
    client, rpc, secrets, sdk, original_content = _client(
        events, _reservation()
    )
    caplog.set_level(logging.DEBUG, logger="google_ai.client")

    result = asyncio.run(
        client.generate_content_structured_async(
            model="gemini-3.5-flash-lite",
            prompt="RKB structured provider test",
            candidate_key_ids=["key-record-001"],
            allow_model_fallback=False,
            max_provider_attempts=1,
        )
    )

    assert result.candidate_content is original_content
    assert result.function_calls == ({
        "name": "rkb_search",
        "args": {"query": "Königsberg trade", "source_ids": []},
        "id": "native-call-001",
    },)
    assert [events.index(name) for name in (
        "reserve", "secret", "mark-sent", "provider", "finalize"
    )] == sorted(events.index(name) for name in (
        "reserve", "secret", "mark-sent", "provider", "finalize"
    ))
    assert events == ["reserve", "secret", "mark-sent", "provider", "finalize"]
    assert secrets.names == ["GOOGLE_API_KEY"]
    assert [name for name, _ in rpc.calls] == [
        "google_ai_reserve", "google_ai_mark_sent", "google_ai_finalize"
    ]
    assert sdk.configured
    assert DUMMY_SECRET not in caplog.text
    assert DUMMY_SECRET not in repr(result)
    assert DUMMY_SECRET not in repr(client)
    assert "opaque-signature-sentinel" not in repr(result)


@pytest.mark.parametrize(
    ("reservation", "error"),
    [
        (_reservation(contract=None), RateLimitError),
        (_reservation(contract="legacy_google_ai_v0"), RateLimitError),
        (_reservation(strategy="legacy_fixed_minute_v1"), RateLimitError),
        (_reservation(ok=False), RateLimitError),
    ],
    ids=("missing-contract", "legacy-contract", "legacy-bucket", "denied-reservation"),
)
def test_invalid_or_denied_reservation_fails_before_secret_or_provider(reservation, error):
    events = []
    client, rpc, secrets, sdk, _ = _client(events, reservation)

    with pytest.raises(error):
        asyncio.run(
            client.generate_content_structured_async(
                model="gemini-3.5-flash-lite",
                prompt="RKB structured provider test",
                candidate_key_ids=["key-record-001"],
                allow_model_fallback=False,
                max_provider_attempts=1,
            )
        )

    assert events == ["reserve"]
    assert len(rpc.calls) == 1
    assert secrets.names == []
    assert not sdk.configured
