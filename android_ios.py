"""Android and iOS comparison and maintenance guide page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_callout,
    render_card_grid,
    render_hero,
)

render_hero(
    badge="Operating Systems Guide",
    title="Android & iOS Information",
    subtitle=(
        "Understand the key differences between Google Android and Apple iOS, how each "
        "handles updates and security, and how maintenance steps differ."
    ),
)

col_a, col_i = st.columns(2, gap="large")
with col_a:
    st.markdown("### 🤖 Android (by Google)")
    st.write(
        """
        - **Used by many brands:** Samsung, Google Pixel, OnePlus, Xiaomi, Vivo, Oppo, Motorola, Nothing.
        - **Open & flexible:** Supports custom launchers, widgets, split-screen multitasking, and direct file access via USB/File Manager.
        - **Wide price range:** Available from budget phones to ultra-premium foldables.
        - **App Store:** Google Play Store (plus optional APK installation, though Play Store is safest).
        """
    )

with col_i:
    st.markdown("### 🍎 iOS (by Apple)")
    st.write(
        """
        - **Exclusive to Apple iPhone:** Tightly designed together with Apple's A-series chips for smooth optimization.
        - **Consistent & simple:** Clean interface across all iPhone models with long software update support (5-7+ years).
        - **Seamless Apple ecosystem:** AirDrop, iMessage, iCloud, Mac/iPad handoff work smoothly together.
        - **App Store:** Strictly curated Apple App Store with strong app permission sandboxing.
        """
    )

st.markdown("### Side-by-Side Comparison")
st.markdown(
    """
| Feature | 🤖 Android | 🍎 iOS (iPhone) |
| :--- | :--- | :--- |
| **Manufacturers** | Many brands (Samsung, Pixel, Xiaomi, OnePlus, etc.) | Apple only |
| **Customization** | Very high (themes, launchers, default apps) | Moderate (lock screen, widgets, Control Center) |
| **OS Updates** | 3–7 years depending on brand and model | 5–7+ years delivered to eligible iPhones simultaneously |
| **File Management** | Full folder access & easy drag-and-drop via USB | Managed via Files app & iCloud / Finder |
| **Charging Connector** | USB-C (standard across modern phones) | USB-C (iPhone 15+) / Lightning (iPhone 14 & older) |
| **App Cache Cleaning** | Built-in "Clear Cache" per app in Settings | Automatic, or "Offload Unused Apps" |
| **Hardware Variety** | Budget, mid-range, flagship, gaming, foldable | Mid-to-premium iPhone lineup |
    """
)

st.markdown("### Maintenance Differences Beginners Should Know")
render_card_grid(
    [
        {
            "icon": "🧹",
            "title": "Clearing Cache",
            "body": "On Android you can manually clear an app's cache in Settings → Apps. On iOS, you offload or reinstall a misbehaving app.",
        },
        {
            "icon": "🔋",
            "title": "Battery Health Tracking",
            "body": "iPhone displays exact Maximum Capacity % in Settings → Battery. Android shows battery health in brand diagnostic apps or Android 14+ settings.",
        },
        {
            "icon": "🛡️",
            "title": "Safe Mode Troubleshooting",
            "body": "Android has 'Safe Mode' (hold Power Off prompt) to test if a third-party app is causing crashes. iOS uses Force Restart and app offloading.",
        },
    ],
    columns=3,
)

render_callout(
    "Neither Android nor iOS is 'automatically immune' to scams or phishing. Never click unknown "
    "SMS links, never share OTP codes, and keep Play Protect (Android) or OS updates (iOS) turned on.",
    kind="info",
    title="Security Applies to Both Platforms",
)

render_ask_ai_button(
    "Compare Android and iOS for a beginner and explain the main maintenance differences simply."
)
