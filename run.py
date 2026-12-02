import argparse
import importlib
import time
from bs4 import BeautifulSoup
import requests
import os
from dotenv import load_dotenv

from setup import fetch_day_input, save_day_input, fetch_day_test, save_day_test


def generate_session() -> requests.Session:
    session = requests.Session()
    session.cookies.set('session', os.getenv('SESSION_COOKIE'))
    return session


def run(year: int, day: int, part: int | None = None, test: bool = True, submit: bool = False, session: requests.Session | None = None) -> None:
    module_name = f"solutions.{year}.day{day:02d}"
    try:
        mod = importlib.import_module(module_name)
    except ModuleNotFoundError:
        print(f"Solution not found: {module_name}")
        return
    
    if session is None: session = generate_session()

    file_input_directory = f"inputs/{year}/day{day:02d}_{'test' if test else 'input'}.txt"
    if not os.path.isfile(file_input_directory):
        if test: save_day_test(day, year, fetch_day_test(day, year, session))
        else: save_day_input(day, year, fetch_day_input(day, year, session))

    with open(file_input_directory, "r") as f:
        input_data = f.read().strip()

    n_stars = fetch_stars(year, day, session)

    parts = [part] if part else [1, 2]
    for current_part in parts:
        fn = getattr(mod, f"part{current_part}", None)
        if fn is None:
            print(f"Part {current_part}: not implemented")
            continue

        start = time.perf_counter()
        result = fn(input_data)
        elapsed_ms = (time.perf_counter() - start) * 1000
        
        if result is None:
            print(f"Part {current_part}: not implemented")
            continue
        
        print(f"Part {current_part}: {result} ({elapsed_ms:.3f} ms). ", end="")
        
        if test:
            print() 
            continue
        
        def report_answer_correctness():
            correct_answer = fetch_answer(year, day, current_part, session)
            if str(result) == correct_answer:
                print(f"Correct!")
            else:
                print(f"Wrong, the correct answer is {correct_answer}")
        
        match n_stars:
            case 2: 
                report_answer_correctness()
            case 1:
                if current_part == 1:
                    report_answer_correctness()
                else:
                    if not submit: continue
                    submit = input(f"Part {current_part} not solved yet. Do you want to submit your answer: {result}? (y/n): ")
                    if submit == "y":
                        post_answer(year, day, result, current_part, session)
            case 0:
                if current_part != 1:
                    continue
                if not submit: continue
                submit = input(f"Part {current_part} not solved yet. Do you want to submit your answer: {result}? (y/n): ")
                if submit == "y":
                    post_answer(year, day, result, current_part, session)



def fetch_stars(year: int, day: int, session: requests.Session | None = None) -> int:
    if session is None: session = generate_session()
    soup = BeautifulSoup(
        session.get(f"https://adventofcode.com/{year}").text,
        "html.parser"
    )
    day_element = soup.main.pre.find("a", {"href": f"/{year}/day/{day}"})
    star_data = day_element["aria-label"].removeprefix(f"Day {day}, ")
    match star_data:
        case 'two stars': return 2
        case 'one star': return 1
        case _: return 0
    
    
def fetch_answer(year: int, day: int, part: int, session: requests.Session | None = None) -> str:
    if session is None: session = generate_session()
    soup = BeautifulSoup(
        session.get(f"https://adventofcode.com/{year}/day/{day}").text,
        "html.parser"
    )
    solution_tags = soup.main.find_all('p', recursive=False)[:2]
    return solution_tags[part-1].code.text
    


def post_answer(year: int, day: int, answer: str, part: int, session: requests.Session | None = None) -> None:
    if 1 > part or 2 < part: raise ValueError(f'Can not post answer to part {part}.')
    url = f"https://adventofcode.com/{year}/day/{day}"
    if session is None: session = generate_session()
    response = session.post(
        url + "/answer", 
        data = {'level': part, 'answer': answer}
    )
    if response.status_code != 200: 
        raise RuntimeError(f'Something went wrong when submitting answer, status code: {response.status_code}')
    # print(response.text)
    soup = BeautifulSoup(response.text, 'html.parser')
    print(soup.select_one('main').text)



def main():
    load_dotenv()
    parser = argparse.ArgumentParser(description="Run Advent of Code solutions.")
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int)
    parser.add_argument("-p", "--part", type=int, choices=[1, 2], default=None)
    parser.add_argument("-t", "--test", action="store_true")
    parser.add_argument("-s", "--submit", action="store_true")
    args = parser.parse_args()
    session = requests.Session()
    session.cookies.set('session', os.getenv('SESSION_COOKIE'))
    run(args.year, args.day, args.part, args.test, args.submit, session)


if __name__ == "__main__":
    main()