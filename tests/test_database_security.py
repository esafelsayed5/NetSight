import unittest
import sqlite3
import tempfile
import ast
import pandas as pd
from pathlib import Path


class TestDatabaseSecurity(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.db = Path(self.temp.name) / "test.db"

        with sqlite3.connect(self.db) as conn:
            conn.execute("CREATE TABLE Cells (id INTEGER)")
            conn.execute("INSERT INTO Cells VALUES (1)")

        tree = ast.parse(Path("dashboard.py").read_text())

        function = next(
            node for node in tree.body
            if isinstance(node, ast.FunctionDef)
            and node.name == "load_sql"
        )

        module = ast.Module(body=[function], type_ignores=[])

        namespace = {
            "sqlite3": sqlite3,
            "pd": pd,
            "DB_PATH": self.db
        }

        exec(compile(module, "dashboard.py", "exec"), namespace)
        self.load_sql = namespace["load_sql"]

    def tearDown(self):
        self.temp.cleanup()

    def test_select_allowed(self):
        result = self.load_sql("SELECT * FROM Cells")
        self.assertEqual(result["id"].tolist(), [1])

    def test_insert_blocked(self):
        with self.assertRaisesRegex(pd.errors.DatabaseError, "readonly"):
            self.load_sql("INSERT INTO Cells VALUES (2)")

    def test_update_blocked(self):
        with self.assertRaisesRegex(pd.errors.DatabaseError, "readonly"):
            self.load_sql("UPDATE Cells SET id = 2")

    def test_delete_blocked(self):
        with self.assertRaisesRegex(pd.errors.DatabaseError, "readonly"):
            self.load_sql("DELETE FROM Cells")


if __name__ == "__main__":
    unittest.main()
