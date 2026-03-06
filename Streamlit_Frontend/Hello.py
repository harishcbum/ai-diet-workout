import streamlit as st

st.set_page_config(
    page_title="Hello",
    page_icon="👋",
)

# Simple UI improvements
st.markdown("""
    <style>
    .welcome-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-box {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
    <div class='welcome-header'>
        <h1>👋 Welcome to Diet Recommendation System!</h1>
    </div>
""", unsafe_allow_html=True)

st.sidebar.success("Select a recommendation app.")

# Main content with better formatting
st.markdown("""
    <div class='feature-box'>
        <h3>🔥 Transform Your Health with Personalized Diet & Workout Plans!</h3>
        <p>Tired of generic fitness advice that doesn't work for you? Our Diet and Workout Recommendation System is here to change the game. Powered by smart technology and tailored to your unique body, goals, and lifestyle — we help you eat right, train smart, and stay motivated.</p>
    </div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
        <div class='feature-box'>
            <h4>✅ Personalized Nutrition Plans</h4>
            <h4>✅ Smart Workout Routines</h4>
            <h4>✅ Progress Tracking & Daily Tips</h4>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
        <div class='feature-box'>
            <h4>✅ Suitable for All Ages</h4>
            <h4>✅ Home & Gym Options</h4>
            <h4>✅ Science-Based Approach</h4>
        </div>
    """, unsafe_allow_html=True)

st.markdown("""
    <div style='text-align: center; padding: 2rem; background: #f8f9fa; border-radius: 15px; margin-top: 2rem;'>
        <h3>💪 Your goals. Your pace. Your transformation.</h3>
        <p>Let's make fitness simple, effective, and sustainable — starting today!</p>
    </div>
""", unsafe_allow_html=True)