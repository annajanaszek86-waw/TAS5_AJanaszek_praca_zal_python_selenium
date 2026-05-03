"""
Klasa bazowa dla testów.
Zawiera proste logi oraz metodę do zapisu screenshota.
"""

import os


class BaseTest:

    def setup_method(self, method):
        print(f"\nStart testu: {method.__name__}")

    def teardown_method(self, method):
        print(f"Koniec testu: {method.__name__}")

    def take_screenshot(self, driver, name):
        os.makedirs("screenshots", exist_ok=True)
        path = f"screenshots/{name}.png"
        driver.save_screenshot(path)
        return path