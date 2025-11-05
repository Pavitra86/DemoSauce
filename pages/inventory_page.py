from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.add_to_cart_buttons = (By.XPATH, "//button[contains(text(),'Add to cart')]")
        self.cart_items = (By.CLASS_NAME, "inventory_item_name")

    def add_items_to_cart(self, count=3):
        buttons = self.wait.until(EC.presence_of_all_elements_located(self.add_to_cart_buttons))
        for i in range(min(count, len(buttons))):
            buttons[i].click()

    def get_added_item_names(self):
        added_buttons = self.driver.find_elements(By.XPATH, "//button[text()='Remove']")
        added_item_elements = []
        for btn in added_buttons:
            parent = btn.find_element(By.XPATH, "./ancestor::div[@class='inventory_item']")
            name = parent.find_element(By.CLASS_NAME, "inventory_item_name").text
            added_item_elements.append(name)
        return added_item_elements
