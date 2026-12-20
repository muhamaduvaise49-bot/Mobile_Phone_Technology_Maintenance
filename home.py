"""Home page with project introduction and quick module navigation."""

import streamlit as st

from phone_viewer import render_phone_viewer
from utils.groq_client import is_groq_configured
from utils.styles import (
    render_callout,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Smartphone care and learning",
    title="Mobile Phone Technology and Maintenance",
    subtitle=(
        "A beginner-friendly platform to learn how smartphones work, fix everyday "
        "issues step by step, and get instant troubleshooting help in English and "
        "Malayalam (മലയാളം) using Groq AI."
    ),
)

render_phone_viewer()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="Troubleshooting Guides", value="4 Modules", delta="Step-by-Step")
with col2:
    st.metric(label="Tech & Care Guides", value="3 Modules", delta="Beginner Friendly")
with col3:
    st.metric(label="AI Chatbot Languages", value="EN + മലയാളം", delta="Groq Powered")
with col4:
    api_status = "Connected" if is_groq_configured() else "Needs .env Key"
    st.metric(label="Groq AI Status", value=api_status)

st.markdown("### Project Introduction")
st.write(
    """
    Modern smartphones are pocket-sized computers that we rely on every day for communication,
    banking, learning, photography, and navigation. However, most users are never taught how
    to care for their devices or safely solve common issues like rapid battery drain,
    overheating, lag, or dropped Wi-Fi connections.

    **Mobile Phone Technology and Maintenance** bridges that gap by combining:
    - **Practical, step-by-step troubleshooting guides** written in plain language for beginners.
    - **Foundational smartphone education** covering hardware parts, operating systems, and Android vs. iOS.
    - **A bilingual AI Maintenance Chatbot** powered by the **Groq API** that answers questions in **English** and **Malayalam (മലയാളം)**.
    """
)

if not is_groq_configured():
    render_callout(
        "To activate the AI Mobile Maintenance Chatbot, open the `.env` file in your project "
        "folder and paste your free Groq API key (from console.groq.com/keys) in place of "
        "`your_groq_api_key_here`. All educational and troubleshooting guides work right away!",
        kind="warning",
        title="Quick Setup Tip for Beginners",
    )

st.markdown("### Explore All Modules")
render_card_grid(
    [
        {
            "icon": "🤖",
            "title": "AI Maintenance Chatbot",
            "body": "Ask any smartphone question in English or Malayalam and get step-by-step troubleshooting.",
        },
        {
            "icon": "🔋",
            "title": "Battery & Charging",
            "body": "Fix fast battery drain, slow charging, or charging port issues safely.",
        },
        {
            "icon": "🌡️",
            "title": "Overheating Solutions",
            "body": "Cool down a hot phone safely and stop background heat triggers.",
        },
        {
            "icon": "⚡",
            "title": "Slow Performance",
            "body": "Speed up lagging phones, free up storage, and fix freezing apps.",
        },
        {
            "icon": "📶",
            "title": "Network & Internet",
            "body": "Solve mobile data (4G/5G), Wi-Fi, SIM signal, and hotspot problems.",
        },
        {
            "icon": "🧩",
            "title": "Hardware & Software",
            "body": "Understand processors, RAM, OLED screens, sensors, OS, and firmware.",
        },
        {
            "icon": "📱",
            "title": "Android & iOS Guide",
            "body": "Compare Android and Apple iOS features, updates, and maintenance habits.",
        },
        {
            "icon": "🛡️",
            "title": "Maintenance & Safety",
            "body": "Daily care routines, charger safety, water rescue myths, and digital security.",
        },
    ],
    columns=4,
)

st.markdown("### Quick Jump")
nav_cols = st.columns(4)
with nav_cols[0]:
    st.page_link("views/chatbot.py", label="Open AI Chatbot", icon="🤖", use_container_width=True)
    st.page_link("views/network_internet.py", label="Network & Internet", icon="📶", use_container_width=True)
with nav_cols[1]:
    st.page_link("views/battery_charging.py", label="Battery & Charging", icon="🔋", use_container_width=True)
    st.page_link("views/hardware_software.py", label="Hardware & Software", icon="🧩", use_container_width=True)
with nav_cols[2]:
    st.page_link("views/overheating.py", label="Overheating Guide", icon="🌡️", use_container_width=True)
    st.page_link("views/android_ios.py", label="Android & iOS Guide", icon="📱", use_container_width=True)
with nav_cols[3]:
    st.page_link("views/slow_performance.py", label="Slow Phone Fixes", icon="⚡", use_container_width=True)
    st.page_link("views/maintenance_safety.py", label="Maintenance & Safety", icon="🛡️", use_container_width=True)

st.markdown("### How to Use This Platform")
render_step_list(
    [
        (
            "Choose a Topic from the Left Sidebar",
            "Pick the issue your phone is facing (Battery, Heat, Lag, or Network) or open a learning guide.",
        ),
        (
            "Follow the Step-by-Step Instructions",
            "Always start from Step 1 (safest and easiest) before trying advanced resets.",
        ),
        (
            "Ask the Bilingual AI Chatbot for Custom Help",
            "If your phone model has a specific problem, open the AI Maintenance Chatbot and ask in English or Malayalam.",
        ),
    ]
)
