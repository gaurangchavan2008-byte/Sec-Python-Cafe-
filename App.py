
import streamlit as st
from datetime import datetime

# =========================
# BREW & BITE CAFE
# =========================

MENU_SIZE = 12
GST_RATE = 0.05

# Menu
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


# =========================
# PAGE SETTINGS
# =========================

st.set_page_config(
    page_title="Brew & Bite Cafe",
    page_icon="☕",
    layout="wide"
)


# =========================
# SESSION STATE
# =========================

if "order" not in st.session_state:
    st.session_state.order = []

if "bill_number" not in st.session_state:
    st.session_state.bill_number = 1

if "day_sales" not in st.session_state:
    st.session_state.day_sales = 0.0


# =========================
# FUNCTIONS
# =========================

def order_subtotal():
    total = 0.0

    for item in st.session_state.order:
        menu_item = menu[item["menu_index"]]
        total += menu_item["price"] * item["qty"]

    return total


def add_item(item_id, quantity):

    # Check if item already exists
    for item in st.session_state.order:

        if item["menu_index"] == item_id - 1:

            item["qty"] += quantity

            st.success(
                f"Updated: {menu[item_id - 1]['name']} "
                f"x {item['qty']}"
            )

            return

    # Add new item
    st.session_state.order.append({
        "menu_index": item_id - 1,
        "qty": quantity
    })

    st.success(
        f"Added: {menu[item_id - 1]['name']} "
        f"x {quantity}"
    )


def remove_item(index):
    if 0 <= index < len(st.session_state.order):

        removed_item = st.session_state.order.pop(index)

        name = menu[removed_item["menu_index"]]["name"]

        st.success(f"{name} removed from order.")


def generate_bill(customer_name, discount_code):

    if len(st.session_state.order) == 0:

        st.warning(
            "Your order is empty. Please add some items first."
        )

        return

    subtotal = order_subtotal()

    discount = 0.0

    # Discount
    if discount_code.strip().upper() == "CAFE10":

        discount = subtotal * 0.10

    elif discount_code.strip() != "":

        st.warning("Invalid discount code. No discount applied.")

    taxable = subtotal - discount

    gst = taxable * GST_RATE

    grand_total = taxable + gst

    bill_no = st.session_state.bill_number

    # =========================
    # BILL
    # =========================

    bill = []

    bill.append("========================================")
    bill.append("          BREW & BITE CAFE")
    bill.append("========================================")
    bill.append(f"Bill No: {bill_no}")

    if customer_name.strip():
        bill.append(f"Customer: {customer_name}")
    else:
        bill.append("Customer: Guest")

    bill.append(
        f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M')}"
    )

    bill.append("----------------------------------------")
    bill.append(
        f"{'Item':<22}{'Qty':>5}{'Amount':>12}"
    )
    bill.append("----------------------------------------")

    for item in st.session_state.order:

        menu_item = menu[item["menu_index"]]

        amount = menu_item["price"] * item["qty"]

        bill.append(
            f"{menu_item['name']:<22}"
            f"{item['qty']:>5}"
            f"Rs {amount:>9.2f}"
        )

    bill.append("----------------------------------------")
    bill.append(f"Subtotal:        Rs {subtotal:.2f}")

    if discount > 0:
        bill.append(
            f"Discount (10%):  -Rs {discount:.2f}"
        )

    bill.append(f"GST (5%):         Rs {gst:.2f}")
    bill.append("----------------------------------------")
    bill.append(f"GRAND TOTAL:      Rs {grand_total:.2f}")
    bill.append("----------------------------------------")
    bill.append("Thank you for visiting!")
    bill.append("========================================")

    bill_text = "\n".join(bill)

    # =========================
    # DISPLAY BILL
    # =========================

    st.success("Bill generated successfully!")

    st.subheader("🧾 Bill")

    st.code(bill_text, language="text")

    # =========================
    # SAVE BILL FOR DOWNLOAD
    # =========================

    filename = f"bill_{bill_no}.txt"

    st.download_button(
        label="⬇️ Download Bill",
        data=bill_text,
        file_name=filename,
        mime="text/plain"
    )

    # =========================
    # UPDATE SALES
    # =========================

    st.session_state.day_sales += grand_total

    st.session_state.bill_number += 1

    # Clear order after bill
    st.session_state.order.clear()


# =========================
# TITLE
# =========================

st.title("☕ Brew & Bite Cafe")

st.write(
    "Welcome to Brew & Bite Cafe! "
    "Select items, place your order and generate your bill."
)


# =========================
# SIDEBAR
# =========================

st.sidebar.title("📋 Cafe Menu")

page = st.sidebar.radio(
    "Select Option",
    [
        "🏠 Home",
        "📋 View Menu",
        "🛒 Order",
        "🧾 Current Order",
        "💰 Today's Sales"
    ]
)


# =========================
# HOME
# =========================

if page == "🏠 Home":

    st.header("Welcome to Brew & Bite Cafe ☕")

    st.write(
        "A simple cafe ordering and billing application."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Menu Items",
            MENU_SIZE
        )

    with col2:
        st.metric(
            "Items in Order",
            len(st.session_state.order)
        )

    with col3:
        st.metric(
            "Bills Generated",
            st.session_state.bill_number - 1
        )

    st.info(
        "Use the menu on the left to view items "
        "and place your order."
    )


# =========================
# VIEW MENU
# =========================

elif page == "📋 View Menu":

    st.header("📋 Cafe Menu")

    # Display menu by category

    categories = []

    for item in menu:

        if item["category"] not in categories:
            categories.append(item["category"])

    for category in categories:

        st.subheader(category)

        category_items = [
            item for item in menu
            if item["category"] == category
        ]

        for item in category_items:

            col1, col2, col3 = st.columns([1, 5, 2])

            with col1:
                st.write(f"**{item['id']}**")

            with col2:
                st.write(item["name"])

            with col3:
                st.write(f"₹{item['price']:.2f}")


# =========================
# ORDER
# =========================

elif page == "🛒 Order":

    st.header("🛒 Place Your Order")

    item_names = [
        f"{item['id']}. {item['name']} - ₹{item['price']:.2f}"
        for item in menu
    ]

    selected_item = st.selectbox(
        "Select Item",
        item_names
    )

    item_id = int(
        selected_item.split(".")[0]
    )

    quantity = st.number_input(
        "Quantity",
        min_value=1,
        max_value=50,
        value=1,
        step=1
    )

    if st.button(
        "➕ Add Item",
        type="primary"
    ):

        add_item(
            item_id,
            quantity
        )

    st.divider()

    if len(st.session_state.order) > 0:

        st.subheader("Current Order")

        for i, item in enumerate(
            st.session_state.order
        ):

            menu_item = menu[item["menu_index"]]

            amount = (
                menu_item["price"]
                * item["qty"]
            )

            st.write(
                f"**{menu_item['name']}** "
                f"x {item['qty']} = ₹{amount:.2f}"
            )


# =========================
# CURRENT ORDER
# =========================

elif page == "🧾 Current Order":

    st.header("🧾 Current Order")

    if len(st.session_state.order) == 0:

        st.info(
            "Your order is empty."
        )

    else:

        for i, item in enumerate(
            st.session_state.order
        ):

            menu_item = menu[item["menu_index"]]

            amount = (
                menu_item["price"]
                * item["qty"]
            )

            col1, col2, col3, col4 = st.columns(
                [4, 1, 2, 1]
            )

            with col1:
                st.write(
                    f"**{menu_item['name']}**"
                )

            with col2:
                st.write(
                    f"x {item['qty']}"
                )

            with col3:
                st.write(
                    f"₹{amount:.2f}"
                )

            with col4:

                if st.button(
                    "❌",
                    key=f"remove_{i}"
                ):

                    remove_item(i)

                    st.rerun()

        st.divider()

        subtotal = order_subtotal()

        st.subheader(
            f"Subtotal: ₹{subtotal:.2f}"
        )

        st.divider()

        # Customer details

        st.subheader("Customer Details")

        customer_name = st.text_input(
            "Customer Name",
            placeholder="Enter customer name"
        )

        discount_code = st.text_input(
            "Discount Code",
            placeholder="Enter CAFE10 for 10% discount