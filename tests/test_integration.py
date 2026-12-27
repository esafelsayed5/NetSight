import unittest
import pysqlite3 as sqlite3
import pandas as pd
import json
from unittest.mock import patch
from gpt_assistant import analyze_ticket


class TestIntegration(unittest.TestCase):

    def setUp(self):
        self.conn = sqlite3.connect(
            "file:netsight.db?mode=ro", uri=True
        )

    def tearDown(self):
        self.conn.close()

    def test_database_tables(self):
        cursor = self.conn.cursor()
        cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )
        tables = [row[0] for row in cursor.fetchall()]

        for table in ["Cells", "Users", "KPIs",
                      "Outages", "Tickets"]:
            self.assertIn(table, tables)

    def test_cells_kpis_integration(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*)
            FROM Cells c
            INNER JOIN KPIs k
            ON c.cell_id = k.cell_id
        """)
        self.assertEqual(cursor.fetchone()[0], 7)

    def test_users_tickets_integration(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT COUNT(*)
            FROM Users u
            INNER JOIN Tickets t
            ON u.user_id = t.user_id
        """)
        self.assertEqual(cursor.fetchone()[0], 5)

    def test_database_pandas_integration(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM Cells")

        df = pd.DataFrame(
            cursor.fetchall(),
            columns=[col[0] for col in cursor.description]
        )

        self.assertEqual(len(df), 5)
        self.assertEqual((df["status"] == "Active").sum(), 4)

    def test_foreign_key_integrity(self):
        cursor = self.conn.cursor()
        cursor.execute("PRAGMA foreign_key_check")
        self.assertEqual(cursor.fetchall(), [])

    @patch.dict("os.environ", {"OPENAI_API_KEY": "test-key"})
    @patch("gpt_assistant.OpenAI")
    def test_database_gpt_integration(self, mock_openai):
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT title, description
            FROM Tickets
            WHERE ticket_id = 1
        """)

        ticket = cursor.fetchone()
        self.assertIsNotNone(ticket)

        client = mock_openai.return_value
        client.responses.create.return_value.output_text = (
            "Network congestion"
        )

        result = analyze_ticket(ticket[0], ticket[1])

        self.assertEqual(result, "Network congestion")

        request = client.responses.create.call_args.kwargs
        data = json.loads(request["input"])

        self.assertEqual(data["title"], ticket[0])
        self.assertEqual(data["description"], ticket[1])


if __name__ == "__main__":
    unittest.main()
