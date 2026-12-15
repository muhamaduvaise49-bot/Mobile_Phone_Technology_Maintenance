"""Slow phone performance solutions page."""

import streamlit as st

from utils.styles import (
    render_ask_ai_button,
    render_callout,
    render_card_grid,
    render_hero,
    render_step_list,
)

render_hero(
    badge="Troubleshooting Module 03",
    title="Slow Phone Performance Solutions",
    subtitle=(
        "Fix laggy scrolling, freezing screens, and crashing apps using safe cleanup "
        "steps—without deleting your important photos or messages."
    ),
)

render_callout(
    "Avoid downloading third-party 'RAM Booster' or 'Phone Cleaner' apps from the Play Store or web. "
    "They often show fake warnings, display ads, and actually slow down your phone further. "
    "Modern Android and iOS manage RAM automatically!",
    kind="warning",
    title="Beginner Myth Buster: Skip 'RAM Booster' Apps",
)

st.markdown("### Top Reasons a Phone Becomes Slow")
render_card_grid(
    [
        {
            "icon": "💾",
            "title": "Nearly Full Storage (>85%)",
            "body": "Phones need 15-20% free storage space as temporary breathing room for the operating system.",
        },
        {
            "icon": "📦",
            "title": "Too Many Heavy Background Apps",
            "body": "Multiple social, shopping, and launcher apps auto-starting consume precious RAM and CPU.",
        },
        {
            "icon": "🧹",
            "title": "Bloated App Cache & WhatsApp Media",
            "body": "Thousands of forwarded videos, stickers, and cached thumbnails quietly fill gigabytes of storage.",
        },
    ],
    columns=3,
)

st.markdown("### Step-by-Step Performance Boost Guide")
platform = st.tabs(["Step-by-Step Universal Fixes", "Android Extra Steps", "iPhone (iOS) Extra Steps"])

with platform[0]:
    render_step_list(
        [
            (
                "Restart Your Phone Once a Week",
                "Restarting clears stuck temporary memory leaks and refreshes background services. Many users keep phones on for months without a reboot.",
            ),
            (
                "Keep at Least 15-20% Free Storage",
                "Check Settings → Storage. If your phone is above 85% full, back up photos/videos to Google Photos/iCloud or a PC, then delete large duplicate videos and old Downloads.",
            ),
            (
                "Uninstall Unused Apps",
                "Remove apps you have not opened in 2-3 months—especially heavy shopping, editing, or game apps that run background notifications.",
            ),
            (
                "Update the Operating System and Apps",
                "Outdated apps can lag on newer OS versions. Update apps via Google Play Store / Apple App Store.",
            ),
            (
                "Clean Heavy Chat Media (WhatsApp / Telegram)",
                "Open WhatsApp → Settings → Storage and data → Manage storage to quickly delete large forwarded videos (>5 MB) without losing chats.",
            ),
        ]
    )

with platform[1]:
    render_step_list(
        [
            (
                "Clear App Cache (Not App Data!) for Laggy Apps",
                "Go to Settings → Apps → Select a slow app (e.g., Chrome, Instagram) → Storage → Tap 'Clear Cache'. Never tap 'Clear Data' unless you want to log in again.",
            ),
            (
                "Check 'Lite' Versions for Budget Phones",
                "If your phone has 3GB or 4GB RAM, switch to official lighter apps like Facebook Lite or use web browser shortcuts for occasional sites.",
            ),
            (
                "Reduce Home Screen Widgets & Live Wallpapers",
                "Animated wallpapers and 5+ updating widgets use constant memory. Switch to a clean static wallpaper.",
            ),
            (
                "Last Resort: Backup & Factory Reset",
                "If a 3+ year old phone still lags badly after an OS update, back up everything to the cloud/PC and perform a Factory Data Reset.",
            ),
        ]
    )

with platform[2]:
    render_step_list(
        [
            (
                "Use 'Offload Unused Apps'",
                "Go to Settings → General → iPhone Storage → Enable 'Offload Unused Apps'. This frees storage while keeping your app data safe.",
            ),
            (
                "Clear Safari Website Data",
                "Go to Settings → Apps → Safari → Clear History and Website Data if browsing feels sluggish.",
            ),
            (
                "Check Battery Health (Throttling Check)",
                "On older iPhones with Battery Health below 80%, iOS may limit processor peak speed to prevent shutdowns. Replacing the battery restores original speed!",
            ),
        ]
    )

st.markdown("### Interactive Storage Cleanup Checklist")
c1, c2 = st.columns(2)
with c1:
    s1 = st.checkbox("Deleted large unwanted WhatsApp/Telegram videos")
    s2 = st.checkbox("Cleared browser & heavy social app cache")
with c2:
    s3 = st.checkbox("Verified at least 15% free storage remains")
    s4 = st.checkbox("Restarted the phone cleanly")

if all([s1, s2, s3, s4]):
    st.success("Great job! Your phone should now feel noticeably faster and smoother.")

render_ask_ai_button(
    "My phone is hanging and running very slowly. Can you guide me step by step to speed it up safely?"
)
