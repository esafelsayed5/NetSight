import unittest
from unittest.mock import patch
from openai import OpenAIError
from gpt_assistant import analyze_ticket


class TestSecurity(unittest.TestCase):

    @patch.dict("os.environ", {"OPENAI_API_KEY": "FAKE_SECRET_KEY"})
    @patch("gpt_assistant.OpenAI")
    def test_api_key_not_exposed(self, mock_openai):
        client = mock_openai.return_value

        client.responses.create.side_effect = OpenAIError(
            "Authentication failed: FAKE_SECRET_KEY"
        )

        result = analyze_ticket("Slow Internet", "Low speed")

        self.assertNotIn("FAKE_SECRET_KEY", result)
        self.assertEqual(result, "API Error: OpenAIError")


if __name__ == "__main__":
    unittest.main()
