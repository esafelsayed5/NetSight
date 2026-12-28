import os
import unittest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestNetSightBrowser(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        options = Options()
        options.add_argument("--headless=new")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
        options.browser_version = "stable"

        cls.driver = webdriver.Chrome(options=options)
        cls.wait = WebDriverWait(cls.driver, 30)

    def setUp(self):
        self.driver.get(os.getenv("BASE_URL", "http://localhost:8501"))
        self.wait_text("NetSight Network Dashboard")

    def wait_text(self, text):
        self.wait.until(
            EC.text_to_be_present_in_element(
                (By.TAG_NAME, "body"), text
            )
        )

    def open_page(self, name):
        button = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                f"//label[normalize-space(.)='{name}']"
            ))
        )
        button.click()

    def test_dashboard_loading(self):
        self.wait_text("Network Cells")
        self.wait_text("Cell Performance")

    def test_network_alert(self):
        self.wait_text(
            "Alert: Cell 3 has poor network performance."
        )

    def test_ticket_assistant(self):
        self.wait_text("AI Ticket Assistant")

        button = self.wait.until(
            EC.element_to_be_clickable((
                By.XPATH,
                "//button[normalize-space(.)='Analyze Ticket']"
            ))
        )
        button.click()

        self.wait_text("Troubleshooting Steps")
        self.wait_text("Check signal strength.")

    def test_big_data(self):
        self.open_page("Big Data Overview")
        self.wait_text("1,000,000")
        self.wait_text("2,742,637")

    def test_hadoop_spark(self):
        self.open_page("Hadoop & Spark")
        self.wait_text("Average Execution Time")

    def test_spark_sql(self):
        self.open_page("Spark SQL & Parquet")
        self.wait_text("Storage Reduction")
        self.wait_text("81.06%")

    def test_mongodb(self):
        self.open_page("MongoDB")
        self.wait_text("Aggregation Results")

    def test_data_analytics(self):
        self.open_page("Data Analytics")
        self.wait_text("Correlation Heatmap")

    def test_hypothesis(self):
        self.open_page("Hypothesis Testing")
        self.wait_text("Reject H0")

    def test_machine_learning(self):
        self.open_page("Machine & Deep Learning")
        self.wait_text("Random Forest")
        self.wait_text("Model Performance Comparison")

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()


if __name__ == "__main__":
    unittest.main()
