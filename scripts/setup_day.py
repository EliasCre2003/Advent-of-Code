import requests
import os
from dotenv import load_dotenv  # pip install dotenv
from bs4 import BeautifulSoup  # pip install bs4
import json
from datetime import date

from scripts.template import generate_template
from toolbox.aoc import *


MAIN_PYTHON_FILENAME = 'main.py'
MAIN_INPUT_FILENAME = 'input.txt'
TEST_INPUT_FILENAME = 'test.txt'
ADD_TO_VSCODE_LAUNCH_FILE = True



def get_template_code():
    with open('template.py', 'r') as f:
        return f.read()


def add_to_launch_json(day: int, year: int):
    directory = '.vscode'
    filepath = directory + '/launch.json'
    if not os.path.isfile(filepath):
        struct = {
            'version': '0.2.0',
            'configurations': []
        }
        os.makedirs(directory, exist_ok=True)
        with open(filepath, 'w') as f:
            f.write(json.dumps(struct, indent=4))
    else:
        with open(filepath, 'r') as f:
            struct = json.loads(f.read())
    debug_conf = {
        'name': f'Python: Y{year} D{day:02}',
        'type': 'debugpy',
        'request': 'launch',
        'program': f'${{workspaceFolder}}/solutions/{year}/day{day:02d}.py',
        'cwd': f'${{workspaceFolder}}',
        'console': 'integratedTerminal',
        'justMyCode': True
    }
    if debug_conf in struct['configurations']:
        print('Debug configuration already exists in launch.json')
        return
    struct['configurations'].append(debug_conf)
    with open(filepath, 'w') as f:
        f.write(json.dumps(struct, indent=4))


def main():
    load_dotenv()
    session = requests.Session()
    try:
        session_cookie = os.getenv('SESSION_COOKIE')
        have_cookie = session_cookie is not None
        if have_cookie:
            session.cookies.set('session', session_cookie)
    except Exception as e:
        print(f'Error: Could not load session cookie, won\'t fetch personal input: {e}')
        have_cookie = False
    
    today = date.today()
    while True:
        try:    
            inp = input('Year: ')
            if len(inp) == 0:
                year = today.year
            else:
                year = int(inp)
            break
        except ValueError:
            print("Please enter a valid year.")    
    while True:
        try:    
            inp = input('Day: ')
            if len(inp) == 0:
                day = today.day
            else:
                day = int(inp)
            break
        except ValueError:
            print("Please enter a valid day.")
    while True:
        overwrite = input('Do you want to overwrite files that potentially already exist? (this could overwrite your code) [y/n]: ')
        if overwrite == '': overwrite = 'n'
        if overwrite not in ('y', 'n'): 
            print('Only n, or y, is a valid answer')
            continue
        break
    overwrite = True if overwrite == 'y' else False

    solution_filename = f'day{day:02d}.py'
    solution_directory = f'solutions/{year}'
    os.makedirs(solution_directory, exist_ok=True)

    input_filename = f'day{day:02d}_input.txt'
    test_filename = f'day{day:02d}_test.txt'
    input_directory = f'inputs/{year}'
    os.makedirs(input_directory, exist_ok=True)

    if (not os.path.isfile(filepath := os.path.join(input_directory, input_filename)) or overwrite) and have_cookie:
        print(f'Fetching input for {year} Day {day}...')
        try:
            day_input = fetch_day_input(day, year, session)
            print('Found input!')
        except:
            print(f'Error: could not fetch input for some reason')
            day_input = ''
        save_day_input(day, year, day_input)
    else:
        print('Input file already exists')

    if not os.path.isfile(filepath := os.path.join(input_directory, test_filename)) or overwrite:
        print(f'Fetching test input for {year} Day {day}')
        try:
            test_input = fetch_day_test(day, year, session)
            print('Found test input!')
        except:
            print(f'Error: could not fetch test input for some reason')
            test_input = ''
        save_day_test(day, year, test_input)
    else:
        print('Test input file already exists')

    if not os.path.isfile(filepath := os.path.join(solution_directory, solution_filename)) or overwrite:
        with open(filepath, 'w') as f:
            try:
                template_code = generate_template(year, day)
                f.write(template_code)
            except:
                print('Error: could not find template file')
    else:
        print('Main python file already exists')

    if ADD_TO_VSCODE_LAUNCH_FILE:
        print('Adding to VSCode launch.json...')
        try:
            add_to_launch_json(day, year)
            print('Added to launch.json!')
        except Exception as e:
            print(f'Error: could not add to launch.json: {e}')

    print(f'Done, you can access the instructions for this day at {generate_day_url(year, day)}')


if __name__ == '__main__':
    main()