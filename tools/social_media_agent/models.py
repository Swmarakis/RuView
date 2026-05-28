from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class Platform(str, Enum):
    INSTAGRAM = "instagram"
    TIKTOK = "tiktok"
    BOTH = "both"


class ContentType(str, Enum):
    CAPTION = "caption"
    IDEA = "idea"
    CALENDAR_ITEM = "calendar_item"


@dataclass
class PostCaption:
    platform: Platform
    topic: str
    caption: str
    hashtags: list[str] = field(default_factory=list)
    hook: Optional[str] = None  # TikTok video hook/opening line

    def display(self) -> str:
        lines = []
        if self.hook:
            lines.append(f"Hook: {self.hook}\n")
        lines.append(self.caption)
        if self.hashtags:
            lines.append("\n" + " ".join(f"#{tag}" for tag in self.hashtags))
        return "\n".join(lines)


@dataclass
class ContentIdea:
    platform: Platform
    title: str
    description: str
    content_type: str  # e.g. "Reel", "Post", "Story", "TikTok video"
    estimated_engagement: str  # e.g. "High", "Medium"

    def display(self) -> str:
        return (
            f"[{self.content_type} — {self.platform.value.title()}] {self.title}\n"
            f"  {self.description}\n"
            f"  Engagement potential: {self.estimated_engagement}"
        )


@dataclass
class CalendarItem:
    day: str
    platform: Platform
    idea: str
    caption_hint: str

    def display(self) -> str:
        return f"{self.day} [{self.platform.value.title()}]: {self.idea}\n  → {self.caption_hint}"
