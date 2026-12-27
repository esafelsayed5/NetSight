import unittest
from unittest.mock import patch
from gpt_assistant import analyze_ticket


class TestTicketAssistant(unittest.TestCase):

    @patch.dict("os.environ", {"OPENAI_API_KEY": ""})
    def test_missing_api_key(self):
        result = analyze_ticket("Slow Internet", "Low speed")
        self.assertEqual(result, "API key not found.")

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch("gpt_assistant.OpenAI")
    def test_successful_response(self, mock_openai):
        client = mock_openai.return_value
        client.responses.create.return_value.output_text = (
            "Possible network congestion"
        )

        result = analyze_ticket("Slow Internet", "Low speed")

        self.assertEqual(result, "Possible network congestion")
        client.responses.create.assert_called_once()

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch("gpt_assistant.OpenAI")
    def test_empty_response(self, mock_openai):
        client = mock_openai.return_value
        client.responses.create.return_value.output_text = ""

        result = analyze_ticket("No Network", "No signal")

        self.assertEqual(result, "No response received.")

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch("gpt_assistant.OpenAI")
    def test_api_error(self, mock_openai):
        from openai import OpenAIError

        client = mock_openai.return_value
        client.responses.create.side_effect = OpenAIError(
            "Connection failed"
        )

        result = analyze_ticket("High Latency", "Slow response")

        self.assertEqual(result, "API Error: OpenAIError")


if __name__ == "__main__":
    unittest.main()
