import streamlit as st

st.set_page_config(page_title="Cart & Checkout", layout="wide")

st.markdown("""
    <style>
    .main-title {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #FF6B6B 0%, #4ECDC4 100%);
        border-radius: 15px;
        color: white;
        margin-bottom: 2rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if "cart" not in st.session_state:
    st.session_state.cart = []
if "show_checkout" not in st.session_state:
    st.session_state.show_checkout = False

st.markdown("<div class='main-title'><h1>🛒 Your Cart</h1></div>", unsafe_allow_html=True)

# Cart items
if len(st.session_state.cart) == 0:
    st.info("Your cart is empty")
else:
    total = 0
    for idx, item in enumerate(st.session_state.cart):
        col1, col2, col3 = st.columns([3, 1, 1])
        with col1:
            st.write(f"**{item['name']}**")
        with col2:
            st.write(f"₹{item['price']}")
        with col3:
            if st.button("Remove", key=f"btn_{idx}"):  # Simple button
                st.session_state.cart.pop(idx)
        total += item["price"]
        st.markdown("---")
    
    st.markdown(f"### Total: ₹{total}")
    
    if st.button("Checkout"):
        st.session_state.show_checkout = True

# Checkout form
if st.session_state.show_checkout and len(st.session_state.cart) > 0:
    st.markdown("---")
    st.markdown("### Delivery Address")
    
    with st.form("address_form"):
        name = st.text_input("Name")
        phone = st.text_input("Phone")
        address = st.text_area("Address")
        city = st.text_input("City")
        pincode = st.text_input("Pincode")
        
        if st.form_submit_button("Place Order"):
            if name and phone and address and city and pincode:
                st.balloons()
                st.success("Order Placed!")
                st.session_state.cart = []
                st.session_state.show_checkout = False
            else:
                st.error("Fill all fields")

# Simple home link
st.markdown("---")
st.markdown("[← Go to Home](/)")