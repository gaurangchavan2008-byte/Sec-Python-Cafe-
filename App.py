import streamlit as st
from datetime import datetime

# =========================================
# BREW & BITE CAFE
# =========================================

GST_RATE = 0.05

# Cafe Menu
menu = [
    {"id": 1, "name": "Espresso", "category": "Coffee", "price": 120.0},
    {"id": 2, "name": "Cappuccino", "category": "Coffee", "price": 160.0},
    {"id": 3, "name": "Cafe Latte", "category": "Coffee", "price": 170.0},
    {"id": 4, "name": "Cold Coffee", "category": "Coffee", "price": 180.0},
    {"id": 5, "name": "Masala Chai", "category": "Tea", "price": 60.0},
    {"id": 6, "name": "Green Tea", "category": "Tea", "price": 80.0},
    {"id": 7, "name": "Veg Sandwich", "category": "Snacks", "price": 110.0},
    {"id": 8, "name": "French Fries", "category": "Snacks", "price": 99.0},
    {"id": 9, "name": "Veg Burger", "category": "Snacks", "price": 130.0},
    {"id": 10, "name": "Chocolate Brownie", "category": "Dessert", "price": 140.0},
    {"id": 11, "name": "Cheesecake Slice", "category": "Dessert", "price": 190.0},
    {"id": 12, "name": "Ice Cream Scoop", "category": "Dessert", "price": 70.0}
]


# =========================================
# STREAMLIT SETTINGS
# =========================================

st.set_page_config(
    page_title="Brew & Bite Cafe",
    page_icon="☕",
    layout="wide"
)


# =========================================
# SESSION VARIABLES
# =========================================

if "order" not in st.session_state:
    st.session_state.order = []

if "bill_number" not in st.session_state:
    st.session_state.bill_number = 1

if "total_sales" not in st.session_state:
    st.session_state.total_sales = 0.0


# =========================================
# FUNCTIONS
# =========================================

def calculate_subtotal():
    total = 0.0

    for order_item in st.session_state.order:
        index = order_item["menu_index"]
        quantity = order_item["qty"]

        total = total + (
            menu[index]["price"] * quantity
        )

    return total


def add_item(item_id, quantity):

    index = item_id - 1

    # Check whether item already exists
    for order_item in st.session_state.order:

        if order_item["menu_index"] == index:

            order_item["qty"] = (
                order_item["qty"] + quantity
            )

            st.success(
                "Updated: "
                + menu[index]["name"]
                + " x "
                + str(order_item["qty"])
            )

            return

    # Add new item
    new_item = {
        "menu_index": index,
        "qty": quantity
    }

    st.session_state.order.append(new_item)

    st.success(
        "Added: "
        + menu[index]["name"]
        + " x "
        + str(quantity)
    )


def remove_item(position):

    if position >= 0 and position < len(st.session_state.order):

        removed = st.session_state.order.pop(position)

        item_name = menu[
            removed["menu_index"]
        ]["name"]

        st.success(
            item_name + " removed from order."
        )


def create_bill(customer_name, discount_code):

    if len(st.session_state.order) == 0:

        st.warning(
            "Please add items before generating the bill."
        )

        return

    subtotal = calculate_subtotal()

    discount = 0.0

    # Discount code
    if discount_code.strip().upper() == "CAFE10":

        discount = subtotal * 0.10

    elif discount_code.strip() != "":

        st.warning(
            "Invalid discount code."
        )

    taxable_amount = subtotal - discount

    gst = taxable_amount * GST_RATE

    grand_total = taxable_amount + gst

    bill_no = st.session_state.bill_number

    # =====================================
    # CREATE BILL TEXT
    # =====================================

    bill = ""

    bill = bill + "========================================\n"
    bill = bill + "          BREW & BITE CAFE\n"
    bill = bill + "========================================\n"

    bill = bill + "Bill No: " + str(bill_no) + "\n"

    if customer_name.strip() != "":
        bill = bill + "Customer: " + customer_name + "\n"
    else:
        bill = bill + "Customer: Guest\n"

    current_time = datetime.now().strftime(
        "%d-%m-%Y %H:%M"
    )

    bill = bill + "Date: " + current_time + "\n"

    bill = bill + "----------------------------------------\n"

    bill = bill + (
        "{:<22} {:>5} {:>10}\n".format(
            "Item",
            "Qty",
            "Amount"
        )
    )

    bill = bill + "----------------------------------------\n"

    # Add ordered items
    for order_item in st.session_state.order:

        index = order_item["menu_index"]
        quantity = order_item["qty"]

        item_name = menu[index]["name"]
        item_price = menu[index]["price"]

        amount = item_price * quantity

        bill = bill + (
            "{:<22} {:>5} Rs {:>7.2f}\n".format(
                item_name,
                quantity,
                amount
            )
        )

    bill = bill + "----------------------------------------\n"

    bill = bill + (
        "Subtotal:        Rs {:.2f}\n".format(
            subtotal
        )
    )

    if discount > 0:

        bill = bill + (
            "Discount (10%):  -Rs {:.2f}\n".format(
                discount
            )
        )

    bill = bill + (
        "GST (5%):        Rs {:.2f}\n".format(
            gst
        )
    )

    bill = bill + "----------------------------------------\n"

    bill = bill + (
        "GRAND TOTAL:     Rs {:.2f}\n".format(
            grand_total
        )
    )

    bill = bill + "----------------------------------------\n"

    bill = bill + "Thank you for visiting!\n"

    bill = bill + "========================================\n"

    # =====================================
    # SHOW BILL
    # =====================================

    st.success(
        "Bill generated successfully!"
    )

    st.subheader("🧾 Bill")

    st.code(
        bill,
        language="text"
    )

    # =====================================
    # DOWNLOAD BILL
    # =====================================

    file_name = "bill_" + str(bill_no) + ".txt"

    st.download_button(
        label="Download Bill",
        data=bill,
        file_name=file_name,
        mime="text/plain"
    )

    # =====================================
    # UPDATE SALES
    # =====================================

    st.session_state.total_sales = (
        st.session_state.total_sales
        + grand_total
    )

    st.session_state.bill_number = (
        st.session_state.bill_number
        + 1
    )

    # Clear order
    st.session_state.order = []


# =========================================
# TITLE
# =========================================

st.title("☕ Brew & Bite Cafe")

st.write(
    "Cafe Ordering and Billing System"
)


# =========================================
# SIDEBAR
# =========================================

st.sidebar.title("Cafe Menu")

page = st.sidebar.radio(
    "Select Option",
    [
        "Home",
        "View Menu",
        "Order",
        "Current Order",
        "Today's Sales"
    ]
)


# =========================================
# HOME
# =========================================

if page == "Home":

    st.header(
        "Welcome to Brew & Bite Cafe ☕"
    )

    st.write(
        "Use the menu on the left to place your order."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Menu Items",
            len(menu)
        )

    with col2:

        st.metric(
            "Items in Current Order",
            len(st.session_state.order)
        )

    with col3:

        st.metric(
            "Bills Generated",
            st.session_state.bill_number - 1
        )


# =========================================
# VIEW MENU
# =========================================

elif page == "View Menu":

    st.header("📋 Cafe Menu")

    categories = [
        "Coffee",
        "Tea",
        "Snacks",
        "Dessert"
    ]

    for category in categories:

        st.subheader(category)

        for item in menu:

            if item["category"] == category:

                col1, col2, col3 = st.columns(
                    [1, 5, 2]
                )

                with col1:
                    st.write(
                        str(item["id"])
                    )

                with col2:
                    st.write(
                        item["name"]
                    )

                with col3:
                    st.write(
                        "₹{:.2f}".format(
                            item["price"]
                        )
                    )


# =========================================
# ORDER
# =========================================

elif page == "Order":

    st.header("🛒 Place Your Order")

    item_options = []

    for item in menu:

        option = (
            str(item["id"])
            + ". "
            + item["name"]
            + " - ₹"
            + "{:.2f}".format(item["price"])
        )

        item_options.append(option)

    selected = st.selectbox(
        "Select Item",
        item_options
    )

    selected_id = int(
        selected.split(".")[0]
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        max_value=50,
        value=1,
        step=1
    )

    if st.button(
        "Add Item",
        type="primary"
    ):

        add_item(
            selected_id,
            quantity
        )


# =========================================
# CURRENT ORDER
# =========================================

elif page == "Current Order":

    st.header("🧾 Current Order")

    if len(st.session_state.order) == 0:

        st.info(
            "Your order is empty."
        )

    else:

        for i in range(
            len(st.session_state.order)
        ):

            order_item = (
                st.session_state.order[i]
            )

            index = order_item["menu_index"]
            quantity = order_item["qty"]

            item_name = menu[index]["name"]

            amount = (
                menu[index]["price"]
                * quantity
            )

            col1, col2, col3, col4 = st.columns(
                [4, 1, 2, 1]
            )

            with col1:

                st.write(
                    "**" + item_name + "**"
                )

            with col2:

                st.write(
                    "x " + str(quantity)
                )

            with col3:

                st.write(
                    "₹{:.2f}".format(amount)
                )

            with col4:

                if st.button(
                    "Remove",
                    key="remove_" + str(i)
                ):

                    remove_item(i)

                    st.rerun()

        st.divider()

        subtotal = calculate_subtotal()

        st.subheader(
            "Subtotal: ₹{:.2f}".format(
                subtotal
            )
        )

        st.divider()

        # Customer name
        customer_name = st.text_input(
            "Customer Name",
            placeholder="Enter customer name"
        )

        # Discount
        discount_code = st.text_input(
            "Discount Code",
            placeholder="Enter CAFE10 for 10% discount"
        )

        # Calculate preview
        discount = 0.0

        if discount_code.strip().upper() == "CAFE10":

            discount = subtotal * 0.10

        taxable = subtotal - discount

        gst = taxable * GST_RATE

        grand_total = taxable + gst

        st.write(
            "Subtotal: ₹{:.2f}".format(
                subtotal
            )
        )

        if discount > 0:

            st.write(
                "Discount: -₹{:.2f}".format(
                    discount
                )
            )

        st.write(
            "GST (5%): ₹{:.2f}".format(
                gst
            )
        )

        st.subheader(
            "Grand Total: ₹{:.2f}".format(
                grand_total
            )
        )

        if st.button(
            "Generate Bill",
            type="primary"
        ):

            create_bill(
                customer_name,
                discount_code
            )


# =========================================
# TODAY'S SALES
# =========================================

elif page == "Today's Sales":

    st.header("💰 Today's Sales")

    bills = (
        st.session_state.bill_number - 1
    )

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Bills Generated",
            bills
        )

    with col2:

        st.metric(
            "Total Sales",
            "₹{:.2f}".format(
                st.session_state.total_sales
            )
        )

    if bills == 0:

        st.info(
            "No bills have been generated yet."
        )

    else:

        st.success(
            "Total Sales: ₹{:.2f}".format(
                st.session_state.total_sales
            )
        )