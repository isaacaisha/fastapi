from app.config import settings


def ask(client, text="Hello"):
    return client.post("/conversation/start", json={"user_message": text})


def test_history_only_holds_the_users_own_messages(authorized_client, test_conversations):
    # test_user owns two of the three conversations
    assert ask(authorized_client).json()["llm_response"] == "Answer to: Hello (2 before)"


def test_daily_limit_per_user(authorized_client, monkeypatch):
    monkeypatch.setattr(settings, "daily_messages_per_user", 2)
    assert [ask(authorized_client).status_code for _ in range(3)] == [201, 201, 429]


def test_daily_limit_for_everybody(authorized_client, monkeypatch):
    monkeypatch.setattr(settings, "daily_messages_total", 1)
    assert [ask(authorized_client).status_code for _ in range(2)] == [201, 429]


def test_too_long_or_empty_question(authorized_client):
    assert ask(authorized_client, "a" * 2001).status_code == 422
    assert ask(authorized_client, "").status_code == 422
