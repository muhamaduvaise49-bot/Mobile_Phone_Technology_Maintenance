"""Mobile maintenance and safety tips page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_callout,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Preventive Care & Safety",
    title="Mobile Maintenance & Safety Tips",
    subtitle=(
        "Simple daily, weekly, and monthly habits that keep your phone fast, safe "
        "from electrical or water damage, and protected against scams."
    ),
)

st.markdown("### Routine Maintenance Schedule")
render_card_grid(
    [
        {
            "icon": "☀️",
            "title": "Daily Habits",
            "body": "Keep battery mostly between 20%-80%, avoid charging under pillows, and keep brightness reasonable.",
        },
        {
            "icon": "📅",
            "title": "Weekly Habits",
            "body": "Restart your phone once a week, wipe the screen and camera lens with a microfiber cloth, and delete junk downloads.",
        },
        {
            "icon": "🗓️",
            "title": "Monthly Habits",
            "body": "Install OS and app updates, review storage space (>15% free), verify cloud photo backups, and inspect your charging cable.",
        },
    ],
    columns=3,
)

st.markdown("### Critical Safety Rules")
safety_tabs = st.tabs(
    [
        "⚡ Electrical & Charging Safety",
        "💧 Water & Liquid Accident Guide",
        "🔐 Digital Security & Privacy",
    ]
)

with safety_tabs[0]:
    render_callout(
        "Avoid sleeping with a charging phone under your pillow or blanket. Fabric traps heat "
        "and can cause dangerous overheating or battery failure.",
        kind="danger",
        title="Never Charge Under Pillows or Blankets",
    )
    render_step_list(
        [
            (
                "Stop Using Frayed or Exposed Cables Immediately",
                "If the outer rubber near the plug is torn or sparks, throw the cable away safely. Damaged cables risk electric shock and port shorts.",
            ),
            (
                "Avoid Unbranded Ultra-Cheap Chargers",
                "Counterfeit adapters lack voltage protection circuits and can permanently damage your phone's charging IC or cause fire hazards.",
            ),
            (
                "Unplug During Severe Lightning Storms",
                "If your area experiences voltage surges during thunderstorms, unplug your phone from wall sockets until power stabilizes.",
            ),
        ]
    )

with safety_tabs[1]:
    render_callout(
        "MYTH BUSTER: Do NOT put a wet phone in uncooked rice! Rice dust and starch can enter the "
        "charging port and speakers, turning into sticky paste inside the phone.",
        kind="warning",
        title="Skip the 'Bowl of Rice' Myth",
    )
    render_step_list(
        [
            (
                "Power Off the Phone Immediately",
                "Do NOT try to turn it on or plug in a charger—electricity + water causes instant short circuits.",
            ),
            (
                "Remove Case, SIM Tray & Wipe Outside Dry",
                "Gently blot water off with a lint-free towel. Hold the charging port facing downward so water drains out.",
            ),
            (
                "Air-Dry in a Cool, Breezy Room (24-48 Hours)",
                "Place it near a fan (cool air, NOT a hot hairdryer!) or inside an airtight container with silica gel packets.",
            ),
            (
                "If Dropped in Saltwater or Juice",
                "Salt and sugar corrode motherboards rapidly. Take the powered-off phone to a repair technician quickly for safe internal cleaning.",
            ),
        ]
    )

with safety_tabs[2]:
    render_step_list(
        [
            (
                "Use Strong Screen Lock + Biometrics",
                "Set a 6-digit PIN or strong passcode alongside Fingerprint/Face unlock.",
            ),
            (
                "Install Apps Only from Official Stores",
                "Stick to Google Play Store or Apple App Store. Avoid random APK links shared on WhatsApp or Telegram.",
            ),
            (
                "Turn On Two-Factor Authentication (2FA)",
                "Protect your Google/Apple ID, WhatsApp, and banking accounts so a stolen password isn't enough to break in.",
            ),
            (
                "Keep Regular Automatic Backups",
                "Enable Google Drive / Google Photos or iCloud backup so accidental loss, theft, or screen breakage never erases your memories.",
            ),
        ]
    )

st.markdown("### Interactive Phone Health & Safety Self-Audit")
col1, col2 = st.columns(2)
with col1:
    q1 = st.checkbox("I use a certified/original charger and undamaged cable", value=True)
    q2 = st.checkbox("I keep at least 15% storage space free")
    q3 = st.checkbox("I restart my phone at least once every 1-2 weeks")
with col2:
    q4 = st.checkbox("I never charge my phone under a pillow or on a bed", value=True)
    q5 = st.checkbox("I have automatic cloud backup & screen lock enabled", value=True)
    q6 = st.checkbox("I install OS and app updates regularly")

audit_score = round((sum([q1, q2, q3, q4, q5, q6]) / 6) * 100)
st.progress(audit_score / 100)
st.write(f"**Your Maintenance & Safety Score: {audit_score}%**")
if audit_score >= 83:
    st.success("Awesome! You follow strong, safe smartphone maintenance practices.")
elif audit_score >= 50:
    st.info("Good foundation! Tick off the remaining 1-2 items this week for better phone longevity.")
else:
    st.warning("Your phone is at higher risk of slowdown or wear. Start with certified charging and weekly restarts!")

render_ask_ai_button(
    "Give me a simple beginner checklist for daily mobile phone maintenance and charging safety."
)
