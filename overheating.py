"""Mobile overheating troubleshooting page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_callout,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Troubleshooting Module 02",
    title="Mobile Overheating Troubleshooting",
    subtitle=(
        "Learn why smartphones heat up, what to do immediately when your phone feels "
        "too hot, and safe myths vs. facts for cooling it down."
    ),
)

col_do, col_dont = st.columns(2, gap="medium")
with col_do:
    render_callout(
        "Unplug the charger, remove thick protective cases, close heavy apps/games, "
        "turn on Airplane Mode briefly, and place the phone on a cool flat table in the shade.",
        kind="success",
        title="DO This Immediately",
    )
with col_dont:
    render_callout(
        "NEVER put a hot phone inside a refrigerator or freezer! Sudden extreme cold causes "
        "condensation (water droplets) inside the circuit board, which can permanently short-circuit your phone.",
        kind="danger",
        title="NEVER Do This (Common Myth!)",
    )

st.markdown("### Common Causes of Overheating")
render_card_grid(
    [
        {
            "icon": "🎮",
            "title": "Heavy Gaming & Video Calls",
            "body": "3D games, 4K video recording, and long video calls push the CPU and GPU at maximum speed.",
        },
        {
            "icon": "☀️",
            "title": "Sunlight & Hot Environments",
            "body": "Using GPS navigation on a car dashboard or leaving the phone in direct sun traps external heat.",
        },
        {
            "icon": "⚡",
            "title": "Fast Charging + Phone Usage",
            "body": "Charging naturally produces heat; scrolling reels or gaming while charging doubles the thermal load.",
        },
        {
            "icon": "📡",
            "title": "Weak Cellular Signal",
            "body": "When signal bars are low, the modem boosts transmission power, warming up the back of the phone.",
        },
        {
            "icon": "🔄",
            "title": "Stuck Background Apps",
            "body": "A misbehaving app, cloud photo backup, or buggy OS update can keep the processor active non-stop.",
        },
        {
            "icon": "🧱",
            "title": "Thick / Insulated Cases",
            "body": "Phones have no cooling fans—they cool through the back panel. Heavy rubber cases trap heat inside.",
        },
    ],
    columns=3,
)

st.markdown("### Step-by-Step Overheating Troubleshooting")
scenario = st.radio(
    "When does your phone overheat the most?",
    [
        "While charging",
        "During normal use or when idle in my pocket",
        "While gaming, recording video, or using GPS",
    ],
    horizontal=True,
)

if scenario == "While charging":
    render_step_list(
        [
            (
                "Remove the Case While Fast Charging",
                "Thick cases trap heat around the battery. Removing the case during fast charging helps heat escape into the air.",
            ),
            (
                "Put the Phone on a Hard, Cool Surface",
                "Never charge on a bed, sofa, or pillow—fabric blocks airflow and traps dangerous heat.",
            ),
            (
                "Pause Heavy Usage Until 80%",
                "Avoid video calls, hotspot sharing, or gaming while plugged in.",
            ),
            (
                "Test a Different Certified Charger",
                "Damaged cables or counterfeit adapters deliver unstable voltage, heating up both the plug and phone.",
            ),
        ]
    )
elif scenario == "During normal use or when idle in my pocket":
    render_step_list(
        [
            (
                "Restart Your Phone",
                "A simple restart stops frozen background processes that keep the CPU running at 100%.",
            ),
            (
                "Check Battery Usage for Rogue Apps",
                "Open Battery settings to spot any app draining high battery in the background and force-stop or uninstall it.",
            ),
            (
                "Disable Unnecessary Background Sync & 5G in Low-Signal Areas",
                "If you have 1 bar of signal, switch to Wi-Fi or 4G so the antenna stops overheating.",
            ),
            (
                "Update All Apps and Operating System",
                "App bugs often cause infinite background loops that developers fix in newer updates.",
            ),
            (
                "Scan for Suspicious/Unknown Apps",
                "If you recently installed an APK or unknown app outside the official store, uninstall it immediately.",
            ),
        ]
    )
else:
    render_step_list(
        [
            (
                "Lower Game Graphics & Frame Rate",
                "Switching from Ultra/60fps to Medium/30fps dramatically cuts processor heat without ruining gameplay.",
            ),
            (
                "Reduce Screen Brightness",
                "Maximum brightness outdoors creates huge display heat—lower it slightly or step into the shade.",
            ),
            (
                "Take Short 5-Minute Breaks",
                "Give the phone a few minutes to cool down between long 4K video shoots or gaming matches.",
            ),
            (
                "Use Wi-Fi Instead of Mobile Data When Possible",
                "Wi-Fi consumes much less power and generates less heat than 4G/5G during streaming or multiplayer games.",
            ),
        ]
    )

render_ask_ai_button(
    f"My phone gets very hot ({scenario.lower()}). Please give me simple step-by-step instructions to fix it safely."
)
