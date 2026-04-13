import streamlit as st
from agent_simple import run_agent
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Myntra Sales Agent",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'chat_history' not in st.session_state:
    st.session_state.chat_history = []

if 'search_results' not in st.session_state:
    st.session_state.search_results = ""

# HEADER - Always visible
st.markdown("""
<div style="text-align: center; background-color: white; padding: 30px; margin: -50px -50px 30px -50px; border-bottom: 2px solid #e0e0e0;">
    <h1 style="margin: 0; font-size: 42px; font-weight: 900; letter-spacing: 3px; color: #000000;">
        OUR MYNTRA SALES AGENT
    </h1>
</div>
""", unsafe_allow_html=True)

# SIDEBAR - Chat History
with st.sidebar:
    st.markdown("### 📝 Recent Chats")

    if st.session_state.chat_history:
        for i, chat in enumerate(reversed(st.session_state.chat_history[-10:])):
            if st.button(
                f"🔍 {chat['query'][:50]}{'...' if len(chat['query']) > 50 else ''}",
                key=f"history_{i}",
                use_container_width=True,
                help=chat['query']
            ):
                st.session_state.search_results = chat['result']
                st.rerun()
            st.caption(f"⏰ {chat['timestamp']}")
    else:
        st.info("No searches yet. Start searching !")

# MAIN SEARCH AREA - Always visible
st.markdown("### 🔍 Search Our Product Database")

col1, col2 = st.columns([0.90, 0.10])

with col1:
    search_query = st.text_input(
        "Search:",
        placeholder="🔍 Ask about brands, prices, ratings, discounts...",
        label_visibility="collapsed",
        key="search_input"
    )

with col2:
    search_button = st.button("🔍", use_container_width=True, key="search_button")

# HANDLE SEARCH
if search_button and search_query.strip():
    with st.spinner("⏳ Searching..."):
        try:
            result = run_agent(search_query)
            st.session_state.chat_history.append({
                "query": search_query,
                "result": result,
                "timestamp": datetime.now().strftime("%H:%M")
            })
            st.session_state.search_results = result
            st.rerun()
        except Exception as e:
            st.error(f"Error: {str(e)}")

# DISPLAY RESULTS
if st.session_state.search_results:
    st.markdown("---")
    if "No records found" in st.session_state.search_results:
        st.warning(st.session_state.search_results)
    else:
        st.success("✅ Results:")
        st.text(st.session_state.search_results)

    if st.button("Clear Results"):
        st.session_state.search_results = ""
        st.rerun()

# HELP SECTION (show when no results)
if not st.session_state.search_results:
    st.markdown("---")
    st.markdown("### 💡 Example Searches")
    st.markdown("""

                    **By Brand:** WROGN · Levis · Roadster

    **By Price:** under 1500 · between 1000-2000

    **By Rating:** 4.5+ rating · highly rated items

    **By Discount:** 50% off · discounted products

    **By Style:** slim fit · relaxed fit · loose fit
    """)
