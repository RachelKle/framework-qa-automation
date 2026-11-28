
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutPage(BasePage):

    # Localizadores
    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE = (By.ID, "continue")
    FINISH = (By.ID, "finish")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")
    COMPLETE_HEADER = (By.CSS_SELECTOR, ".complete-header")

    def __init__(self, driver):
        super().__init__(driver, timeout=20)

    
    
    def enter_customer(self, first, last, postal):
        self.type(self.FIRST_NAME, first)
        self.type(self.LAST_NAME, last)
        self.type(self.POSTAL_CODE, postal)

        self.click(self.CONTINUE)

        # Esperar el error o el resumen del checkout
        self.wait.until(
            EC.any_of(
                EC.visibility_of_element_located(self.ERROR),
                EC.visibility_of_element_located(self.FINISH)
            )
        )
    
    def finish_order(self):
        # Esperar que Finish esté disponible
        self.wait.until(
            EC.element_to_be_clickable(self.FINISH)
        ).click()

        # Esperar la confirmación de compra
        self.wait.until(
            EC.visibility_of_element_located(
                self.COMPLETE_HEADER
            )
        )

    def get_confirmation_message(self):
        return self.text_of(self.COMPLETE_HEADER)

    def get_error_message(self):
        return self.text_of(self.ERROR)



   
