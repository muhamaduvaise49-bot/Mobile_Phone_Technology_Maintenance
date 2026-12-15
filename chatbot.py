"""AI Mobile Maintenance Chatbot powered by Groq (supports English & Malayalam)."""

import streamlit as st

from utils.groq_client import (
    DEFAULT_MODEL,
    generate_chat_response,
    get_available_models,
    is_groq_configured,
)
from utils.styles import render_callout, render_hero

render_hero(
    badge="Groq AI Assistant • English & മലയാളം",
    title="AI Mobile Maintenance Chatbot",
    subtitle=(
        "Ask any smartphone troubleshooting or technology question in English or Malayalam "
        "(മലയാളം) and receive simple, step-by-step beginner guidance."
    ),
)

if "chat_messages" not in st.session_state:
    st.session_state["chat_messages"] = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 നമസ്കാരം! I am your **Mobile Phone Maintenance AI Assistant**.\n\n"
                "Ask me anything about battery draining, charging problems, overheating, slow phones, "
                "Wi-Fi/4G/5G network issues, or Android/iOS tips in **English** or **മലയാളം**!"
            ),
        }
    ]

if not is_groq_configured():
    render_callout(
        "Your Groq API key is not configured yet. To chat with the AI:\n"
        "1) Visit https://console.groq.com/keys and create a free API key.\n"
        "2) Open the `.env` file in your project folder.\n"
        "3) Replace `your_groq_api_key_here` with your real key and save the file.\n"
        "4) Refresh this page.",
        kind="warning",
        title="Groq API Key Required in .env",
    )

# Chatbot configuration toolbar
ctrl1, ctrl2, ctrl3, ctrl4 = st.columns([1.3, 1.3, 1.6, 0.8])
with ctrl1:
    language_choice = st.selectbox(
        "Response Language",
        [
            "Auto (English / Malayalam)",
            "English",
            "Malayalam (മലയാളം)",
        ],
        index=0,
    )
with ctrl2:
    device_choice = st.selectbox(
        "Phone Type",
        [
            "All Phones (Android & iOS)",
            "Android",
            "iPhone (iOS)",
        ],
        index=0,
    )
@st.cache_data(ttl=300, show_spinner=False)
def _load_models(configured: bool) -> dict[str, str]:
    """Cache available Groq chat models for 5 minutes."""
    _ = configured
    return get_available_models()


with ctrl3:
    available_models = _load_models(is_groq_configured())
    model_options = list(available_models.keys())
    default_idx = model_options.index(DEFAULT_MODEL) if DEFAULT_MODEL in model_options else 0
    model_choice = st.selectbox(
        "Groq AI Model",
        model_options,
        index=default_idx,
        format_func=lambda m: available_models[m],
    )
with ctrl4:
    st.markdown("<div style='height: 1.75rem;'></div>", unsafe_allow_html=True)
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state["chat_messages"] = [
            {
                "role": "assistant",
                "content": (
                    "Chat cleared! Ask me a new question in **English** or **മലയാളം**."
                ),
            }
        ]
        st.rerun()

# Quick sample prompts for beginners (English & Malayalam)
st.markdown("##### Quick Sample Questions (Click to Ask)")
sample_prompts = [
    ("🔋 Battery Draining Fast", "My phone battery drains very fast even when I am not using it. Give me simple step-by-step fixes."),
    ("🌡️ ഫോൺ ചൂടാകുന്നു (ML)", "എന്റെ ഫോൺ ചാർജ് ചെയ്യുമ്പോൾ വളരെയധികം ചൂടാകുന്നു. എന്താണ് പരിഹാരം? ലളിതമായി ഘട്ടം ഘട്ടമായി പറഞ്ഞുതരൂ."),
    ("⚡ Phone Hanging / Slow", "My Android phone is hanging and running very slowly. What should I do step by step?"),
    ("📶 വൈഫൈ കിട്ടുന്നില്ല (ML)", "എന്റെ ഫോണിൽ Wi-Fi കണക്ട് ആകുന്നുണ്ട്, പക്ഷേ ഇന്റർനെറ്റ് കിട്ടുന്നില്ല. എങ്ങനെ ശരിയാക്കാം?"),
]

q_cols = st.columns(4)
clicked_sample: str | None = None
for col, (label, prompt) in zip(q_cols, sample_prompts):
    with col:
        if st.button(label, use_container_width=True):
            clicked_sample = prompt

# Render chat history
for msg in st.session_state["chat_messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Check for pre-filled prompt from troubleshooting pages, sample button, or chat input
prefill = st.session_state.pop("prefill_prompt", None)
user_input = st.chat_input("Ask your mobile phone question in English or മലയാളം...")
active_prompt = prefill or clicked_sample or user_input

if active_prompt:
    st.session_state["chat_messages"].append({"role": "user", "content": active_prompt})
    with st.chat_message("user"):
        st.markdown(active_prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking... / ഉത്തരം തയ്യാറാക്കുന്നു..."):
            ok, reply = generate_chat_response(
                messages=st.session_state["chat_messages"],
                language=language_choice,
                device_type=device_choice,
                model=model_choice,
            )
        if ok:
            st.markdown(reply)
        else:
            st.error(reply)

    st.session_state["chat_messages"].append(
        {"role": "assistant", "content": reply, "is_error": not ok}
    )
    if prefill or clicked_sample:
        st.rerun()
