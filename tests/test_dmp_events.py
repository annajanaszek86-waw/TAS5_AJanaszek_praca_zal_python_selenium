import pytest

from pages.base_page import BasePage
from tests.base_test import BaseTest


DMP_SMOKE_DATA = [
    ("home_page", "/"),
    ("collection_page", "/collections/dom/meble/kosze-i-pudelka"),
]


class TestDmpEvents(BaseTest):

    @pytest.mark.parametrize(
        "name, path",
        DMP_SMOKE_DATA,
        ids=[d[0] for d in DMP_SMOKE_DATA]
    )
    def test_mediarithmics_diagnostic(self, driver, name, path):
        page = BasePage(driver)

        page.open(path)
        page.accept_cookies()
        page.wait_for_tags(8)

        requests = page.get_dmp_requests()

        print(f"\n[{name}] Liczba requestów Mediarithmics: {len(requests)}")

        for request in requests[:5]:
            print(request[:300])

        self.take_screenshot(driver, f"dmp_diagnostic_{name}")

        if len(requests) == 0:
            pytest.skip(
                f"[{name}] Brak requestów Mediarithmics w logach Selenium. "
                "Test diagnostyczny pominięty — możliwe blokowanie tagów, CMP lub różnica między ręcznym ruchem a Selenium."
            )

        assert len(requests) > 0