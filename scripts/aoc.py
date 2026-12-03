import os
from bs4 import BeautifulSoup
import requests

_DAY_SOUP_CACHE: dict[tuple[int, int], BeautifulSoup] = {}
DEFAULT_USER_AGENT = "Advent-of-Code README updater (python-requests)"


def generate_session() -> requests.Session:
    """Create an authenticated requests.Session using AOC_SESSION."""
    token = os.getenv("AOC_SESSION") or os.getenv("SESSION_COOKIE")
    if not token:
        raise RuntimeError("AOC_SESSION environment variable is not set.")
    session = requests.Session()
    session.cookies.set("session", token)
    session.headers.update({"User-Agent": os.getenv("AOC_USER_AGENT", DEFAULT_USER_AGENT)})
    return session


def fetch_stars(year: int, session: requests.Session | None = None) -> dict[int, int]:
    """Fetch earned star counts per unlocked day for a given AoC year."""
    if session is None:
        session = generate_session()
    response = session.get(f"https://adventofcode.com/{year}")
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    if soup.main is None or soup.main.pre is None:
        raise RuntimeError(f"Could not find calendar element for {year}.")

    def parse_stars(element) -> tuple[int, int]:
        parts = element["aria-label"].split(", ", maxsplit=1)
        day = int(parts[0].removeprefix("Day "))
        star_data = parts[1] if len(parts) > 1 else ""
        match star_data:
            case "two stars":
                return day, 2
            case "one star":
                return day, 1
            case _:
                return day, 0

    day_elements = [
        el
        for el in soup.main.pre.find_all("a", recursive=False)
        if el.has_attr("aria-label")
    ]
    return dict(sorted(map(parse_stars, day_elements)))


def generate_day_url(year: int, day: int) -> str:
    return f"https://adventofcode.com/{year}/day/{day}"


def all_years(session: requests.Session | None = None) -> list[int]:
    """Fetch all available Advent of Code event years."""
    if session is None:
        session = generate_session()
    url = "https://adventofcode.com/events"
    response = session.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    if soup.main is None or soup.main.article is None:
        raise RuntimeError("Could not find events list element.")
    year_elements = soup.main.article.find_all("div")
    return [int(element.a.text[1:-1]) for element in year_elements if element.a]


def fetch_day_soup(
    day: int,
    year: int,
    session: requests.Session | None = None,
    cache: dict[tuple[int, int], BeautifulSoup] | None = None,
    force_refetch: bool = False,
) -> BeautifulSoup:
    """Fetch and parse a puzzle page, caching the BeautifulSoup tree in memory."""
    if cache is None:
        cache = _DAY_SOUP_CACHE
    uid = (day, year)
    if uid in cache and not force_refetch:
        return cache[uid]
    if session is None:
        session = requests.Session()
        session.headers.update({"User-Agent": os.getenv("AOC_USER_AGENT", DEFAULT_USER_AGENT)})
    url = generate_day_url(year, day)
    response = session.get(url)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    cache[uid] = soup
    return soup


def fetch_day_title(year: int, day: int, session: requests.Session | None = None) -> str:
    soup = fetch_day_soup(day, year, session)
    h2 = soup.select_one("body > main > article > h2")
    if not h2:
        raise RuntimeError("Could not find puzzle title element.")
    title: str = h2.text
    clean_title = title.removeprefix(f"--- Day {day}: ").removesuffix(" ---")
    return f"{day}. {clean_title}"


def fetch_day_input(day: int, year: int, session: requests.Session | None = None) -> str:
    if session is None:
        session = generate_session()
    url = f"{generate_day_url(year, day)}/input"
    response = session.get(url)
    if response.status_code == 200:
        return response.text
    raise RuntimeError(f"Failed to fetch input: HTTP {response.status_code}")


def fetch_day_test(day: int, year: int, session: requests.Session | None = None) -> str:
    soup = fetch_day_soup(day, year, session)
    code = soup.select_one("body > main > article > pre > code")
    if not code:
        raise RuntimeError("Could not find puzzle test input")
    return code.text

        
def save_day_input(day: int, year: int, input: str):
    directory = f"inputs/{year}"
    os.makedirs(directory, exist_ok=True)
    with open(f"{directory}/day{day:02d}_input.txt", 'w') as f:
        f.write(input)


def save_day_test(day: int, year: int, input: str):
    directory = f"inputs/{year}"
    os.makedirs(directory, exist_ok=True)
    with open(f"{directory}/day{day:02d}_test.txt", 'w') as f:
        f.write(input)