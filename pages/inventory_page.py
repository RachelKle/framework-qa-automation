from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".title")
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    ADD_BACKPACK = (By.ID, "add-to-cart-sauce-labs-backpack")

    def title(self):
        return self.text_of(self.TITLE)

    def item_count(self):
        return len(self.driver.find_elements(*self.ITEMS))

    def add_backpack(self):
        self.click(self.ADD_BACKPACK)

    def cart_count(self):
        badges = self.driver.find_elements(*self.CART_BADGE)
        return badges[0].text if badges else "0"

    def open_cart(self):
        self.click(self.CART_LINK)
