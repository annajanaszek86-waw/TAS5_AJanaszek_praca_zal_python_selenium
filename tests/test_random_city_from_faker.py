import pytest


def test_random_city_from_faker(driver, faker):
    """
    Test:
    1. Otwiera store locator
    2. Generuje losowe miasto (PL)
    3. Wpisuje w wyszukiwarkę
    4. Sprawdza czy input przyjął wartość
    """

    from pages.store_locator_page import StoreLocatorPage
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC

    page = StoreLocatorPage(driver)
    page.open_locator()
    page.accept_cookies()
    page.wait_for_tags(3)

    # 🔹 Faker PL
    faker = pytest.importorskip("faker").Faker("pl_PL")
    city = faker.city()

    print(f"Testuję miasto: {city}")

    # 🔹 input search
    search = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, "store-locator-search-input"))
    )

    search.clear()
    search.send_keys(city)

    page.wait_for_tags(3)

    # 🔹 walidacja – czy input ma wpisaną wartość
    value = search.get_attribute("value")

    assert value != "", "Pole wyszukiwania jest puste"
    assert isinstance(value, str)

    print(f"✔ wpisano: {value}")