import unittest
from streamlit.testing.v1 import AppTest


class TestNetSightSystem(unittest.TestCase):

    def setUp(self):
        self.app = AppTest.from_file(
            "../dashboard.py",
            default_timeout=30
        )
        self.app.run()
        self.assertEqual(len(self.app.exception), 0)

    def open_page(self, page):
        self.app.sidebar.radio[0].set_value(page).run()
        self.assertEqual(len(self.app.exception), 0)
        self.assertEqual(self.app.sidebar.radio[0].value, page)

    def test_network_overview(self):
        self.assertIn(
            "NetSight Network Dashboard",
            self.app.title[0].value
        )

    def test_total_cells(self):
        self.assertEqual(self.app.metric[0].value, "5")

    def test_active_cells(self):
        self.assertEqual(self.app.metric[1].value, "4")

    def test_navigation_options(self):
        self.assertEqual(
            len(self.app.sidebar.radio[0].options), 8
        )

    def test_big_data_overview(self):
        self.open_page("Big Data Overview")
        values = [
            str(m.value).replace(",", "")
            for m in self.app.metric
        ]
        self.assertIn("1000000", values)

    def test_hadoop_spark(self):
        self.open_page("Hadoop & Spark")

    def test_spark_sql_parquet(self):
        self.open_page("Spark SQL & Parquet")

    def test_mongodb(self):
        self.open_page("MongoDB")

    def test_data_analytics(self):
        self.open_page("Data Analytics")

    def test_hypothesis_testing(self):
        self.open_page("Hypothesis Testing")

    def test_machine_deep_learning(self):
        self.open_page("Machine & Deep Learning")


if __name__ == "__main__":
    unittest.main()
