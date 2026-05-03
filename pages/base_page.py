import json
import time
from urllib.parse import unquote, urlparse, parse_qs

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    BASE_URL = "https://pepco.pl"

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)


    # 🔹 NAWIGACJA

    def open(self, path=""):
        url = self.BASE_URL + path
        self.driver.get(url)


    # 🔹 COOKIES / CMP

    def accept_cookies(self):
        try:
            button = self.wait.until(
                EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
            )
            self.driver.execute_script("arguments[0].scrollIntoView(true);", button)
            time.sleep(1)

            try:
                button.click()
            except:
                self.driver.execute_script("arguments[0].click();", button)

            time.sleep(2)
            return True
        except:
            return False


    # 🔹 ZAŁADOWANIE TAGÓW

    def wait_for_tags(self, seconds=3):
        """ŁADOWANIE TAGÓW/REQUWSTÓW."""
        time.sleep(seconds)


    # 🔹 SCREENSHOT

    def take_screenshot(self, name="screenshot"):
        self.driver.save_screenshot(f"screenshots/{name}.png")


    # 🔹 NETWORK LOGS

    def get_network_logs(self):
        """Pobiera logi performance (Chrome DevTools)."""
        return self.driver.get_log("performance")


    # 🔹 DMP REQUESTY

    def get_dmp_requests(self):
        """Filtruje requesty DMP."""
        logs = self.get_network_logs()
        requests = []

        for log in logs:
            try:
                message = json.loads(log["message"])["message"]

                if message.get("method") == "Network.requestWillBeSent":
                    url = message["params"]["request"]["url"]
                    decoded_url = unquote(url)

                    if "mediarithmics.com" in decoded_url:
                        requests.append(decoded_url)

            except:
                pass

        return requests


    # 🔹 CHECK PIXEL

    def check_pixel_fired(self):
        """Czy wystrzelił visits/pixel."""
        requests = self.get_dmp_requests()

        return any(
            "events.mediarithmics.com/v1/visits/pixel" in r
            for r in requests
        )


    # 🔹 PAGE PATH Z DMP

    def get_dmp_page_path(self):
        """Wyciąga page_path z requestu visits/pixel."""
        requests = self.get_dmp_requests()

        for request in requests:
            if "events.mediarithmics.com/v1/visits/pixel" in request:
                parsed = urlparse(request)
                params = parse_qs(parsed.query)

                page_param = params.get("page")

                if page_param:
                    value = page_param[0]

                    if value.startswith("jso-"):
                        value = value.replace("jso-", "", 1)

                    try:
                        data = json.loads(value)
                        return data.get("page_path")
                    except:
                        return None

        return None


    # 🔹 DEBUG (opcjonalne)

    def print_dmp_requests(self):
        """Debug – wypisuje requesty."""
        for r in self.get_dmp_requests():
            print(r)

