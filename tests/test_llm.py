import unittest
from unittest.mock import patch, AsyncMock, MagicMock

from nexus.llm import NexusLLM


class TestNexusLLM(unittest.IsolatedAsyncioTestCase):

    def setUp(self):
        self.llm = NexusLLM()
        self.llm.provider_name = "test"
        self.llm.api_key = "test-key"
        self.llm.base_url = "https://example.com/v1"
        self.llm.model = "test-model"

    @patch("nexus.llm.httpx.AsyncClient")
    async def test_ask_with_context(self, mock_client):
        response = MagicMock()
        response.json.return_value = {
            "choices": [{
                "message": {
                    "content": "Hello from NEXUS"
                }
            }]
        }
        response.raise_for_status = MagicMock()

        client = AsyncMock()
        client.post.return_value = response
        mock_client.return_value.__aenter__.return_value = client

        context = [
            {"role": "user", "content": "My name is Alex"},
            {"role": "assistant", "content": "Hello Alex"}
        ]

        result = await self.llm.ask(
            "What is my name?",
            context=context
        )

        self.assertEqual(
            result["answer"],
            "Hello from NEXUS"
        )

        payload = client.post.call_args.kwargs["json"]

        self.assertEqual(
            payload["messages"][1]["content"],
            "My name is Alex"
        )

        self.assertEqual(
            payload["messages"][2]["content"],
            "Hello Alex"
        )

    async def test_missing_provider(self):
        self.llm.provider_name = ""

        result = await self.llm.ask("Hello")

        self.assertIn("error", result)


if __name__ == "__main__":
    unittest.main()
