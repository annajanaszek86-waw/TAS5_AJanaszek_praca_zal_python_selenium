import requests

from pages.pepco_club_page import PepcoClubPage
from tests.base_test import BaseTest


class TestPepcoClub(BaseTest):

    def test_pepco_club_page_opens(self, driver):
        page = PepcoClubPage(driver)
        page.open_club()
        page.accept_cookies()
        page.wait_for_tags(3)

        assert "pepco-club" in driver.current_url
        assert page.is_title_visible()

        self.take_screenshot(driver, "pepco_club_page")

    def test_app_store_link_is_visible(self, driver):
        page = PepcoClubPage(driver)
        page.open_club()
        page.accept_cookies()
        page.wait_for_tags(3)

        href = page.get_link(page.APP_STORE)

        assert href is not None
        assert "apple.com" in href

        self.take_screenshot(driver, "pepco_club_app_store")

    def test_google_play_link_is_visible(self, driver):
        page = PepcoClubPage(driver)
        page.open_club()
        page.accept_cookies()
        page.wait_for_tags(3)

        href = page.get_link(page.GOOGLE_PLAY)

        assert href is not None
        assert "play.google.com" in href

        self.take_screenshot(driver, "pepco_club_google_play")

    def test_app_store_link_is_active(self, driver):
        page = PepcoClubPage(driver)
        page.open_club()
        page.accept_cookies()
        page.wait_for_tags(3)

        href = page.get_link(page.APP_STORE)

        assert href is not None
        assert "apple.com" in href

        response = requests.get(href, timeout=10, allow_redirects=True)

        assert response.status_code < 400

    def test_google_play_link_is_active(self, driver):
        page = PepcoClubPage(driver)
        page.open_club()
        page.accept_cookies()
        page.wait_for_tags(3)

        href = page.get_link(page.GOOGLE_PLAY)

        assert href is not None
        assert "play.google.com" in href

        response = requests.get(href, timeout=10, allow_redirects=True)

        assert response.status_code < 400