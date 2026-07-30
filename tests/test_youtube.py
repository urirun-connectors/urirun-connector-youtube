import json

from urirun_connector_youtube import core


def test_bindings_expose_all_routes():
    bindings = core.urirun_bindings()["bindings"]
    assert "youtube://host/channel-draft/command/prepare" in bindings
    assert "youtube://host/environment/query/status" in bindings
    assert "youtube://host/transcript/query/fetch" in bindings
    assert "youtube://host/video/query/metadata" in bindings
    assert "youtube://host/highlights/query/extract" in bindings
    assert "youtube://host/doctor/query/report" in bindings


def test_channel_draft_is_deterministic_and_has_no_external_effect(monkeypatch):
    monkeypatch.setenv("YOUTUBE_ACCOUNT_ID", "founder-account")
    monkeypatch.setenv("YOUTUBE_CHANNEL_ID", "UC-example")
    monkeypatch.setenv("YOUTUBE_ENVIRONMENT", "staging")

    first = core.channel_draft_prepare({"channel_name": "Subactor Test"})
    second = core.channel_draft_prepare({"channel_name": "Subactor Test"})

    assert first == second
    assert first["ok"] is True
    assert first["published"] is False
    assert first["external_effects"] == []
    assert first["draft"]["launch_pack"]["channel_name"] == "Subactor Test"
    assert first["binding"]["environment"] == "staging"
    assert first["binding"]["account_bound"] is True
    assert first["binding"]["channel_bound"] is True

    serialized = json.dumps(first)
    assert "founder-account" not in serialized
    assert "UC-example" not in serialized


def test_payload_binding_overrides_environment_without_leaking_values(monkeypatch):
    monkeypatch.setenv("YOUTUBE_ACCOUNT_ID", "environment-account")
    result = core.channel_draft_prepare(account_id="payload-account", environment="production")
    assert result["binding"]["account_source"] == "payload"
    assert result["binding"]["environment_source"] == "payload"
    assert result["binding"]["environment"] == "production"
    assert "payload-account" not in json.dumps(result)


def test_unknown_launch_pack_field_fails_closed():
    result = core.channel_draft_prepare({"access_token": "must-not-survive"})
    assert result["ok"] is False
    assert result["action"] == "channel-draft-prepare"
    assert "access_token" in result["error"]
    assert "must-not-survive" not in json.dumps(result)


def test_doctor_is_a_safe_discovery_snapshot(monkeypatch):
    monkeypatch.setenv("YOUTUBE_ACCOUNT_ID", "sensitive-account")
    report = core.doctor()
    assert report["ok"] is True
    assert report["capabilities"]["youtube.channel.draft"]["available"] is True
    assert report["capabilities"]["youtube.video.upload"]["available"] is False
    assert "youtube://host/channel-draft/command/prepare" in report["routes"]
    assert "sensitive-account" not in json.dumps(report)


def test_connector_manifest_is_packaged_and_lists_concrete_routes():
    manifest = core.connector_manifest()
    assert manifest["id"] == "youtube"
    assert "youtube" in manifest["uriSchemes"]
    assert "youtube://host/channel-draft/command/prepare" in manifest["routes"]
