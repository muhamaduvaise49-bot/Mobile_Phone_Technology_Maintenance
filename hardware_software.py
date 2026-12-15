"""Mobile hardware and software information page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_card_grid,
    render_hero,
)

render_hero(
    badge="Technology Knowledge Base",
    title="Mobile Hardware & Software Information",
    subtitle=(
        "A beginner-friendly guide to what is inside your smartphone—how physical "
        "hardware parts and invisible software layers work together."
    ),
)

col_hw, col_sw = st.columns(2, gap="large")

with col_hw:
    st.markdown("### What is Hardware?")
    st.write(
        "**Hardware** includes all the physical parts of a smartphone that you can touch or "
        "see inside the phone—such as the screen, battery, processor chip, camera, speakers, and charging port."
    )
with col_sw:
    st.markdown("### What is Software?")
    st.write(
        "**Software** consists of the digital programs and instructions that run on the hardware—"
        "including the operating system (Android / iOS), apps, drivers, and security updates."
    )

st.markdown("### Interactive Hardware Component Explorer")
hardware_parts = {
    "🧠 Processor / SoC (System on Chip)": {
        "role": "The 'brain' of the phone (e.g., Snapdragon, Apple A-series, MediaTek Dimensity). Combines CPU, GPU (graphics), and AI engine on one tiny chip.",
        "symptoms": "Overheating during heavy games, slow app launching, thermal throttling.",
        "care": "Avoid blocking heat dissipation with ultra-thick cases during heavy tasks and keep software updated.",
    },
    "⚡ RAM (Random Access Memory)": {
        "role": "Short-term working desk memory (e.g., 4GB, 8GB, 12GB). Holds currently open apps so switching between them is instant.",
        "symptoms": "Apps reload from scratch when you switch back to them; phone lags with many tabs open.",
        "care": "Close unused heavy games when finished; avoid fake 'RAM cleaner' apps.",
    },
    "💾 Storage (UFS / NVMe Flash)": {
        "role": "Long-term filing cabinet (e.g., 64GB, 128GB, 256GB) that keeps your OS, apps, photos, and videos even when powered off.",
        "symptoms": "Phone becomes sluggish above 85% full; unable to install updates or take photos.",
        "care": "Keep at least 15-20% storage free for smooth OS performance.",
    },
    "🖥️ Display (OLED / AMOLED vs IPS LCD)": {
        "role": "Your touch interface. OLED/AMOLED lights individual pixels (deep blacks, saves battery in Dark Mode); LCD uses a backlight panel.",
        "symptoms": "Screen burn-in (faint ghost icons on OLED), dead touch zones, cracked glass.",
        "care": "Use a tempered glass protector, enable auto-brightness, and set screen timeout to 30-60 seconds.",
    },
    "🔋 Lithium-Ion / Li-Po Battery": {
        "role": "Stores chemical energy and supplies steady voltage to every component.",
        "symptoms": "Rapid drain, sudden shutdowns at 20%, overheating, or physical swelling.",
        "care": "Charge between 20% and 80% when possible, use certified chargers, and avoid heat.",
    },
    "🔌 Charging Port & PMIC (Power IC)": {
        "role": "USB-C or Lightning port connects external power; the Power Management IC regulates safe voltage into the battery.",
        "symptoms": "Loose cable fit, slow charging, moisture warning, or phone refusing to charge.",
        "care": "Keep port dry and lint-free; avoid cheap unbranded car/wall chargers that cause voltage spikes.",
    },
    "📷 Camera Module & Sensors": {
        "role": "Image sensor + lenses, plus gyroscope, accelerometer, proximity sensor (turns screen off near ear), and fingerprint reader.",
        "symptoms": "Blurry focus, screen staying on during calls, auto-rotate not working.",
        "care": "Wipe camera lens gently with a clean microfiber cloth; avoid strong vibrations (like motorcycle handlebar mounts without dampeners) that damage OIS lenses.",
    },
}

selected_part = st.selectbox("Select a hardware part to learn about it:", list(hardware_parts.keys()))
info = hardware_parts[selected_part]

st.info(f"**What it does:** {info['role']}")
c1, c2 = st.columns(2)
with c1:
    st.warning(f"**Signs of trouble:** {info['symptoms']}")
with c2:
    st.success(f"**Beginner care tip:** {info['care']}")

st.markdown("### Software Layers Inside Your Smartphone")
render_card_grid(
    [
        {
            "icon": "⚙️",
            "title": "1. Firmware & Bootloader",
            "body": "Low-level startup instructions that wake up the screen, battery chip, and modem before the main OS loads.",
        },
        {
            "icon": "🧩",
            "title": "2. Kernel & Device Drivers",
            "body": "The translator bridge between hardware (camera, Wi-Fi chip, touch screen) and the operating system.",
        },
        {
            "icon": "📱",
            "title": "3. Operating System (Android / iOS)",
            "body": "Provides the home screen, settings, app permissions, battery manager, and security sandbox.",
        },
        {
            "icon": "🛍️",
            "title": "4. User Apps & Cloud Services",
            "body": "Messaging, camera, banking, and browser apps running safely inside permissions you approve.",
        },
    ],
    columns=2,
)

render_ask_ai_button(
    f"Explain {selected_part} in very simple beginner terms and how to take care of it."
)
