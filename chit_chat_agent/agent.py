"""Definición de chit_chat_agent y su jerarquía de derivación (ADK)."""

from google.adk.agents import Agent

from .prompts import (
    CHIT_CHAT_DESCRIPTION,
    CHIT_CHAT_INSTRUCTION,
    MODEL,
    SPECIALIST_PLACEHOLDER_DESCRIPTION,
    SPECIALIST_PLACEHOLDER_INSTRUCTION,
)

# Placeholder del agente destino. En un sistema real, este sería el agente
# especialista (técnico/legal/médico/comercial) o un coordinador con sus propios
# sub_agents y tools. Su `description` es lo que le permite al LLM decidir cuándo
# transferirle el control.
specialist_agent = Agent(
    name="specialist_agent",
    model=MODEL,
    description=SPECIALIST_PLACEHOLDER_DESCRIPTION,
    instruction=SPECIALIST_PLACEHOLDER_INSTRUCTION,
)

root_agent = Agent(
    name="chit_chat_agent",
    model=MODEL,
    description=CHIT_CHAT_DESCRIPTION,
    instruction=CHIT_CHAT_INSTRUCTION,
    sub_agents=[specialist_agent],
)
