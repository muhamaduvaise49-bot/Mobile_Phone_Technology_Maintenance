"""Shared CSS styling and reusable UI helper components for the Streamlit app."""

from __future__ import annotations

import hashlib
import html
from typing import Iterable

import streamlit as st

CUSTOM_CSS = """
<style>
/* Global layout and typography */
@import url('https://fonts.googleapis.com/css2?family=Figtree:wght@400;500;600;700&display=swap');
.stApp {
    background:
        radial-gradient(ellipse at 82% 0%, rgba(90, 129, 178, 0.13), transparent 36%),
        #0B1118;
    color: #E9EDF5;
    font-family: "Figtree", "Segoe UI", sans-serif;
}
[data-testid="stHeader"] {
    background: rgba(11, 17, 24, 0.82);
}
[data-testid="stSidebar"] {
    background: #0E151E;
    border-right: 1px solid #253140;
}
[data-testid="stSidebarNav"] a {
    border-radius: 9px;
    margin: 2px 0;
    transition: background-color 0.15s ease, color 0.15s ease;
}
[data-testid="stSidebarNav"] a:hover {
    background: #172033;
    color: #BFDBFE;
}
[data-testid="stSidebarNav"] a[aria-current="page"] {
    background: #24364A;
    color: #E3EFFB;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3.5rem;
    max-width: 1280px;
}
h1, h2, h3, h4 {
    color: #F3F6FA;
    letter-spacing: -0.02em;
    font-family: "Figtree", "Segoe UI", sans-serif;
}
h1 {
    font-weight: 750;
}
[data-testid="stMarkdownContainer"] a {
    color: #A9C6E5;
}
[data-testid="stMarkdownContainer"] a:hover {
    color: #D0E0F2;
}
hr {
    border-color: #2A3746;
}
[data-testid="stMetric"] {
    background: linear-gradient(145deg, #151F2B, #111923);
    border: 1px solid #2B3949;
    border-radius: 12px;
    padding: 1rem 1.1rem;
    box-shadow: 0 8px 24px rgba(0,0,0,.16);
}
[data-testid="stMetricLabel"] {
    color: #94A3B8;
}
[data-testid="stMetricValue"] {
    color: #F8FAFC;
}
[data-testid="stBaseButton-primary"] {
    background: #456B94;
    border: 1px solid #6288B2;
    border-radius: 9px;
    color: #FFFFFF;
    font-weight: 600;
    transition: background-color 0.15s ease, border-color 0.15s ease;
}
[data-testid="stBaseButton-primary"]:hover {
    background: #527DAA;
    border-color: #8FB0D2;
    color: #FFFFFF;
}
[data-testid="stBaseButton-secondary"] {
    background: #151F2B;
    border: 1px solid #364555;
    border-radius: 9px;
    color: #E2E8F0;
    font-weight: 600;
}
[data-testid="stBaseButton-secondary"]:hover {
    background: #202D3B;
    border-color: #7898B8;
    color: #F8FAFC;
}
input, textarea {
    background-color: #101923 !important;
    border-color: #364555 !important;
    color: #F8FAFC !important;
}
[data-testid="stChatMessage"] {
    background: #141D28;
    border: 1px solid #2B3949;
    border-radius: 12px;
}

/* Sidebar branding card */
.sidebar-brand {
    background: linear-gradient(135deg, #17212D 0%, #26384B 100%);
    border: 1px solid #34485D;
    color: #FFFFFF;
    padding: 1rem 1.1rem;
    border-radius: 14px;
    margin-bottom: 1rem;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.22);
}
.sidebar-brand h3 {
    margin: 0 0 0.25rem 0;
    font-size: 1.05rem;
    font-weight: 700;
    color: #FFFFFF;
}
.sidebar-brand p {
    margin: 0;
    font-size: 0.82rem;
    color: #DBEAFE;
    line-height: 1.35;
}

/* Hero Banner */
.hero-banner {
    background:
        radial-gradient(ellipse at 90% 15%, rgba(143,177,212,.18), transparent 35%),
        linear-gradient(120deg, #111923 0%, #182431 58%, #26394B 100%);
    border: 1px solid #34485D;
    color: #FFFFFF;
    padding: 2rem 2.2rem;
    border-radius: 20px;
    margin-bottom: 1.6rem;
    box-shadow: 0 16px 36px rgba(0, 0, 0, 0.24);
}
.hero-badge {
    display: inline-block;
    background: rgba(255, 255, 255, 0.16);
    border: 1px solid rgba(255, 255, 255, 0.28);
    color: #E0F2FE;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    padding: 0.28rem 0.75rem;
    border-radius: 999px;
    margin-bottom: 0.85rem;
}
.hero-title {
    font-size: 2rem;
    font-weight: 800;
    line-height: 1.2;
    margin: 0 0 0.55rem 0;
    color: #FFFFFF;
}
.hero-subtitle {
    font-size: 1.03rem;
    line-height: 1.55;
    color: #E2E8F0;
    margin: 0;
    max-width: 820px;
}

/* Feature / Info Cards */
.ui-card {
    background: #111827;
    border: 1px solid #273449;
    border-radius: 14px;
    padding: 1.2rem 1.25rem;
    height: 100%;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12);
    transition: transform 0.18s ease, box-shadow 0.18s ease, border-color 0.18s ease;
}
.ui-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 26px rgba(0, 0, 0, 0.22);
    border-color: #3B82F6;
}
.ui-card-icon {
    font-size: 1.6rem;
    margin-bottom: 0.45rem;
}
.ui-card-title {
    font-size: 1.04rem;
    font-weight: 700;
    color: #F8FAFC;
    margin-bottom: 0.35rem;
}
.ui-card-body {
    font-size: 0.92rem;
    color: #CBD5E1;
    line-height: 1.5;
}

/* Step-by-Step Guide Cards */
.step-item {
    display: flex;
    gap: 1rem;
    align-items: flex-start;
    background: #111827;
    border: 1px solid #273449;
    border-left: 4px solid #3B82F6;
    border-radius: 12px;
    padding: 1rem 1.15rem;
    margin-bottom: 0.75rem;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.12);
}
.step-num {
    flex-shrink: 0;
    width: 30px;
    height: 30px;
    border-radius: 50%;
    background: #2563EB;
    color: #FFFFFF;
    font-weight: 700;
    font-size: 0.9rem;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-top: 2px;
}
.step-content h4 {
    margin: 0 0 0.25rem 0;
    font-size: 1rem;
    font-weight: 700;
    color: #F1F5F9;
}
.step-content p {
    margin: 0;
    font-size: 0.92rem;
    color: #CBD5E1;
    line-height: 1.5;
}

/* Callout Boxes */
.callout-box {
    border-radius: 12px;
    padding: 1rem 1.15rem;
    margin: 0.85rem 0 1.1rem 0;
    border: 1px solid;
    font-size: 0.93rem;
    line-height: 1.5;
}
.callout-info {
    background: #111C30;
    border-color: #1E3A5F;
    color: #BFDBFE;
}
.callout-warning {
    background: #2A2112;
    border-color: #6B4E1A;
    color: #FDE68A;
}
.callout-danger {
    background: #2B1619;
    border-color: #6B2630;
    color: #FECACA;
}
.callout-success {
    background: #10241C;
    border-color: #1C5A3D;
    color: #A7F3D0;
}

/* Status Pill */
.status-pill {
    display: inline-block;
    padding: 0.22rem 0.65rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
}
.pill-green {
    background: #123122;
    color: #BBF7D0;
}
.pill-amber {
    background: #362914;
    color: #FDE68A;
}
</style>
"""


def load_custom_css() -> None:
    """Inject global custom CSS styles into the current Streamlit page."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero(title: str, subtitle: str, badge: str = "Mobile Tech & Care") -> None:
    """Render a modern gradient hero header banner."""
    safe_badge = html.escape(badge)
    safe_title = html.escape(title)
    safe_subtitle = html.escape(subtitle)
    st.markdown(
        f"""
        <div class="hero-banner">
            <div class="hero-badge">{safe_badge}</div>
            <div class="hero-title">{safe_title}</div>
            <p class="hero-subtitle">{safe_subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card(icon: str, title: str, body: str) -> None:
    """Render a single styled feature or topic card."""
    safe_icon = html.escape(icon)
    safe_title = html.escape(title)
    safe_body = html.escape(body)
    st.markdown(
        f"""
        <div class="ui-card">
            <div class="ui-card-icon">{safe_icon}</div>
            <div class="ui-card-title">{safe_title}</div>
            <div class="ui-card-body">{safe_body}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_card_grid(cards: Iterable[dict[str, str]], columns: int = 3) -> None:
    """Render a responsive grid of cards from a sequence of {icon, title, body} dicts."""
    card_list = list(cards)
    for start in range(0, len(card_list), columns):
        row = card_list[start : start + columns]
        cols = st.columns(columns, gap="medium")
        for col, card in zip(cols, row):
            with col:
                render_card(
                    icon=card.get("icon", "📱"),
                    title=card.get("title", ""),
                    body=card.get("body", ""),
                )


def render_step_list(steps: Iterable[tuple[str, str]]) -> None:
    """Render numbered step-by-step troubleshooting cards."""
    for idx, (title, description) in enumerate(steps, start=1):
        safe_title = html.escape(title)
        safe_desc = html.escape(description)
        st.markdown(
            f"""
            <div class="step-item">
                <div class="step-num">{idx}</div>
                <div class="step-content">
                    <h4>{safe_title}</h4>
                    <p>{safe_desc}</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_callout(message: str, kind: str = "info", title: str | None = None) -> None:
    """Render a highlighted callout box (info, warning, danger, success)."""
    valid_kinds = {"info", "warning", "danger", "success"}
    css_kind = kind if kind in valid_kinds else "info"
    safe_message = html.escape(message)
    title_html = f"<strong>{html.escape(title)}</strong><br/>" if title else ""
    st.markdown(
        f"""
        <div class="callout-box callout-{css_kind}">
            {title_html}{safe_message}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_ask_ai_button(
    prompt_text: str,
    button_label: str = "🤖 Ask AI Chatbot about this issue",
    key: str | None = None,
) -> None:
    """Store a pre-filled question in session state and jump to the AI Chatbot page."""
    btn_key = key or f"ask_ai_{hashlib.sha1(prompt_text.encode('utf-8')).hexdigest()[:10]}"
    if st.button(button_label, key=btn_key, type="primary"):
        st.session_state["prefill_prompt"] = prompt_text
        st.switch_page("views/chatbot.py")
