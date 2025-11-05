from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from utilities.config_reader import read_config


def test_extract_data(driver):
    base_url = read_config("DEFAULT", "base_url")
    username = read_config("USER_STANDARD", "username")
    password = read_config("USER_STANDARD", "password")

    # Login
    login_page = LoginPage(driver)
    login_page.open(base_url)
    login_page.login(username, password)

    # Inventory page actions
    inventory_page = InventoryPage(driver)
    inventory_page.add_items_to_cart(3)
    selected_items = inventory_page.get_added_item_names()


    with open("extracted_inventory.txt", "w") as f:
        for name in selected_items:
            f.write(name + "\n")

    assert len(selected_items) > 0, "No items were added to cart!"
    print(f"✅ Extracted {len(selected_items)} selected items to extracted_inventory.txt")
