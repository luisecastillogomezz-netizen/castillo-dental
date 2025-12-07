import os
import platform

def clear_screen():
    system = platform.system()
    if system == 'Windows':
        os.system('cls')
    else:
        os.system('clear')

def print_header(title: str):
    clear_screen()
    print("=" * 50)
    print(f"   CASTILLO DENTAL - {title}")
    print("=" * 50)
    print()

def get_input(prompt: str, required: bool = True) -> str:
    while True:
        value = input(prompt).strip()
        if required and not value:
            print("Error: Este campo es obligatorio.")
            continue
        return value
