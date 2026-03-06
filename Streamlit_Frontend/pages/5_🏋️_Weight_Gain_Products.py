import streamlit as st
from ImageFinder.ImageFinder import get_images_links

st.set_page_config(page_title="Weight Gain Products", layout="wide")

st.markdown("""
    <style>
    .main-title {
        text-align: center;
        padding: 1.5rem;
        background: linear-gradient(135deg, #2E7D32 0%, #66BB6A 100%);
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
        height: 280px;
    }
    .product-card img {
        width: 120px;
        height: 120px;
        object-fit: cover;
        border-radius: 10px;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

if "cart" not in st.session_state:
    st.session_state.cart = []

st.markdown("<div class='main-title'><h1>🏋️ Weight Gain Products </h1></div>", unsafe_allow_html=True)

# 20 Weight Gain Products
products = [
    {"id": 101, "name": "Whey Protein Powder (2lb)", "price": 2499},
    {"id": 102, "name": "Mass Gainer (5lb)", "price": 3199},
    {"id": 103, "name": "Peanut Butter (1kg)", "price": 399},
    {"id": 104, "name": "Weight Gain Oats (1kg)", "price": 299},
    {"id": 105, "name": "Protein Shaker Bottle", "price": 349},
    {"id": 106, "name": "Creatine Monohydrate", "price": 1299},
    {"id": 107, "name": "Dry Fruits Mix (1kg)", "price": 799},
    {"id": 108, "name": "Protein Bars (12 pack)", "price": 499},
    {"id": 109, "name": "Full Cream Milk Powder", "price": 549},
    {"id": 110, "name": "Egg Protein Powder", "price": 1899},
    {"id": 111, "name": "Soy Protein Isolate", "price": 1699},
    {"id": 112, "name": "Almond Butter (500g)", "price": 699},
    {"id": 113, "name": "Cashew Nuts (500g)", "price": 699},
    {"id": 114, "name": "Premium Dates (1kg)", "price": 399},
    {"id": 115, "name": "Muscle Aminos (300g)", "price": 1199},
    {"id": 116, "name": "Pre Workout (30 serves)", "price": 1299},
    {"id": 117, "name": "Protein Pancake Mix", "price": 599},
    {"id": 118, "name": "Weight Gain Cookies", "price": 349},
    {"id": 119, "name": "BCAA (60 serves)", "price": 999},
    {"id": 120, "name": "Weight Gainer Smoothie", "price": 449},
]

for i in range(0, len(products), 4):
    cols = st.columns(4)
    for col, product in zip(cols, products[i:i+4]):
        with col:
            # Get image for product
            try:
                image_url = get_images_links(product["name"] + " supplement")
            except:
                image_url = "https://via.placeholder.com/120x120?text=Product"
            
            st.markdown(f"""
                <div class='product-card'>
                    <img src='{image_url}' onerror="this.src='https://via.placeholder.com/120x120?text=Product'">
                    <h4>{product['name'][:25]}</h4>
                    <p style='color: #2E7D32; font-size: 18px; font-weight: bold;'>₹{product['price']}</p>
                </div>
            """, unsafe_allow_html=True)
            
            if st.button("🛒 Add", key=f"gain_{product['id']}"):
                st.session_state.cart.append(product)
                st.success(f"✅ {product['name'][:15]} added!")
               

# Cart sidebar
with st.sidebar:
    st.markdown("### 🛒 Your Cart")
    st.markdown("---")
    if st.session_state.cart:
        total = 0
        for item in st.session_state.cart:
            st.write(f"• {item['name'][:15]} - ₹{item['price']}")
            total += item['price']
        st.markdown("---")
        st.markdown(f"### Total: ₹{total}")
        if st.button("Clear Cart"):
            st.session_state.cart = []
            
    else:
        st.info("Cart is empty")