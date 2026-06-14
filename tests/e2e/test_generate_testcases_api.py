from app.providers.factory import (
    get_llm_provider,
)


def test_ollama_cloud_connection():
    provider = get_llm_provider()

    response = provider.generate(
        [
            {
                "role": "user",
                "content": "Reply with only: hello"
            }
        ]
    )

    assert response
    assert "hello" in response.lower()