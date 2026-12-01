import streamlit as st
from datetime import datetime

# ==========================================
# BREW & BITE CAFE
# ==========================================

MENU_SIZE = 12
GST_RATE = 0.05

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


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Brew & Bite Cafe",
    page_icon="☕",
    layout="wide"
)


# ==========================================
# SESSION STATE
# ==========================================

if "order" not in st.session_state:
    st.session_state.order = []

if "bill_number" not in st.session_state:
    st.session_state.bill_number = 1

if "day_sales" not in st.session_state:
    st.session_state.day_sales = 0.0


# ==========================================
# FUNCTIONS
# ==========================================

def order_subtotal():
    total = 0.0

    for item in st.session_state.order:
        menu_item = menu[item["menu_index"]]
        total += menu_item["price"] * item["qty"]

    return total


def add_item(item_id, quantity):

    for item in st.session_state.order:

        if item["menu_index"] == item_id - 1:

            item["qty"] += quantity

            st.success(