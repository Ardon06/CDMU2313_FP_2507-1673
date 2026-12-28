##CDMU2313 Basic Programming FINAL PRACTICAL ASSIGNMENT: CAFÉ MENU ORDERING APP
# Ardon's Kopitiam - Menu Ordering App

- **Name:** TAN DONG
- **Student ID:** 2507-1673
- **Menu theme:** Malaysian Kopitiam
- **Course:** CDMU2313 Basic Programming for Designer
- **Course Leader:** MOHD FAIZ BIN ALIAS



## How to run

1. Keep `cafe_app_2507-1673.py` ,`menu.txt`, `logo.png` in the same folder.
2. Open a terminal in that folder.
3. Run `python cafe_app_2507-1673.py`.

Type an Item ID, then click Search, Add to Order or Sold Out On/Off.
Click Checkout to save the order, or Save & Exit to save the menu and close.

## Files

- `cafe_app_2507-1673.py`: the program
- `menu.txt`: the 10-item menu
- `orders.txt`: saved orders from testing
- `logo.png` the logo in the banner

## The five functions

- **load_menu(filename)**: 
reads the menu file line by line, splits each line by commas, converts the price to a float and returns a 2D list.

- **search_item(menu, item_id)**: 
loops through the menu and returns the index of the matching ID, ignoring upper and lower case. It returns -1 if there is no match.

- **add_to_order(menu, order, item_id)**:
uses search_item() to find the item. It rejects a missing or sold-out item, otherwise it adds [name, price] to the order.

- **calculate_total(order)**: 
uses a loop to add up the prices in the order.

- **save_order(order, total, filename)**: 
appends each ordered item and a TOTAL line to orders.txt.
