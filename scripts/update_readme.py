from pathlib import Path

from dotenv import load_dotenv
from requests import Session
from tabulate import tabulate

from scripts.aoc import (
    all_years,
    fetch_day_title,
    fetch_stars,
    generate_day_url,
    generate_session,
)

START_MARKER = "<!-- AOC_PROGRESS_START -->"
END_MARKER = "<!-- AOC_PROGRESS_END -->"


def generate_year_table(year: int, session: Session) -> str:
    """Build a Markdown progress table for a single AoC year."""
    stars = fetch_stars(year, session)
    if sum(stars.values()) == 0 and not (Path("solutions") / str(year)).is_dir():
        return ""

    def generate_day_row(day: int, star_count: int) -> list[str]:
        solution_path = Path(f"solutions/{year}/day{day:02d}.py")
        solution_cell = (
            f"[{solution_path.name}]({solution_path.as_posix()})"
            if solution_path.exists()
            else "—"
        )
        return [
            f"[{fetch_day_title(year, day, session)}]({generate_day_url(year, day)})",
            "⭐" * star_count,
            solution_cell,
        ]

    rows = [generate_day_row(day, star_count) for day, star_count in sorted(stars.items())]
    table = tabulate(rows, headers=["Dag", "Stjärnor", "Lösning"], tablefmt="github")
    return f"### {year}\n{table}\n"


def generate_markdown(session: Session) -> str:
    """Build Markdown tables for all active AoC years."""
    tables = [generate_year_table(year, session) for year in all_years(session)]
    return "\n".join(table for table in tables if table)


def update_readme_section(readme_path: Path, new_body: str) -> None:
    content = readme_path.read_text(encoding="utf-8")

    try:
        start_idx = content.index(START_MARKER) + len(START_MARKER)
        end_idx = content.index(END_MARKER, start_idx)
    except ValueError as e:
        raise RuntimeError(
            f"Could not find {START_MARKER} ... {END_MARKER} in {readme_path}"
        ) from e

    # Keep newlines around the body so the markers stay on their own lines
    replacement = f"\n{new_body.strip()}\n"
    updated = content[:start_idx] + replacement + content[end_idx:]

    if updated != content:
        readme_path.write_text(updated, encoding="utf-8")


def main() -> None:
    load_dotenv()
    session = generate_session()
    content = generate_markdown(session)
    update_readme_section(Path("README.md"), content)


if __name__ == "__main__":
    main()