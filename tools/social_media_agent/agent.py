import json
import os
from typing import Optional

import anthropic

from .models import CalendarItem, ContentIdea, Platform, PostCaption
from .prompts import (
    CALENDAR_SYSTEM,
    IDEAS_SYSTEM,
    INSTAGRAM_CAPTION_SYSTEM,
    TIKTOK_CAPTION_SYSTEM,
)

_FAST_MODEL = "claude-haiku-4-5-20251001"
_SMART_MODEL = "claude-sonnet-4-6"


def _get_client() -> anthropic.Anthropic:
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY not set. Export it before running:\n"
            "  export ANTHROPIC_API_KEY=sk-ant-..."
        )
    return anthropic.Anthropic(api_key=api_key)


def _call(client: anthropic.Anthropic, system: str, user: str, model: str) -> str:
    message = client.messages.create(
        model=model,
        max_tokens=1024,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return message.content[0].text


def _parse_json(raw: str) -> dict | list:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    return json.loads(raw.strip())


class SocialMediaAgent:
    """Content generation agent for gunexperience.gr TikTok and Instagram."""

    def __init__(self) -> None:
        self._client = _get_client()

    def generate_caption(
        self, platform: Platform, topic: str, extra_context: Optional[str] = None
    ) -> list[PostCaption]:
        """Generate post captions for a given topic."""
        platforms = (
            [Platform.INSTAGRAM, Platform.TIKTOK]
            if platform == Platform.BOTH
            else [platform]
        )
        results: list[PostCaption] = []
        for p in platforms:
            system = (
                INSTAGRAM_CAPTION_SYSTEM
                if p == Platform.INSTAGRAM
                else TIKTOK_CAPTION_SYSTEM
            )
            user_msg = f"Topic: {topic}"
            if extra_context:
                user_msg += f"\nAdditional context: {extra_context}"

            raw = _call(self._client, system, user_msg, _FAST_MODEL)
            data = _parse_json(raw)

            results.append(
                PostCaption(
                    platform=p,
                    topic=topic,
                    caption=data["caption"],
                    hashtags=data.get("hashtags", []),
                    hook=data.get("hook"),
                )
            )
        return results

    def generate_ideas(
        self, count: int = 5, platform: Platform = Platform.BOTH
    ) -> list[ContentIdea]:
        """Generate content ideas for Instagram and/or TikTok."""
        platform_note = (
            f"Focus on {platform.value} only."
            if platform != Platform.BOTH
            else "Mix ideas between Instagram and TikTok."
        )
        user_msg = f"Generate {count} content ideas. {platform_note}"
        raw = _call(self._client, IDEAS_SYSTEM, user_msg, _FAST_MODEL)
        data = _parse_json(raw)

        ideas: list[ContentIdea] = []
        for item in data:
            ideas.append(
                ContentIdea(
                    platform=Platform(item.get("platform", "both").lower()),
                    title=item["title"],
                    description=item["description"],
                    content_type=item.get("content_type", "Post"),
                    estimated_engagement=item.get("estimated_engagement", "Medium"),
                )
            )
        return ideas

    def generate_calendar(self, weeks: int = 1) -> list[CalendarItem]:
        """Generate a content calendar spanning the given number of weeks."""
        user_msg = (
            f"Create a {weeks}-week content calendar starting from next Monday. "
            "Include a healthy mix of Instagram posts/Reels and TikTok videos."
        )
        raw = _call(self._client, CALENDAR_SYSTEM, user_msg, _SMART_MODEL)
        data = _parse_json(raw)

        items: list[CalendarItem] = []
        for item in data:
            items.append(
                CalendarItem(
                    day=item["day"],
                    platform=Platform(item.get("platform", "instagram").lower()),
                    idea=item["idea"],
                    caption_hint=item.get("caption_hint", ""),
                )
            )
        return items
