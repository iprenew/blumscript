import webbrowser
import pyautogui
import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore
import time
import keyboard
import requests
import random
from pynput.mouse import Button, Controller
import pygetwindow as gw
import tkinter as tk
from tkinter import simpledialog
import numpy as np
import uuid
import platform
import subprocess
import json
import os
from dotenv import load_dotenv
import wget


def download_update(update_url):
    try:
        print("Загрузка обновления...")

        # Обрабатываем URL и задаем имя файла напрямую
        file_name = "BlumDev.rar"
        download_path = os.path.join(os.getcwd(), file_name)

        # Используем wget для загрузки файла
        wget.download(update_url, download_path)

        print("\nОбновление скачано. Путь к файлу:", download_path, "файл появится после закрытия софта.")
    except Exception as e:
        print("Ошибка при скачивании обновления:", str(e))


def check_for_updates():
    try:
        # URL для загрузки информации о версии из GitHub
        version_info_url = "https://raw.githubusercontent.com/drmdev1/ewwwwjwjjjcicnwqo/main/version_info.json"

        # Запрос на получение информации о версии
        response = requests.get(version_info_url)
        if response.status_code == 200:
            # Загрузка информации о версии
            version_info = json.loads(response.text)
            current_version = "1.3"  # Устанавливаем текущую версию по умолчанию
            update_url = version_info["update_url"]

            # Проверка наличия обновлений
            if version_info["current_version"] != current_version:
                print("Доступно обновление. Версия", version_info["current_version"])
                download_update(update_url)  # Скачиваем обновление
            else:
                print("У вас установлена последняя версия.")
        else:
            print("Не удалось получить информацию о версии.")
    except Exception as e:
        print("Произошла ошибка при проверке обновлений:", str(e))

def ask_collect_ice():
    print("Собирать льдинки? (y/n)")
    choice = input("Введите ваш выбор: ").lower()
    if choice == "y":
        return True
    elif choice == "n":
        return False
    else:
        print("Пожалуйста, введите 'y' или 'n'.")
        return ask_collect_ice()

def ask_autogame():
    print("Начать автоигру? (y/n)")
    choice = input("Введите ваш выбор: ").lower()
    if choice == "y":
        return True
    elif choice == "n":
        return False
    else:
        print("Пожалуйста, введите 'y' или 'n'.")
        return ask_autogame()

print('Разработчик @drmdev')
print('Новости об обновлениях в тгк @blumdevelop')

# Функция для поиска файла serviceAccountKey.json
def find_service_account_key():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    for root, dirs, files in os.walk(current_dir):
        for file in files:
            if file == "serviceAccountKey.json":
                return os.path.join(root, file)
    return None

# Функция для инициализации Firebase
def initialize_firebase():
    load_dotenv()
    service_account_path = find_service_account_key()
    if service_account_path:
        cred = credentials.Certificate(service_account_path)
        firebase_admin.initialize_app(cred)
        db = firestore.client()
        return db
    else:
        print("[BlumDev] Файл учетных данных не найден. Обратитесь к разработчику: @drmdev")
        return None

# Функция для получения пути к каталогу данных пользователя
def get_user_data_dir():
    if platform.system() == "Windows":
        return os.path.join(os.getenv("APPDATA"), "MyApp")
    else:
        return os.path.join(os.path.expanduser("~"), ".myapp")

# Функция для сохранения ключа активации
def save_activation_key(activation_key, filename):
    user_data_dir = get_user_data_dir()
    if not os.path.exists(user_data_dir):
        os.makedirs(user_data_dir)
    filepath = os.path.join(user_data_dir, filename)
    with open(filepath, "w") as file:
        file.write(activation_key)

# Функция для активации лицензии
def activate_license(activation_key, db):
    license_ref = db.collection("licenses").document(activation_key)
    license_doc = license_ref.get()
    if not license_doc.exists:
        print("[BlumDev] Ключ активации не найден.")
        return False

    device_id = get_device_id()
    mac_address = get_mac_address()
    device_name = get_device_name()

    if license_doc.get("activated") and license_doc.get("device_id") == device_id:
        print("[BlumDev] Ключ активирован для данного устройства.")
        return True
    elif license_doc.get("activated") and license_doc.get("mac_address") == mac_address:
        print("[BlumDev] Ключ активирован для данного устройства.")
        return True
    elif license_doc.get("activated"):
        print("[BlumDev] Ключ активирован для другого устройства.")
        return False

    license_ref.set({
        "activated": True,
        "device_id": device_id,
        "mac_address": mac_address,
        "device_name": device_name
    }, merge=True)

    # Сохранение ключа в локальный файл
    save_activation_key(activation_key, "activation_key.txt")

    # Сохранение активированного ключа в файл
    save_activation_key(activation_key, "activated_key.txt")

    print("[BlumDev] Ключ успешно активирован для устройства.")
    return True

# Функция для проверки ключа активации
def check_activation_key(activation_key, db):
    license_ref = db.collection("licenses").document(activation_key)
    license_doc = license_ref.get()
    if not license_doc.exists:
        print("[BlumDev] Ключ активации не найден.")
        return False

    device_id = get_device_id()
    if license_doc.get("activated") and license_doc.get("device_id") == device_id:
        print("[BlumDev] Ключ активирован для данного устройства.")
        return True
    else:
        print("[BlumDev] Ключ активации не совпадает с устройством.")
        return False

# Функция для получения идентификатора устройства
def get_device_id():
    return platform.node()

# Функция для получения MAC-адреса устройства
def get_mac_address():
    result = subprocess.run(["getmac"], capture_output=True, text=True, shell=True)
    lines = result.stdout.splitlines()
    return lines[3].split()[0].replace("-", ":")

# Функция для получения имени устройства
def get_device_name():
    return platform.platform()

# Функция для выбора окна Telegram
def choose_window_gui():
    root = tk.Tk()
    root.withdraw()

    windows = gw.getAllTitles()
    if not windows:
        return None

    choice = simpledialog.askstring("Выбор окна Telegram", "Введите номер окна:\n" + "\n".join(
        f"{i}: {window}" for i, window in enumerate(windows)))

    if choice is None or not choice.isdigit():
        return None

    choice = int(choice)
    if 0 <= choice < len(windows):
        return windows[choice]
    else:
        return None

# Инициализация Firebase
db = initialize_firebase()

def main():
    user_data_dir = get_user_data_dir()
    activated_key_path = os.path.join(user_data_dir, "activated_key.txt")

    # Проверка наличия активированного ключа
    if os.path.exists(activated_key_path):
        with open(activated_key_path, "r") as file:
            activation_key = file.read().strip()

        if check_activation_key(activation_key, db):
            return  # Завершаем функцию, так как ключ активации уже найден
        else:
            print("[BlumDev] Активированный ключ неверный или устройство изменилось.")

    # Если активированный ключ отсутствует или неверный, запрашиваем у пользователя ввод нового ключа
    print("[BlumDev] Введите ключ активации:")
    activation_key = input()
    while not activate_license(activation_key, db):
        print("[BlumDev] Неверный ключ активации. Попробуйте еще раз:")
        activation_key = input()

    # После успешной активации сохраняем ключ в файл
    save_activation_key(activation_key, "activated_key.txt")

    print("[BlumDev] Ключ успешно активирован и сохранен.")

if __name__ == "__main__":
    main()

if check_for_updates():
    print("[BlumDev] Проверка завершена.")

collect_ice = ask_collect_ice()
autogame = ask_autogame()

mouse = Controller()
time.sleep(0.5)

def click(xs, ys):
    mouse.position = (xs, ys + random.randint(1, 3))
    mouse.press(Button.left)
    mouse.release(Button.left)

def choose_window_gui():
    root = tk.Tk()
    root.withdraw()

    windows = gw.getAllTitles()
    if not windows:
        return None

    choice = simpledialog.askstring("[BlumDev] Выбор окна Telegram", "Введите номер окна:\n" + "\n".join(
        f"{i}: {window}" for i, window in enumerate(windows)))

    if choice is None or not choice.isdigit():
        return None

    choice = int(choice)
    if 0 <= choice < len(windows):
        return windows[choice]
    else:
        return None

def check_white_color(scrnb, window_rectb, autogame_enabled):
    widthb, heightb = scrnb.size
    for xb in range(0, widthb, 20):
        yb = heightb - heightb / 7
        rb, gb, bb = scrnb.getpixel((xb, yb))
        if (rb, gb, bb) == (255, 255, 255):
            if autogame_enabled:
                screen_xb = window_rectb[0] + xb
                screen_yb = window_rectb[1] + yb
                pyautogui.click(x=screen_xb, y=screen_yb)  # Используем pyautogui для клика
                print('Начинаю новую игру')
                time.sleep(0.001)
            return True
    return False

def check_blue_color(scrnb, window_rectb):
    widthb, heightb = scrnb.size
    for xb in range(0, widthb, 20):
        for yb in range(0, heightb, 20):
            rb, gb, bb = scrnb.getpixel((xb, yb))
            if (rb, gb, bb) == (100, 184, 255):
                screen_xb = window_rectb[0] + xb
                screen_yb = window_rectb[1] + yb
                pyautogui.click(x=screen_xb, y=screen_yb)  # Используем pyautogui для клика
                print('Собираю льдинку')
                time.sleep(0.001)
                return True
    return False

window_name = "TelegramDesktop"
check = gw.getWindowsWithTitle(window_name)

if not check:
    print(f"\nОкно {window_name} не найдено. Пожалуйста, выберите другое окно.")
    window_name = choose_window_gui()

if not window_name or not gw.getWindowsWithTitle(window_name):
    print("\nНе удалось найти указанное окно. Запустите Telegram, после чего перезапустите софт.")
else:
    print(f"\nОкно {window_name} найдено\nНажмите 's' для старта/паузы.")

telegram_window = gw.getWindowsWithTitle(window_name)[0]
paused = True
last_check_time = time.time()
last_blue_check_time = time.time()
last_pause_time = time.time()

while True:
    try:
        if keyboard.is_pressed('s') and time.time() - last_pause_time > 0.1:
            paused = not paused
            last_pause_time = time.time()
            if paused:
                print('[BlumDev] Пауза')
            else:
                print('[BlumDev] Работаю')
            time.sleep(0.2)
    except:
        continue

    if paused:
        continue

    window_rect = (
        telegram_window.left, telegram_window.top, telegram_window.width, telegram_window.height
    )

    if telegram_window != []:
        try:
            telegram_window.activate()
        except:
            telegram_window.minimize()
            telegram_window.restore()

    scrn = pyautogui.screenshot(region=(window_rect[0], window_rect[1], window_rect[2], window_rect[3]))

    width, height = scrn.size
    pixel_found = False

    for x in range(0, width, 20):
        for y in range(130, height, 20):
            r, g, b = scrn.getpixel((x, y))
            if (b in range(0, 125)) and (r in range(102, 220)) and (g in range(200, 255)):
                screen_x = window_rect[0] + x + 3
                screen_y = window_rect[1] + y + 5
                click(screen_x, screen_y)
                time.sleep(0.002)
                pixel_found = True
                break

    current_time = time.time()
    if current_time - last_check_time >= 10:
        if check_white_color(scrn, window_rect, autogame):
            last_check_time = current_time

    next_check_time = random.uniform(1.5, 2.50)

    if current_time - last_pause_time >= next_check_time:
        pause_time = random.uniform(0.60, 1.10)
        time.sleep(pause_time)
        last_pause_time = current_time

    if collect_ice and current_time - last_blue_check_time >= 0.1:
        if check_blue_color(scrn, window_rect):
            last_blue_check_time = current_time
