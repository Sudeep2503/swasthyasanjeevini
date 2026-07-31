"""Prompt templates and reasoning placeholders for future LLM integration."""

from typing import Any


def build_context_prompt(context: dict[str, Any]) -> str:
    """Build a prompt template that can later be passed to an external LLM."""
    return (
        "You are MediPilot AI Clinical Reasoning Engine. "
        "Summarize the following patient context and return structured clinical insights."
        f"\nContext: {context}"
    )
