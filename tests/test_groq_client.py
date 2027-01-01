import json
import unittest
from unittest.mock import patch

from integrations.groq.client import (
    GroqAPIError,
    GroqClient,
    GroqConfigurationError,
)


class _Response:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def read(self):
        return self.payload


class GroqClientTests(unittest.TestCase):
    def test_requires_api_key(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(GroqConfigurationError):
                GroqClient(api_key=None)

    @patch("urllib.request.urlopen")
    def test_sends_bearer_token_and_returns_completion(self, urlopen):
        urlopen.return_value = _Response(
            {"choices": [{"message": {"content": "ok"}}]}
        )
        client = GroqClient(api_key="unit-test-secret", model="test-model")
        result = client.chat_completion([{"role": "user", "content": "hello"}])
        request = urlopen.call_args.args[0]
        self.assertEqual(request.get_header("Authorization"), "Bearer unit-test-secret")
        self.assertEqual(json.loads(request.data)["model"], "test-model")
        self.assertEqual(result["choices"][0]["message"]["content"], "ok")

    @patch("urllib.request.urlopen")
    def test_rejects_malformed_response(self, urlopen):
        urlopen.return_value = _Response({"unexpected": []})
        client = GroqClient(api_key="unit-test-secret")
        with self.assertRaises(GroqAPIError):
            client.chat_completion([{"role": "user", "content": "hello"}])

    def test_rejects_empty_messages(self):
        client = GroqClient(api_key="unit-test-secret")
        with self.assertRaises(ValueError):
            client.chat_completion([])


if __name__ == "__main__":
    unittest.main()
