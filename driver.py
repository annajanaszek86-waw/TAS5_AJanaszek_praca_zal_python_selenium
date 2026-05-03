import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_argument("--incognito")
    options.add_argument("--start-maximized")

    # 🔥 kluczowe dla DMP
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()