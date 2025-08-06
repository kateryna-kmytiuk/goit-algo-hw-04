from colorama import Fore
from pathlib import Path
import sys


def print_directory(path, space = ""):
    print(f"{space}{Fore.BLUE}{path.name}/")
    space += "    " 

    for item in sorted(path.iterdir()):
        if item.is_dir():
            print_directory(item, space)
        else:
            print(f"{space}{Fore.GREEN}{item.name}")
    Fore.RESET


def check_directory(directory_path):
    path = Path(directory_path)

    if not path.exists():
        return f"{Fore.RED}Помилка:{Fore.RESET} Шлях не існує!"
    if not path.is_dir():
        return f"{Fore.RED}Помилка:{Fore.RESET} Це не директорія!"

    return print_directory(path)


path = sys.argv[1]
# path = input("Введіть шлях до директорії: ").strip()
result = check_directory(path)
if result is not None:
    print(result)