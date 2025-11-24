from settings import SAVE_FILE, default_save_data
import json
import os

SAVE = None

SAVE_FILE = os.path.join(os.path.dirname(__file__), "save.json")

def load_save():
    global SAVE
    print("Попытка загрузить сохранение из", SAVE_FILE)
    if not os.path.exists(SAVE_FILE):
        print("Файл сохранения не найден — создаём дефолт")
        SAVE = default_save_data()
        print("SAVE:", SAVE)
        return SAVE
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except Exception as e:
        print("Ошибка при чтении файла:", e)
        data = default_save_data()
    base = default_save_data()
    for k, v in base.items():
        if k not in data:
            data[k] = v
    SAVE = data
    print("Сохранение загружено:", SAVE)
    return SAVE


def save_save():
    global SAVE
    if SAVE is None:
        return
    try:
        with open(SAVE_FILE, "w", encoding="utf-8") as f:
            json.dump(SAVE, f, ensure_ascii=False, indent=2)
    except Exception:
        pass
