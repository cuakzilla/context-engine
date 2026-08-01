"""Endpoint tests — status codes and shape, fake backend, no key."""

from __future__ import annotations

import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setenv("LLM_BACKEND", "fake")
    from app.main import app

    return TestClient(app)


def test_health(client):
    assert client.get("/health").json() == {"status": "ok"}


def test_generate_returns_multichannel_package(client):
    r = client.post(
        "/generate",
        json={
            "brand_id": "example_isp",
            "topic": "Nueva cobertura de fibra en la sierra.",
        },
    )
    assert r.status_code == 200
    body = r.json()
    assert body["brand_name"]
    channels = [c["channel"] for c in body["channels"]]
    assert channels == ["instagram", "linkedin", "whatsapp", "email"]


def test_generate_subset(client):
    r = client.post(
        "/generate",
        json={"brand_id": "example_isp", "topic": "Evento", "channels": ["email"]},
    )
    assert r.status_code == 200
    assert [c["channel"] for c in r.json()["channels"]] == ["email"]


def test_unknown_brand_returns_404(client):
    r = client.post("/generate", json={"brand_id": "ghost", "topic": "Evento"})
    assert r.status_code == 404
    assert r.json()["error"] == "brand_not_found"


def test_unknown_channel_returns_422(client):
    r = client.post(
        "/generate",
        json={"brand_id": "example_isp", "topic": "Evento", "channels": ["tiktok"]},
    )
    assert r.status_code == 422
    assert r.json()["error"] == "invalid_request"


def test_empty_topic_rejected_by_validation(client):
    r = client.post("/generate", json={"brand_id": "example_isp", "topic": ""})
    assert r.status_code == 422
