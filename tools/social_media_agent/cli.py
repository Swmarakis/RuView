import sys

import click

from .agent import SocialMediaAgent
from .models import Platform


def _agent() -> SocialMediaAgent:
    try:
        return SocialMediaAgent()
    except EnvironmentError as e:
        click.echo(click.style(f"Error: {e}", fg="red"), err=True)
        sys.exit(1)


@click.group()
def cli() -> None:
    """GunExperience.gr social media content agent.

    Generates captions, ideas, and content calendars for TikTok and Instagram.

    \b
    Setup:
      export ANTHROPIC_API_KEY=sk-ant-...

    \b
    Examples:
      python -m tools.social_media_agent caption --topic "range day with friends"
      python -m tools.social_media_agent caption --platform tiktok --topic "first time shooting"
      python -m tools.social_media_agent ideas --count 8
      python -m tools.social_media_agent calendar --weeks 2
    """


@cli.command()
@click.option(
    "--platform",
    "-p",
    type=click.Choice(["instagram", "tiktok", "both"], case_sensitive=False),
    default="both",
    show_default=True,
    help="Target platform",
)
@click.option("--topic", "-t", required=True, help='Post topic, e.g. "range day with friends"')
@click.option("--context", "-c", default=None, help="Extra context (promo, event details, etc.)")
def caption(platform: str, topic: str, context: str | None) -> None:
    """Generate post captions with hashtags."""
    agent = _agent()
    click.echo(click.style(f"\nGenerating {platform} caption for: {topic}", fg="cyan"))
    captions = agent.generate_caption(Platform(platform), topic, context)

    for post in captions:
        click.echo(f"\n{'─' * 60}")
        click.echo(click.style(f"Platform: {post.platform.value.upper()}", bold=True))
        click.echo(post.display())

    click.echo(f"\n{'─' * 60}")


@cli.command()
@click.option(
    "--platform",
    "-p",
    type=click.Choice(["instagram", "tiktok", "both"], case_sensitive=False),
    default="both",
    show_default=True,
    help="Target platform",
)
@click.option("--count", "-n", default=5, show_default=True, help="Number of ideas to generate")
def ideas(platform: str, count: int) -> None:
    """Generate content ideas for posts and videos."""
    agent = _agent()
    click.echo(click.style(f"\nGenerating {count} content ideas for {platform}...", fg="cyan"))
    content_ideas = agent.generate_ideas(count, Platform(platform))

    for i, idea in enumerate(content_ideas, 1):
        click.echo(f"\n{i}. {idea.display()}")

    click.echo()


@cli.command()
@click.option("--weeks", "-w", default=1, show_default=True, help="Number of weeks to plan")
def calendar(weeks: int) -> None:
    """Generate a content calendar."""
    agent = _agent()
    click.echo(click.style(f"\nBuilding {weeks}-week content calendar...", fg="cyan"))
    items = agent.generate_calendar(weeks)

    click.echo()
    for item in items:
        click.echo(item.display())
        click.echo()


def main() -> None:
    cli()
