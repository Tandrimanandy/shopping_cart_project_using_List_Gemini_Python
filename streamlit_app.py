# streamlit_app.py
# Web interface built with Streamlit.
# It reuses cart_operations.py and ai_assistant.py.
# Colours, animations and card layouts live in ui_theme.py.

import streamlit as st

from cart_operations import (
    add_product,
    search_product,
    search_product_by_name,
    update_quantity,
    delete_product,
    clear_cart,
    calculate_subtotal,
    calculate_bill,
    count_products,
    count_total_quantity,
    average_product_price,
    find_expensive_product,
    find_cheapest_product,
    sort_by_price,
    apply_coupon,
)
from ai_assistant import (
    analyze_cart,
    budget_recommendation,
    compare_products,
    shopping_advice,
    suggest_shopping_list,
)
from ui_theme import (
    apply_theme,
    bullets,
    hero,
    render_bill,
    render_item,
    sidebar_brand,
)

# ======================================
# PAGE CONFIGURATION
# ======================================
st.set_page_config(
    page_title="AI Shopping Cart",
    layout="wide",
)
apply_theme()

# ======================================
# SESSION STATE (cart lives in memory)
# ======================================
if "cart" not in st.session_state:
    st.session_state.cart = []

if "coupon_code" not in st.session_state:
    st.session_state.coupon_code = ""

cart = st.session_state.cart


# ======================================
# HELPER: show a Gemini answer in a panel
# ======================================
def show_ai_result(text):
    with st.container(border=True):
        st.markdown(text)


# ======================================
# HEADER
# ======================================
hero(
    eyebrow="Smart Shopping Console",
    title="AI Shopping Cart",
    accent="Application",
    subtitle="Python List CRUD Application with Google Gemini AI",
)

# ======================================
# SIDEBAR NAVIGATION
# ======================================
sidebar_brand()

menu = st.sidebar.radio(
    "Shopping Dashboard",
    [
        "Home",
        "Add Product",
        "View Cart",
        "Update Product",
        "Delete Product",
        "Search Product",
        "Billing",
        "Cart Analytics",
        "AI Shopping Assistant",
    ],
)

# ======================================
# HOME
# ======================================
if menu == "Home":
    st.subheader("Shopping Dashboard")

    col1, col2, col3 = st.columns(3)
    col1.metric("Unique Products", count_products(cart))
    col2.metric("Total Quantity", count_total_quantity(cart))
    col3.metric("Subtotal", f"Rs. {calculate_subtotal(cart):,.2f}")

    st.divider()
    st.subheader("Welcome to Smart Shopping")
    st.write("Manage your shopping cart and get AI-powered shopping recommendations.")

    bullets([
        "Add, update and remove products in your cart",
        "Search, sort and filter items by name, price or quantity",
        "Apply coupon codes and generate a final bill",
        "Get AI-powered analysis and suggestions from Google Gemini",
    ])

    if len(cart) == 0:
        st.info("Start by adding some products to your cart.")

# ======================================
# ADD PRODUCT
# ======================================
elif menu == "Add Product":
    st.subheader("Add New Product")

    with st.form("add_product_form"):
        product_id = st.number_input("Product ID", min_value=1, step=1)
        name = st.text_input("Product Name")
        price = st.number_input("Price", min_value=0.01, step=1.0, format="%.2f")
        quantity = st.number_input("Quantity", min_value=1, step=1)
        submitted = st.form_submit_button("Add To Cart")

    if submitted:
        existing = search_product(cart, int(product_id))

        # Same ID with a different name or price is not allowed
        if existing is not None and (
            existing[1] != name.strip() or existing[2] != price
        ):
            st.error(
                "This ID belongs to a different product. "
                "Use another ID or update the existing product."
            )
        else:
            message = add_product(
                cart,
                int(product_id),
                name,
                float(price),
                int(quantity),
            )
            if "successfully" in message or "updated" in message:
                st.success(message)
            else:
                st.error(message)

# ======================================
# VIEW CART
# ======================================
elif menu == "View Cart":
    st.subheader("Shopping Cart")

    if len(cart) == 0:
        st.warning("Your cart is empty")
    else:
        for item in cart:
            render_item(item)

        st.divider()
        st.subheader(f"Subtotal: Rs. {calculate_subtotal(cart):,.2f}")

# ======================================
# UPDATE PRODUCT
# ======================================
elif menu == "Update Product":
    st.subheader("Update Product")

    if len(cart) == 0:
        st.warning("Cart is empty")
    else:
        product_id = st.selectbox("Select Product ID", [item[0] for item in cart])
        quantity = st.number_input("New Quantity", min_value=1, step=1)

        if st.button("Update Quantity"):
            st.info(update_quantity(cart, product_id, int(quantity)))

# ======================================
# DELETE PRODUCT
# ======================================
elif menu == "Delete Product":
    st.subheader("Remove Product")

    if len(cart) == 0:
        st.warning("Cart is empty")
    else:
        product_id = st.selectbox("Select Product ID", [item[0] for item in cart])

        if st.button("Delete Product"):
            st.info(delete_product(cart, product_id))

# ======================================
# SEARCH PRODUCT
# ======================================
elif menu == "Search Product":
    st.subheader("Search Product")

    keyword = st.text_input("Enter product name")

    if st.button("Search"):
        if keyword.strip() == "":
            st.warning("Enter a product name")
        else:
            matches = search_product_by_name(cart, keyword.strip())
            if len(matches) == 0:
                st.warning("No matching product")
            for item in matches:
                render_item(item)

# ======================================
# BILLING
# ======================================
elif menu == "Billing":
    st.subheader("Billing and Coupons")

    subtotal = calculate_subtotal(cart)
    st.write(f"Subtotal: Rs. {subtotal:,.2f}")

    coupon_text = st.text_input("Enter coupon code", key="coupon_input")

    col1, col2 = st.columns(2)
    if col1.button("Apply Coupon"):
        st.session_state.coupon_code = coupon_text.strip()
    if col2.button("Remove Coupon"):
        st.session_state.coupon_code = ""

    # The discount is recalculated on every run,
    # so it updates automatically when the cart changes.
    discount = 0
    if st.session_state.coupon_code != "":
        discount, message = apply_coupon(cart, st.session_state.coupon_code)
        if discount > 0:
            st.success(f"{message} (code: {st.session_state.coupon_code.upper()})")
        else:
            st.warning(message)

    if st.button("Generate Final Bill"):
        if len(cart) == 0:
            st.warning("Cart is empty")
        else:
            bill_subtotal, bill_discount, tax, final_amount = calculate_bill(
                cart, discount, 5
            )
            render_bill(bill_subtotal, bill_discount, tax, final_amount, 5)

# ======================================
# CART ANALYTICS
# ======================================
elif menu == "Cart Analytics":
    st.subheader("Cart Analytics")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("Unique Products", count_products(cart))
        st.metric("Total Quantity", count_total_quantity(cart))
        st.metric("Average Product Price", f"Rs. {average_product_price(cart):,.2f}")
    with col2:
        st.metric("Subtotal", f"Rs. {calculate_subtotal(cart):,.2f}")

    st.divider()

    if len(cart) > 0:
        expensive = find_expensive_product(cart)
        cheapest = find_cheapest_product(cart)
        bullets([
            f"Most expensive: {expensive[1]} (Rs. {expensive[2]:,.2f})",
            f"Cheapest: {cheapest[1]} (Rs. {cheapest[2]:,.2f})",
        ])
    else:
        st.info("Add products to see analytics")

    if st.button("Sort By Price"):
        st.info(sort_by_price(cart))

# ======================================
# AI SHOPPING ASSISTANT
# ======================================
elif menu == "AI Shopping Assistant":
    st.subheader("Gemini AI Shopping Assistant")

    feature = st.selectbox(
        "Select AI Feature",
        [
            "Analyze My Cart",
            "Budget Recommendation",
            "Compare Products",
            "Ask Shopping Question",
            "Generate Shopping List",
        ],
    )

    if feature == "Analyze My Cart":
        if st.button("Analyze Cart"):
            if len(cart) == 0:
                st.warning("Add products first")
            else:
                with st.spinner("Gemini is analyzing..."):
                    result = analyze_cart(cart)
                show_ai_result(result)

    elif feature == "Budget Recommendation":
        budget = st.number_input("Your Shopping Budget", min_value=1.0)
        if st.button("Get Recommendation"):
            with st.spinner("Gemini is thinking..."):
                result = budget_recommendation(cart, budget)
            show_ai_result(result)

    elif feature == "Compare Products":
        if st.button("Compare My Products"):
            if len(cart) < 2:
                st.warning("Add at least two products")
            else:
                with st.spinner("Comparing products..."):
                    result = compare_products(cart)
                show_ai_result(result)

    elif feature == "Ask Shopping Question":
        question = st.text_area("Ask your shopping question")
        if st.button("Ask Gemini"):
            if question.strip() == "":
                st.warning("Enter a question")
            else:
                with st.spinner("Generating answer..."):
                    result = shopping_advice(cart, question)
                show_ai_result(result)

    elif feature == "Generate Shopping List":
        budget = st.number_input("Shopping Budget", min_value=1.0, key="list_budget")
        purpose = st.text_input("Shopping Purpose")
        if st.button("Generate List"):
            if purpose.strip() == "":
                st.warning("Enter shopping purpose")
            else:
                with st.spinner("Preparing your list..."):
                    result = suggest_shopping_list(budget, purpose)
                show_ai_result(result)

# ======================================
# SIDEBAR: CLEAR CART
# ======================================
st.sidebar.divider()
if st.sidebar.button("Clear Entire Cart"):
    st.sidebar.info(clear_cart(cart))
    st.session_state.coupon_code = ""