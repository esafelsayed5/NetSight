import unittest
from unittest.mock import Mock
from unittest.mock import patch
from openai import APITimeoutError
from gpt_assistant import analyze_ticket


class TestTimeout(unittest.TestCase):

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch("gpt_assistant.OpenAI")
    def test_timeout_protection(self, mock_openai):
        client = mock_openai.return_value

        request = Mock(headers={},
            method="POST", url="https://api.openai.com/v1/responses"
        )

        client.responses.create.side_effect = APITimeoutError(
            request=request
        )

        result = analyze_ticket("No Network", "No signal")

        mock_openai.assert_called_once_with(
            timeout=30, max_retries=0
        )

        self.assertEqual(result, "API Error: APITimeoutError")
        client.responses.create.assert_called_once()


if __name__ == "__main__":
    unittest.main()
