"""Network and internet troubleshooting page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Troubleshooting Module 04",
    title="Network & Internet Troubleshooting",
    subtitle=(
        "Solve 'No Internet', weak 4G/5G mobile data, Wi-Fi disconnects, SIM card errors, "
        "and Bluetooth/Hotspot issues with simple guided steps."
    ),
)

tabs = st.tabs(
    [
        "📶 Mobile Data (4G/5G)",
        "📡 Wi-Fi Connection",
        "🪪 SIM & No Signal",
        "🔗 Bluetooth & Hotspot",
    ]
)

with tabs[0]:
    st.markdown("### Mobile Data Not Working or Very Slow")
    render_step_list(
        [
            (
                "Toggle Airplane Mode for 15 Seconds",
                "Turn Airplane Mode ON, wait 15 seconds, then turn it OFF. This forces your phone to reconnect to the nearest mobile tower cleanly.",
            ),
            (
                "Check Data Balance, Validity & Data Saver",
                "Make sure your daily data pack is not exhausted and 'Data Saver' or 'Data Limit' hasn't paused mobile internet.",
            ),
            (
                "Verify Correct SIM Selected for Mobile Data",
                "On dual-SIM phones: Settings → SIM & Network → ensure Mobile Data is set to the SIM that has an active internet plan.",
            ),
            (
                "Switch Network Mode (5G ↔ 4G/LTE)",
                "If 5G shows bars but pages won't load, switch Preferred Network Type to 4G/LTE. Congested or edge 5G towers often stall data.",
            ),
            (
                "Reset Access Point Names (APN)",
                "Android: Settings → Mobile Network → SIM → Access Point Names → Tap menu (⋮) → Reset to default. This fixes broken carrier internet configurations.",
            ),
        ]
    )

with tabs[1]:
    st.markdown("### Wi-Fi Connected Without Internet / Keeps Dropping")
    render_step_list(
        [
            (
                "Test Another Device on the Same Wi-Fi",
                "Check if another phone or laptop works on the Wi-Fi. If nothing works, restart your Wi-Fi router by unplugging it for 30 seconds.",
            ),
            (
                "Forget Network & Reconnect",
                "Tap the Wi-Fi network name → 'Forget' → reconnect by entering the password fresh.",
            ),
            (
                "Switch Between 2.4 GHz and 5 GHz Bands",
                "5 GHz Wi-Fi is faster near the router; 2.4 GHz travels farther through walls. If you are far from the router, connect to the 2.4 GHz Wi-Fi name.",
            ),
            (
                "Check Phone Date & Time",
                "Incorrect date/time blocks secure HTTPS websites from loading. Set Date & Time to 'Automatic / Network-provided'.",
            ),
            (
                "Reset Network Settings (If Persistent)",
                "Settings → System/General → Reset options → Reset Wi-Fi, mobile & Bluetooth (Android) or Reset Network Settings (iPhone). Note: You will need to re-enter saved Wi-Fi passwords.",
            ),
        ]
    )

with tabs[2]:
    st.markdown("### 'No Service' or 'SIM Card Not Detected'")
    render_step_list(
        [
            (
                "Turn Off the Phone & Re-insert the SIM Card",
                "Use the SIM ejector pin to open the tray, gently wipe the gold SIM contacts with a dry microfiber cloth, and re-insert securely.",
            ),
            (
                "Check SIM Slot 2 or Another Phone",
                "Test your SIM in another working phone. If it fails in both phones, the SIM chip is damaged—visit your carrier store for a free/low-cost replacement SIM.",
            ),
            (
                "Turn On VoLTE / Wi-Fi Calling",
                "Many modern networks (like Jio or newer 4G/5G carriers) require VoLTE enabled for voice calls to go through.",
            ),
        ]
    )

with tabs[3]:
    st.markdown("### Bluetooth & Personal Hotspot Fixes")
    render_step_list(
        [
            (
                "Unpair and Re-pair Bluetooth Devices",
                "If earbuds or car audio won't connect, tap 'Forget / Unpair' on your phone, put the accessory back in pairing mode, and pair again.",
            ),
            (
                "Set Hotspot to 2.4 GHz for Better Compatibility",
                "Some older laptops or TVs cannot see 5 GHz phone hotspots. Switch your Hotspot AP Band to 2.4 GHz in Hotspot settings.",
            ),
            (
                "Turn Off Battery Saver When Using Hotspot",
                "Battery Saver often restricts background hotspot tethering or turns it off automatically when the screen sleeps.",
            ),
        ]
    )

st.markdown("### Beginner Network Terms Explained Simply")
render_card_grid(
    [
        {
            "icon": "🌐",
            "title": "APN (Access Point Name)",
            "body": "The gateway address your phone uses to connect your SIM card to your telecom company's internet network.",
        },
        {
            "icon": "📞",
            "title": "VoLTE (Voice over LTE)",
            "body": "Allows crystal-clear voice calls over the 4G network while keeping your mobile internet active during calls.",
        },
        {
            "icon": "📶",
            "title": "2.4 GHz vs 5 GHz Wi-Fi",
            "body": "2.4 GHz has longer range through walls; 5 GHz gives higher speeds when you are in the same room as the router.",
        },
    ],
    columns=3,
)

render_ask_ai_button(
    "My phone has Wi-Fi or mobile data connection problems. Please give me simple step-by-step troubleshooting."
)
