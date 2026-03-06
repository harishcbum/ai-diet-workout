import streamlit as st
from ImageFinder.ImageFinder import get_images_links

st.set_page_config(page_title="Maintain Weight Products", layout="wide")

st.markdown("""
    <style>
    .main-title {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #2196F3 0%, #64B5F6 100%);
        border-radius: 15px;
        color: white;
        margin-bottom: 2rem;
    }
    .product-card {
        background: white;
        padding: 1rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        text-align: center;
        margin: 0.5rem 0;
    }
    </style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = []

st.markdown("<div class='main-title'><h1>⚖️ Maintain Weight Products</h1></div>", unsafe_allow_html=True)

products = [
    {"id": 201, "name": "Multigrain Oats (1kg)", "price": 299},
    {"id": 202, "name": "Brown Rice (5kg)", "price": 249},
    {"id": 203, "name": "Extra Virgin Olive Oil", "price": 799},
    {"id": 204, "name": "Greek Yogurt (500g)", "price": 199},
    {"id": 205, "name": "Mixed Nuts (500g)", "price": 699},
    {"id": 206, "name": "Chia Seeds (500g)", "price": 299},
    {"id": 207, "name": "Flax Seeds (500g)", "price": 249},
    {"id": 208, "name": "Quinoa Grain (1kg)", "price": 399},
    {"id": 209, "name": "Green Tea (100 bags)", "price": 299},
    {"id": 210, "name": "Whole Wheat Bread", "price": 199},
    {"id": 211, "name": "Natural Peanut Butter", "price": 399},
    {"id": 212, "name": "Low Fat Milk (1L)", "price": 249},
    {"id": 213, "name": "Fruit & Nut Muesli", "price": 349},
    {"id": 214, "name": "Healthy Snack Bars", "price": 299},
    {"id": 215, "name": "Digestive Biscuits", "price": 199},
    {"id": 216, "name": "Protein Roti Mix", "price": 499},
    {"id": 217, "name": "Cold Pressed Coconut Oil", "price": 449},
    {"id": 218, "name": "Premium Yoga Mat", "price": 899},
    {"id": 219, "name": "Resistance Band Set", "price": 399},
    {"id": 220, "name": "Fitness Skipping Rope", "price": 349},
]

for i in range(0, len(products), 4):
    cols = st.columns(4)
    for col, product in zip(cols, products[i:i+4]):
        with col:
            try:
                image_url = get_images_links(product["name"] + " healthy food")
            except:
                image_url = "https://via.placeholder.com/150?text=Product"
            
            st.image(image_url, width=150)
            st.subheader(product["name"])
            st.write(f"₹ {product['price']}")
            
            # NO rerun() here
            if st.button("🛒 Add to Cart", key=product["id"]):
                st.session_state.cart.append(product)
                st.success("Added to cart")

# Cart sidebar - NO rerun() here either
with st.sidebar:
    st.markdown("### 🛒 Your Cart")
    if st.session_state.cart:
        total = 0
        for item in st.session_state.cart:
            st.write(f"{item['name']} - ₹{item['price']}")
            total += item['price']
        st.markdown(f"**Total: ₹{total}**")
        if st.button("Clear Cart"):
            st.session_state.cart = []  # Just clear, no rerun
            st.success("Cart cleared!")
    else:
        st.info("Cart is empty")