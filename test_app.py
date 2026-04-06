import streamlit as st

st.set_page_config(page_title="Test", layout="wide")

st.markdown("""
<div style="text-align: center; background-color: white; padding: 30px; margin: -50px -50px 30px -50px; border-bottom: 2px solid #e0e0e0;">
    <h1 style="margin: 0; font-size: 42px; font-weight: 900; letter-spacing: 3px; color: #000000;">
        OUR MYNTRA SALES AGENT
    </h1>
</div>
""", unsafe_allow_html=True)

st.markdown("### 🔍 Search Our Product Database")

col1, col2 = st.columns([0.90, 0.10])

with col1:
    search_query = st.text_input(
        "Search:",
        placeholder="🔍 Ask about brands, prices, ratings, discounts...",
        label_visibility="collapsed"
    )

with col2:
    search_button = st.button("🔍", use_container_width=True)

if search_button and search_query:
    st.success(f"You searched for: {search_query}")

st.markdown("---")
st.markdown("### 💡 Example Searches")
st.markdown("""
**By Brand:** WROGN · Levis · Roadster

**By Price:** under 1500 · between 1000-2000

**By Rating:** 4.5+ rating · highly rated items

**By Discount:** 50% off · discounted products

**By Style:** slim fit · relaxed fit · loose fit
""")