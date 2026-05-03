from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CollectionPage(BasePage):
    """Strona kolekcji produktów."""

    TITLE = (By.CSS_SELECTOR, "h1")
    PRODUCT_LINK = (By.CSS_SELECTOR, "a[href*='/products/']")

    def open_collection(self, path):
        """Otwiera podaną kolekcję."""
        self.open(path)

    def get_title(self):
        """Pobiera tytuł kolekcji."""
        try:
            title = self.wait.until(
                EC.visibility_of_element_located(self.TITLE)
            )
            return title.text
        except:
            return None

    def are_products_visible(self):
        """Sprawdza, czy na stronie są produkty."""
        try:
            self.wait.until(
                EC.presence_of_element_located(self.PRODUCT_LINK)
            )
            products = self.driver.find_elements(*self.PRODUCT_LINK)
            return len(products) > 0
        except:
            return False

    def click_first_product(self):
        """Klika pierwszy produkt i zwraca jego URL."""
        products = self.driver.find_elements(*self.PRODUCT_LINK)

        if len(products) > 0:
            product_url = products[0].get_attribute("href")
            products[0].click()
            return product_url

        return None

    def click_filter(self, filter_name):
        """Klika filtr po nazwie, np. Rozmiar, Kolor."""
        filter_button = (
            By.XPATH,
            f"//button[contains(., '{filter_name}')]"
        )

        try:
            button = self.wait.until(
                EC.element_to_be_clickable(filter_button)
            )
            button.click()
            return True
        except:
            return False