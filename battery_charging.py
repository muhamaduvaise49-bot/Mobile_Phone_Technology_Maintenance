"""Battery draining and charging problem solutions page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_callout,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Troubleshooting Module 01",
    title="Battery Draining & Charging Solutions",
    subtitle=(
        "Understand why your battery drops too fast or charges slowly, and follow "
        "safe, beginner-friendly steps to restore healthy battery life."
    ),
)

render_callout(
    "If your phone's back cover is bulging, the screen is lifting, or you smell a sweet/chemical "
    "odor, STOP charging immediately and turn off the phone. A swollen lithium battery is a fire "
    "hazard and must be replaced by a qualified technician.",
    kind="danger",
    title="Safety First: Swollen Battery Warning",
)

st.markdown("### Choose Your Battery or Charging Problem")
symptom = st.selectbox(
    "Select the issue you are experiencing:",
    [
        "Battery drains very fast (even when idle)",
        "Phone charges very slowly",
        "Phone is not charging at all",
        "Battery percentage jumps suddenly or phone shuts down at 20%",
    ],
)

if symptom == "Battery drains very fast (even when idle)":
    st.markdown("#### Why This Happens")
    st.write(
        "High screen brightness, background social media/video apps, weak mobile signal "
        "(forcing the antenna to work harder), and 5G/GPS running continuously are the top causes."
    )
    render_step_list(
        [
            (
                "Check Which Apps Consume the Most Battery",
                "Android: Settings → Battery → Battery usage. iPhone: Settings → Battery. Look for apps using high background percentage and restrict or uninstall unused ones.",
            ),
            (
                "Lower Screen Brightness & Enable Auto-Brightness",
                "The display is the #1 power consumer. Set screen timeout to 30 seconds or 1 minute, and turn on Dark Mode if your phone has an OLED/AMOLED screen.",
            ),
            (
                "Turn Off Unused Radios (GPS, Bluetooth, Hotspot)",
                "Swipe down Quick Settings / Control Center and turn off Hotspot, Bluetooth, and Location when you are not actively using them.",
            ),
            (
                "Switch Weak 5G to 4G/LTE Temporarily",
                "If your area has weak 5G coverage, your phone constantly searches for signal and drains power. Switching to 4G/LTE often saves 20-30% battery per day.",
            ),
            (
                "Enable Battery Saver / Low Power Mode",
                "Turn on Battery Saver when you are below 25-30% or traveling to limit background syncing and visual effects.",
            ),
        ]
    )
elif symptom == "Phone charges very slowly":
    st.markdown("#### Why This Happens")
    st.write(
        "Slow charging usually comes from a low-wattage/damaged cable, dust inside the charging "
        "port, charging from a laptop USB port, or phone overheating while charging."
    )
    render_step_list(
        [
            (
                "Inspect Your Cable and Wall Adapter",
                "Frayed or cheap third-party cables carry very low current. Test with the original or a certified USB-PD/fast-charging adapter and cable.",
            ),
            (
                "Plug Directly Into a Wall Socket",
                "Laptop USB ports and old power strips often deliver only 2.5W-5W instead of 18W-65W. Use a wall outlet for full charging speed.",
            ),
            (
                "Check for Pocket Lint in the Charging Port",
                "Turn off the phone and shine a flashlight into the charging port. If packed lint prevents the plug from clicking all the way in, gently clear it with a dry wooden toothpick (never metal).",
            ),
            (
                "Stop Using Heavy Apps While Charging",
                "Playing games or watching HD video while plugged in creates heat, forcing the phone to slow down charging automatically to protect the battery.",
            ),
            (
                "Verify Fast Charging Is Enabled in Settings",
                "On many Android phones (Samsung, Xiaomi, OnePlus), check Settings → Battery → Charging settings and ensure Fast Charging is turned on.",
            ),
        ]
    )
elif symptom == "Phone is not charging at all":
    st.markdown("#### Why This Happens")
    st.write(
        "The issue may be a dead wall outlet, broken cable, clogged charging port, moisture "
        "detection lock, or a frozen software state."
    )
    render_step_list(
        [
            (
                "Test Another Outlet, Adapter, and Cable",
                "Swap one item at a time (wall socket → adapter → cable) to isolate which part failed.",
            ),
            (
                "Check for Moisture or Debris Warnings",
                "Modern phones block charging if water or dust is detected in the USB-C/Lightning port. Let the phone air-dry upright for 1-2 hours in a dry room.",
            ),
            (
                "Force Restart the Phone",
                "Sometimes a crashed charging software service prevents charging. Hold Power + Volume Down (varies by model) for 10-15 seconds to force reboot.",
            ),
            (
                "Try Wireless Charging (If Supported)",
                "If your phone charges on a wireless pad but not via cable, the USB charging port likely needs cleaning or professional repair.",
            ),
            (
                "Visit a Service Center If Still Dead",
                "If a known-good charger shows zero response for 30 minutes, the charging IC or battery connector may need hardware repair.",
            ),
        ]
    )
else:
    st.markdown("#### Why This Happens")
    st.write(
        "Sudden percentage drops or unexpected shutdowns at 15-30% usually indicate an aging "
        "lithium battery that can no longer hold steady voltage, or uncalibrated battery reporting."
    )
    render_step_list(
        [
            (
                "Check Battery Health Percentage",
                "iPhone: Settings → Battery → Battery Health & Charging (below 80% means replacement is recommended). Android: check built-in device diagnostics (e.g., Samsung Members app) or battery status.",
            ),
            (
                "Install Pending System Updates",
                "Manufacturers frequently release battery management and voltage calibration patches in OS updates.",
            ),
            (
                "Perform One Gentle Calibration Cycle",
                "Use the phone until it turns off naturally, then charge it uninterrupted to 100% while powered off or idle, and leave it plugged in for 30 extra minutes.",
            ),
            (
                "Plan a Battery Replacement for Older Phones",
                "Lithium batteries naturally wear out after 500-800 full cycles (around 2-3 years). Replacing an old battery makes an older phone feel brand new.",
            ),
        ]
    )

st.markdown("### Golden Battery Care Habits")
render_card_grid(
    [
        {
            "icon": "🎯",
            "title": "The 20% - 80% Sweet Spot",
            "body": "Keeping your battery mostly between 20% and 80% reduces chemical stress and significantly extends battery lifespan.",
        },
        {
            "icon": "🔌",
            "title": "Use Certified Chargers",
            "body": "Original or certified (USB-IF / MFi) chargers regulate voltage safely and protect the charging chip.",
        },
        {
            "icon": "❄️",
            "title": "Avoid Heat While Charging",
            "body": "Never charge under pillows, in hot cars, or while gaming—heat is the #1 enemy of lithium batteries.",
        },
    ],
    columns=3,
)

st.markdown("### Quick Battery Care Score Check")
with st.expander("Check how healthy your current charging habits are"):
    h1 = st.checkbox("I use the original or a certified brand charger and cable", value=True)
    h2 = st.checkbox("I avoid letting my phone drop to 0% every day")
    h3 = st.checkbox("I avoid heavy gaming while the phone is plugged in", value=True)
    h4 = st.checkbox("I never leave my phone charging under a pillow or blanket", value=True)
    score = sum([h1, h2, h3, h4]) * 25
    st.progress(score / 100)
    st.write(f"**Your Battery Care Score: {score}%**")
    if score == 100:
        st.success("Excellent! Your charging habits protect your battery's long-term health.")
    elif score >= 50:
        st.info("Good start! Try adopting the unchecked habits above to slow down battery aging.")
    else:
        st.warning("Your battery may wear out early. Improving just 1-2 habits will make a big difference!")

render_ask_ai_button(
    f"My phone has this issue: {symptom}. Can you give me simple step-by-step troubleshooting tips?"
)
