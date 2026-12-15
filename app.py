"""Main entry point for the Mobile Phone Technology and Maintenance Streamlit application."""

from dotenv import load_dotenv
import streamlit as st

from utils.groq_client import is_groq_configured
from utils.styles import load_custom_css

# Load environment variables from .env securely at startup
load_dotenv()

st.set_page_config(
    page_title="Mobile Phone Technology & Maintenance",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded",
)

load_custom_css()

# Sidebar branding and status
with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <h3>📱 Mobile Tech & Care</h3>
            <p>AI Troubleshooting & Learning Hub<br/>English &amp; മലയാളം Support</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Multi-page navigation organized into clear sections
pages = {
    "Overview": [
        st.Page("views/home.py", title="Home", icon="🏠", default=True),
    ],
    "AI Assistant": [
        st.Page("views/chatbot.py", title="AI Maintenance Chatbot", icon="🤖"),
    ],
    "Troubleshooting Guides": [
        st.Page("views/battery_charging.py", title="Battery & Charging", icon="🔋"),
        st.Page("views/overheating.py", title="Overheating Solutions", icon="🌡️"),
        st.Page("views/slow_performance.py", title="Slow Phone Solutions", icon="⚡"),
        st.Page("views/network_internet.py", title="Network & Internet", icon="📶"),
    ],
    "Knowledge & Care": [
        st.Page("views/hardware_software.py", title="Hardware & Software", icon="🧩"),
        st.Page("views/android_ios.py", title="Android & iOS Guide", icon="📱"),
        st.Page("views/maintenance_safety.py", title="Maintenance & Safety", icon="🛡️"),
    ],
}

current_page = st.navigation(pages)

with st.sidebar:
    st.divider()
    if is_groq_configured():
        st.markdown(
            '<span class="status-pill pill-green">● Groq AI: Ready (.env)</span>',
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            '<span class="status-pill pill-amber">● Groq AI: Add key in .env</span>',
            unsafe_allow_html=True,
        )
    st.caption("Tip: Your API key is read securely from `.env` and never shown in the UI.")

current_page.run()
