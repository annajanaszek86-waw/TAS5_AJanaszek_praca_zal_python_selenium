import pytest
from pages.collection_page import CollectionPage
from tests.base_test import BaseTest
from test_data.collection_data import COLLECTION_DATA


class TestCollection(BaseTest):

    @pytest.mark.parametrize(
        "name, path, expected_title",
        COLLECTION_DATA,
        ids=[d[0] for d in COLLECTION_DATA]
    )
    def test_collection_products(self, driver, name, path, expected_title):

        page = CollectionPage(driver)
        page.open(path)
        page.accept_cookies()
        page.wait_for_tags(2)

        # title
        title = page.get_title()
        assert title is not None, f"[{name}] Brak tytułu"
        assert expected_title.lower() in title.lower()

        # products
        assert page.are_products_visible(), f"[{name}] Brak produktów"

        self.take_screenshot(driver, f"collection_{name}")


    def test_click_product_opens_pdp(self, driver):

        page = CollectionPage(driver)
        page.open("/collections/dom/oswietlenie")
        page.accept_cookies()
        page.wait_for_tags(2)

        page.click_first_product()
        page.wait_for_tags(2)

        assert "/products/" in driver.current_url

        self.take_screenshot(driver, "pdp_test")


    @pytest.mark.parametrize(
        "name, path, _",
        COLLECTION_DATA,
        ids=[d[0] for d in COLLECTION_DATA]
    )
    def test_price_filter_visible(self, driver, name, path, _):

        page = CollectionPage(driver)
        page.open(path)
        page.accept_cookies()
        page.wait_for_tags(2)

        assert page.click_filter("Przedział cenowy"), (
            f"[{name}] Brak filtra ceny"
        )

        self.take_screenshot(driver, f"filter_{name}")