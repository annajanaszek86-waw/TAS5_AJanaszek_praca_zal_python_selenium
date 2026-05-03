import json
import time
from urllib.parse import unquote

from pages.base_page import BasePage
from tests.base_test import BaseTest


class TestDmpDetector(BaseTest):

    def test_mediarithmics_visits_pixel_after_consent(self, driver):
        page = BasePage(driver)

        page.open("/")
        page.wait_for_tags(4)

        page.accept_cookies()

        # czyścimy wcześniejsze logi
        driver.get_log("performance")

        time.sleep(8)

        logs = driver.get_log("performance")
        requests = []

        for log in logs:
            try:
                msg = json.loads(log["message"])["message"]

                if msg.get("method") == "Network.requestWillBeSent":
                    url = msg.get("params", {}).get("request", {}).get("url", "")
                    decoded = unquote(url)

                    if "mediarithmics" in decoded:
                        requests.append(decoded)
            except:
                pass

        print(f"Requestów Mediarithmics: {len(requests)}")

        for request in requests[:5]:
            print(request[:300])

        visits = [
            r for r in requests
            if "events.mediarithmics.com/v1/visits/pixel" in r
        ]

        assert len(requests) > 0, "Brak requestów Mediarithmics"
        assert len(visits) > 0, "Brak visits/pixel po akceptacji zgody"

        assert "page_path" in visits[0]
        assert "page_type" in visits[0]

        self.take_screenshot(driver, "dmp_detector_visits_pixel")