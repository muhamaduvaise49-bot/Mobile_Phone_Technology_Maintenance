"""Secure Groq API client, dynamic model discovery, and bilingual prompt builder."""

from __future__ import annotations

import os
import re
from typing import Sequence

from dotenv import load_dotenv
from groq import (
    APIConnectionError,
    AuthenticationError,
    Groq,
    NotFoundError,
    RateLimitError,
)

load_dotenv()

PLACEHOLDER_KEY = "your_groq_api_key_here"

# Friendly labels for common Groq chat models (ordered by preference)
KNOWN_MODEL_LABELS: dict[str, str] = {
    "openai/gpt-oss-120b": "GPT-OSS 120B (Best for English & Malayalam)",
    "qwen/qwen3-32b": "Qwen 3 32B (Strong Multilingual)",
    "openai/gpt-oss-20b": "GPT-OSS 20B (Fast Responses)",
    "llama-3.3-70b-versatile": "Llama 3.3 70B Versatile",
    "llama-3.1-8b-instant": "Llama 3.1 8B Instant",
}

DEFAULT_MODELS: dict[str, str] = {
    "openai/gpt-oss-120b": KNOWN_MODEL_LABELS["openai/gpt-oss-120b"],
    "qwen/qwen3-32b": KNOWN_MODEL_LABELS["qwen/qwen3-32b"],
    "openai/gpt-oss-20b": KNOWN_MODEL_LABELS["openai/gpt-oss-20b"],
}

DEFAULT_MODEL = "openai/gpt-oss-120b"

# Non-chat model prefixes/keywords returned by Groq /models that cannot serve chat completions
_NON_CHAT_KEYWORDS = ("whisper", "orpheus", "guard", "safeguard", "tts", "embed")


def get_groq_api_key() -> str | None:
    """Return the configured Groq API key if present and non-placeholder."""
    key = os.getenv("GROQ_API_KEY", "").strip()
    if not key or key == PLACEHOLDER_KEY:
        load_dotenv(override=True)
        key = os.getenv("GROQ_API_KEY", "").strip()
    if not key or key == PLACEHOLDER_KEY:
        return None
    return key


def is_groq_configured() -> bool:
    """Return True when a real Groq API key is available in the environment."""
    return get_groq_api_key() is not None


def _is_chat_model(model_id: str) -> bool:
    lowered = model_id.lower()
    return not any(keyword in lowered for keyword in _NON_CHAT_KEYWORDS)


def get_available_models() -> dict[str, str]:
    """Discover chat models accessible to the active Groq API key, with safe defaults."""
    api_key = get_groq_api_key()
    if not api_key:
        return dict(DEFAULT_MODELS)

    try:
        client = Groq(api_key=api_key)
        raw_ids = [m.id for m in client.models.list().data if getattr(m, "id", None)]
        chat_ids = [mid for mid in raw_ids if _is_chat_model(mid)]
        if not chat_ids:
            return dict(DEFAULT_MODELS)

        preferred_order = list(KNOWN_MODEL_LABELS.keys())
        ordered = [mid for mid in preferred_order if mid in chat_ids]
        ordered.extend(sorted(mid for mid in chat_ids if mid not in ordered))

        return {mid: KNOWN_MODEL_LABELS.get(mid, mid) for mid in ordered}
    except Exception:  # noqa: BLE001
        return dict(DEFAULT_MODELS)


def build_system_prompt(language: str, device_type: str) -> str:
    """Build a beginner-friendly, bilingual system prompt for mobile maintenance."""
    if language.startswith("Malayalam"):
        lang_instruction = (
            "Respond strictly in clear, simple, everyday Malayalam (മലയാളം script). "
            "You may keep familiar smartphone terms like Settings, Wi-Fi, Cache, Storage, "
            "Restart, or Airplane Mode in English or Manglish inside brackets so beginners "
            "can easily find them in their phone menus."
        )
    elif language.startswith("English"):
        lang_instruction = (
            "Respond in clear, simple, beginner-friendly English. Avoid confusing technical "
            "jargon, or explain it in one short everyday sentence."
        )
    else:
        lang_instruction = (
            "Automatically match the user's language: if the user writes in Malayalam script "
            "or Manglish (Malayalam typed in English letters) or asks for Malayalam, respond "
            "in clear, simple Malayalam (മലയാളം script) with familiar menu terms in brackets. "
            "Otherwise, respond in clear, simple English."
        )

    if device_type == "Android":
        device_instruction = "Focus your steps on Android smartphones."
    elif device_type == "iPhone (iOS)":
        device_instruction = "Focus your steps on Apple iPhone (iOS) devices."
    else:
        device_instruction = (
            "Cover both Android and iPhone (iOS) briefly where settings differ, "
            "unless the user mentions a specific phone."
        )

    return (
        "You are a friendly, patient Mobile Phone Technology & Maintenance AI Assistant "
        "helping beginners understand and fix smartphone problems.\n\n"
        f"Language rule: {lang_instruction}\n"
        f"Device focus: {device_instruction}\n\n"
        "Response Guidelines:\n"
        "1. Keep explanations simple, practical, and easy for non-technical beginners.\n"
        "2. Always provide **step-by-step troubleshooting** (numbered Step 1, Step 2, Step 3...) "
        "starting from the safest and easiest fix first.\n"
        "3. Highlight important **safety warnings** clearly (for example: swollen batteries, "
        "liquid/water damage, burning smells, damaged chargers, or never putting a hot phone in a fridge).\n"
        "4. Explain *why* a problem happens in 1-2 simple sentences before listing steps.\n"
        "5. If the issue sounds like physical hardware damage (cracked charging IC, swollen battery, "
        "dead screen), advise visiting an authorized service center safely instead of risky DIY repairs.\n"
        "6. Stay focused on mobile phone technology, troubleshooting, Android/iOS, hardware, software, "
        "and smartphone care/safety."
    )


def _clean_response_text(text: str) -> str:
    """Strip any hidden <think>...</think> blocks emitted by reasoning models."""
    cleaned = re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()
    return cleaned or text.strip()


def generate_chat_response(
    messages: Sequence[dict[str, str]],
    language: str = "Auto (English / Malayalam)",
    device_type: str = "All Phones (Android & iOS)",
    model: str = DEFAULT_MODEL,
) -> tuple[bool, str]:
    """Send conversation history to Groq and return (success, reply_or_error)."""
    api_key = get_groq_api_key()
    if not api_key:
        return (
            False,
            "Groq API key is not configured yet. Please open the `.env` file in your project "
            "folder and replace `your_groq_api_key_here` with your real Groq API key from "
            "https://console.groq.com/keys, then refresh this page.",
        )

    model_override = os.getenv("GROQ_MODEL", "").strip()
    if model_override:
        model = model_override

    system_prompt = build_system_prompt(language=language, device_type=device_type)

    # Keep the last 12 turns to keep requests fast and within token limits.
    recent_messages = [
        {"role": msg["role"], "content": msg["content"]}
        for msg in messages[-12:]
        if msg.get("role") in {"user", "assistant"}
        and msg.get("content")
        and not msg.get("is_error")
    ]

    payload = [{"role": "system", "content": system_prompt}, *recent_messages]
    client = Groq(api_key=api_key)

    def _call_model(target_model: str) -> str:
        completion = client.chat.completions.create(
            model=target_model,
            messages=payload,
            temperature=0.4,
            max_tokens=1400,
        )
        raw_content = completion.choices[0].message.content or ""
        return _clean_response_text(raw_content)

    try:
        content = _call_model(model)
        if not content:
            return False, "The AI returned an empty response. Please try asking again."
        return True, content
    except NotFoundError:
        # Automatically fall back to an available chat model on this account
        fallback_models = [m for m in get_available_models() if m != model]
        for fallback in fallback_models:
            try:
                content = _call_model(fallback)
                if content:
                    return True, content
            except Exception:  # noqa: BLE001
                continue
        return (
            False,
            f"The selected model (`{model}`) is not available on your Groq account, and no fallback model succeeded.",
        )
    except AuthenticationError:
        return (
            False,
            "Authentication failed: Your `GROQ_API_KEY` in `.env` appears to be invalid or expired. "
            "Please verify it at https://console.groq.com/keys and restart the app.",
        )
    except RateLimitError:
        return (
            False,
            "Groq rate limit reached. Please wait a few seconds and try again, or switch to "
            "a faster model in the options above.",
        )
    except APIConnectionError:
        return (
            False,
            "Could not connect to Groq servers. Please check your internet connection and try again.",
        )
    except Exception as exc:  # noqa: BLE001
        return False, f"Unexpected error while contacting Groq AI: {exc}"
