import os
import platform
from colorama import Fore, Style

print("""

 _ __ ___ _ __ ___   _____   _____ _ __ 
| '__/ _ \ '_ ` _ \ / _ \ \ / / _ \ '__|
| | |  __/ | | | | | (_) \ V /  __/ |   
|_|  \___|_| |_| |_|\___/ \_/ \___|_|                                                                
""" + Fore.CYAN + "тгк @blumdevelop" + Style.RESET_ALL + "\n")
def get_user_data_dir():
    if platform.system() == "Windows":
        return os.path.join(os.getenv("APPDATA"), "MyApp")
    else:
        return os.path.join(os.path.expanduser("~"), ".myapp")

def delete_activated_key():
    user_data_dir = get_user_data_dir()
    activated_key_path = os.path.join(user_data_dir, "activated_key.txt")
    if os.path.exists(activated_key_path):
        print(Fore.RESET + "[" + Fore.YELLOW + "BlumDev" + Fore.RESET + "] Файл с активированным ключом найден." + Style.RESET_ALL)
        choice = input("[BlumDev] Хотите удалить файл с активированным ключом? (y/n): ").lower()
        if choice == "y":
            os.remove(activated_key_path)
            print(Fore.RESET + "[" + Fore.YELLOW + "BlumDev" + Fore.RESET + "] Файл с активированным ключом успешно удален." + Style.RESET_ALL)
        elif choice == "n":
            print(Fore.RESET + "[" + Fore.YELLOW + "BlumDev" + Fore.RESET + "] Удаление отменено." + Style.RESET_ALL)
        else:
            print(Fore.RESET + "[" + Fore.YELLOW + "BlumDev" + Fore.RESET + "] Неверный выбор. Удаление отменено." + Style.RESET_ALL)
    else:
        print(Fore.RESET + "[" + Fore.YELLOW + "BlumDev" + Fore.RESET + "] Файл с активированным ключом не найден." + Style.RESET_ALL)

# Вызов функции для удаления файла
delete_activated_key()
