from pages.trendy_page import TrendyPage
from tests.base_test import BaseTest


class TestTrendy(BaseTest):

    def test_trendy_page_opens(self, driver):
        page = TrendyPage(driver)
        page.open_trendy()
        page.accept_cookies()
        page.wait_for_tags(3)

        assert "oferta-gazetkowa" in driver.current_url

        self.take_screenshot(driver, "trendy_page")


    def test_products_are_visible(self, driver):
        page = TrendyPage(driver)
        page.open_trendy()
        page.accept_cookies()
        page.wait_for_tags(3)

        assert page.are_products_visible()

        self.take_screenshot(driver, "trendy_products")


    def test_click_product_opens_pdp(self, driver):
        page = TrendyPage(driver)
        page.open_trendy()
        page.accept_cookies()
        page.wait_for_tags(3)

        clicked = page.click_product(index=0)
        page.wait_for_tags(3)

        assert clicked, "Nie udało się kliknąć produktu"
        assert "/products/" in driver.current_url