# =====================================================================
# CDMU2313 Basic Programming for Designer
# Final Practical Assignment (40%) - Cafe Menu Ordering App (GUI)
#
# Student Name : TAN DONG
# Student ID   : 2507-1673 
# Menu theme   : Final Assignment: Ardon's Kopitiam
# Course: CDMU2313 Basic Programming for Designer
#
# INSTRUCTIONS
#   - Complete the SIX TODO sections marked below:
#       TODO 1-5 : program logic (lists, files, loops)
#       TODO 6   : build the app window in build_gui()
#   - Remove each placeholder "pass" and write your code in its place.
#   - Do NOT rename functions, parameters, constants or global variables,
#     and do NOT change the PROVIDED sections.
#   - Use the GUI Cheat Sheet in your assignment brief for TODO 6.
#   - Keep menu.txt in the same folder as this program.
# =====================================================================

from logging import root
import tkinter as tk
from tkinter import Label, messagebox

# ---------------- Constants (do not change) ----------------
MENU_FILE = "menu.txt"
ORDER_FILE = "orders.txt"
AVAILABLE = "Available"
SOLD_OUT = "Sold Out"

# Each menu item is stored as a list of 5 values:
#   [item_id, name, category, price, status]
#   e.g. ["M001", "Iced Latte", "Drink", 9.5, "Available"]
# The whole menu is a list of these lists (a 2D list).
# The current order is a list of [name, price] lists.


# =====================================================================
# TODO 1 - load_menu(filename)
#   Open the file, read each line, and build the menu list.
#   - Skip empty lines.
#   - Split each line by commas into 5 fields.
#   - Convert the price (4th field) to a float.
#   - Return the menu list.
#   The try/except is given: it shows an error if the file is missing.
# =====================================================================
def load_menu(filename):
    menu = []
    try:
        # TODO 1: write your code here
        file = open(filename, "r") 
        for line in file:
            line = line.strip()
            if line != "":
                item = line.split(",")
                item[3] = float(item[3])
                menu.append(item)
        file.close()
    except FileNotFoundError:
        messagebox.showerror("File Error", "Menu file not found.")
    return menu


# =====================================================================
# TODO 2 - search_item(menu, item_id)
#   Loop through the menu and return the INDEX of the item whose ID
#   matches item_id, ignoring upper/lower case (m001 = M001).
#   Return -1 if no item matches.
# =====================================================================
def search_item(menu, item_id):
    # TODO 2: write your code here
    for i in range(len(menu)):
        if menu[i][0].lower() == item_id.lower():
            return i
    return -1


# =====================================================================
# TODO 3 - add_to_order(menu, order, item_id)
#   Use search_item() to find the item.
#   - If not found: return the message "Item not found."
#   - If its status is SOLD_OUT: return "<name> is sold out."
#   - Otherwise: append [name, price] to the order list and
#     return "<name> added to order."
# =====================================================================
def add_to_order(menu, order, item_id):
    # TODO 3: write your code here
    index= search_item(menu,item_id)
    if index == -1:
        return "Item Not Found."
    item = menu[index]
    if item[4] == SOLD_OUT:
        return item[1] + " is sold out."
    order.append([item[1],item[3]])
    return item[1] + " added to order."


# =====================================================================
# TODO 4 - calculate_total(order)
#   Use a loop to add up the price of every item in the order.
#   Return the total (0.0 if the order is empty).
# =====================================================================
def calculate_total(order):
    # TODO 4: write your code here
    total = 0.0
    for item in order:
        total = total + item[1]
    return total


# =====================================================================
# TODO 5 - save_order(order, total, filename)
#   APPEND (mode "a") the order to the file so earlier orders are kept.
#   Write one line per item, e.g.   Iced Latte,9.50
#   then a final line,       e.g.   TOTAL,17.00
#   Use 2 decimal places for prices. Close the file.
#   (Study save_menu() below: it is a worked example of writing a file.)
# =====================================================================
def save_order(order, total, filename):
    # TODO 5: write your code here
    file = open(filename, "a")
    for item in order:
        file.write(item[0] + "," + format(item[1], ".2f") + "\n")
    file.write("TOTAL," + format(total, ".2f") + "\n")
    file.close()


# =====================================================================
# PROVIDED - worked examples (do not change)
# =====================================================================
def save_menu(menu, filename):
    """Worked example: write every item back in the same format."""
    file = open(filename, "w")
    for item in menu:
        line = item[0] + "," + item[1] + "," + item[2] + "," + \
               format(item[3], ".2f") + "," + item[4]
        file.write(line + "\n")
    file.close()


def toggle_status(menu, index):
    """Worked example: switch an item between Available and Sold Out."""
    if menu[index][4] == AVAILABLE:
        menu[index][4] = SOLD_OUT
    else:
        menu[index][4] = AVAILABLE
    return menu[index][1] + " is now " + menu[index][4] + "."


def format_item(item):
    """Worked example: build one display line for the menu list."""
    return item[0] + "   " + item[1].ljust(20) + "RM " + \
           format(item[3], ".2f").rjust(6) + "   " + item[4]


# =====================================================================
# PROGRAM DATA (provided - do not change)
# =====================================================================
menu = []          # the menu: a list of [id, name, category, price, status]
order = []         # the current order: a list of [name, price]

# These will hold your widgets. TODO 6 must create them.
menu_box = None      # Listbox that shows the menu
order_box = None     # Listbox that shows the current order
id_entry = None      # Entry where the user types an Item ID
total_label = None   # Label that shows the order total


# =====================================================================
# TODO 6 - build_gui(root)
#   Build the app window inside "root". Use the GUI Cheat Sheet.
#   MINIMUM required (you may add more, and you are encouraged to use
#   your own cafe name, colours and fonts to match your menu theme):
#
#   6a. Set the window title to your cafe's name.
#   6b. Two headings (Labels): "MENU" and "CURRENT ORDER".
#   6c. Two Listboxes: menu_box (width about 55) and order_box
#       (width about 30). Use font ("Courier", 10) so columns line up.
#   6d. A Label "Item ID:" and an Entry called id_entry.
#   6e. A Label called total_label with the text "Total: RM 0.00".
#   6f. Five Buttons linked to the PROVIDED button functions:
#         "Search"          -> on_search
#         "Add to Order"    -> on_add
#         "Sold Out On/Off" -> on_toggle
#         "Checkout"        -> on_checkout
#         "Save & Exit"     -> on_exit
#   Place every widget with .grid(row=..., column=...).
#   Keep the "global" line below so the provided functions can use
#   your widgets.
# =====================================================================
def build_gui(root):
    global menu_box, order_box, id_entry, total_label


    #6a. Cafe Name= Ardon's Kopitiam 
    root.title("Ardon's Kopitiam")

    tk.Label(root, text="Ardon's Kopitiam", font=("Georgia", 22, "bold"),
             bg="#264E3F", fg="white", pady=12).grid(row=0, column=0, columnspan=2, sticky="ew")



    #6b. Two headings (Labels) for the menu and current order
    tk.Label(root, text="MENU", font=("Arial", 12, "bold"),
             bg="#F7F5F0", fg="#264E3F").grid(row=1, column=0, pady=8)
    tk.Label(root, text="CURRENT ORDER", font=("Arial", 12, "bold"),
             bg="#F7F5F0", fg="#264E3F").grid(row=1, column=1, pady=8)



    #Add on (Kopitiam banner)
    tk.Label(root, text="Ardon's Kopitiam", font=("Gabriola", 34),
             bg="#264E3F", fg="white", pady=12).grid(row=0, column=0, columnspan=2, sticky="ew")



    #6c. Two Listboxes(width about 55) and order_box
#       (width about 30). Use font ("Courier", 10) so columns line up.
    menu_box = tk.Listbox(root, width=55, height=12, font=("Courier", 10),
                          bg="white", fg="#222222", selectbackground="#264E3F")

    menu_box.grid(row=2, column=0, padx=8)

    order_box = tk.Listbox(root, width=30, height=12, font=("Courier", 10),
                           bg="white", fg="#222222", selectbackground="#264E3F")

    order_box.grid(row=2, column=1, padx=8)



    #Add on (Top Banner Logo)
    logo = tk.PhotoImage(file="logo.png")
    banner = tk.Label(root, image=logo, text="   Ardon's Kopitiam", compound="left",
                      font=("Gabriola", 34), bg="#264E3F", fg="#E8D5A3", pady=8)
    banner.image = logo
    banner.grid(row=0, column=0, columnspan=2, sticky="ew")

    

    #6d. A Label "Item ID:" and an Entry called id_entry.
    tk.Label(root, text="Enter Item ID (e.g. M001)", font=("Arial", 12, "bold"),
             bg="#F7F5F0", fg="#222222").grid(row=4, column=0, columnspan=2, pady=5)
    id_entry = tk.Entry(root, width=20, font=("Arial", 18), justify="center",
                        bg="white", bd=2, relief="solid")
    id_entry.grid(row=5, column=0, columnspan=2, pady=5, ipady=5)
    id_entry.focus()



    #6e. A Label called total_label with the text "Total: RM 0.00".
    total_label = tk.Label(root, text="Total: RM 0.00", font=("Arial", 16, "bold"),
                           bg="#F7F5F0", fg="#264E3F")
    total_label.grid(row=3, column=1, pady=6)



    #6f. Five Buttons linked to the PROVIDED button functions:
    #         "Search"          -> on_search
    #         "Add to Order"    -> on_add
    #         "Sold Out On/Off" -> on_toggle
    #         "Checkout"        -> on_checkout
    #         "Save & Exit"     -> on_exit
    tk.Button(root, text="Search", font=("Arial", 11), bg="white",
              command=on_search).grid(row=6, column=0, sticky="ew", padx=8, pady=4)
    
    tk.Button(root, text="Add to Order", font=("Arial", 11, "bold"), bg="#264E3F", fg="white",
              command=on_add).grid(row=6, column=1, sticky="ew", padx=8, pady=4)
    
    tk.Button(root, text="Sold Out On/Off", font=("Arial", 11), bg="white",
              command=on_toggle).grid(row=7, column=0, sticky="ew", padx=8, pady=4)
    
    tk.Button(root, text="Checkout", font=("Arial", 11, "bold"), bg="#264E3F", fg="white",
              command=on_checkout).grid(row=7, column=1, sticky="ew", padx=8, pady=4)
    
    tk.Button(root, text="Save & Exit", font=("Arial", 11), bg="white",
              command=on_exit).grid(row=8, column=0, columnspan=2, sticky="ew", padx=8, pady=8)

# =====================================================================
# PROVIDED - button functions (do not change)
# Each button you create in TODO 6 must call one of these.
# =====================================================================
def refresh():
    """Redraw both Listboxes and the total."""
    if menu_box is None or order_box is None:
        return
    menu_box.delete(0, tk.END)
    for item in menu:
        menu_box.insert(tk.END, format_item(item))
    order_box.delete(0, tk.END)
    for name, price in order:
        order_box.insert(tk.END, name.ljust(20) + format(price, ".2f").rjust(7))
    total = calculate_total(order)
    if total is None:
        total = 0.0
    if total_label is not None:
        total_label.config(text="Total: RM " + format(total, ".2f"))


def get_id():
    if id_entry is None:
        return ""
    item_id = id_entry.get().strip()
    if item_id == "":
        messagebox.showwarning("Input needed", "Please type an Item ID.")
    return item_id


def on_search():
    item_id = get_id()
    if item_id == "":
        return
    index = search_item(menu, item_id)
    if index is None or index == -1:
        messagebox.showinfo("Search", "Item not found.")
    else:
        menu_box.selection_clear(0, tk.END)
        menu_box.selection_set(index)
        menu_box.see(index)
        messagebox.showinfo("Search", format_item(menu[index]))


def on_add():
    item_id = get_id()
    if item_id == "":
        return
    messagebox.showinfo("Add to Order", add_to_order(menu, order, item_id))
    refresh()


def on_toggle():
    item_id = get_id()
    if item_id == "":
        return
    index = search_item(menu, item_id)
    if index is None or index == -1:
        messagebox.showinfo("Sold Out On/Off", "Item not found.")
    else:
        messagebox.showinfo("Sold Out On/Off", toggle_status(menu, index))
        refresh()


def on_checkout():
    if len(order) == 0:
        messagebox.showwarning("Checkout", "The order is empty.")
        return
    total = calculate_total(order)
    save_order(order, total, ORDER_FILE)
    messagebox.showinfo("Checkout", "Order saved. Total: RM " + format(total, ".2f"))
    order.clear()
    refresh()


def on_exit():
    save_menu(menu, MENU_FILE)
    messagebox.showinfo("Save & Exit", "Menu saved. Goodbye!")
    window.destroy()


# =====================================================================
# START THE APP (provided - do not change)
# =====================================================================
if __name__ == "__main__":
    window = tk.Tk()
    menu = load_menu(MENU_FILE)
    build_gui(window)
    refresh()
    window.mainloop()
