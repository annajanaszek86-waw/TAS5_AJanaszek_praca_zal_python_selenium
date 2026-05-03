import csv
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.store_locator_page import StoreLocatorPage
from tests.base_test import BaseTest


def load_store_data():
    data = []

    with open("test_data/store_locator_data.csv", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append((
                row["name"],
                row["city"],
                row["expected_text"]
            ))

    return data


class TestStoreLocatorCsv(BaseTest):

    @pytest.mark.parametrize(
        "name, city, expected_text",
        load_store_data(),
        ids=[row[0] for row in load_store_data()]
    )
    def test_search_store_by_city_from_csv(self, driver, name, city, expected_text):
        page = StoreLocatorPage(driver)
        page.open_locator()
        page.accept_cookies()
        page.wait_for_tags(3)

        search = page.wait.until(
            EC.element_to_be_clickable((By.ID, "store-locator-search-input"))
        )

        search.clear()
        search.send_keys(city)

        page.wait_for_tags(3)

        page_source = driver.page_source.lower()

        assert expected_text.lower()[:6] in page_source

        self.take_screenshot(driver, f"store_locator_csv_{name}")

        print(f"Testuję losowe miasto: {city}")