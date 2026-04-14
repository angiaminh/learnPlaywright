import json
import os

CONFIG_FILE = "config.json"


def load_config():
    if not os.path.exists(CONFIG_FILE):
        return {
            "username": "",
            "password": "",
            "donvi": "",
            "threads": "",
            "scale": ""
        }

    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return {
                "username": data.get("username", ""),
                "password": data.get("password", ""),
                "donvi": data.get("donvi", ""),
                "threads": data.get("threads", ""),
                "scale": data.get("scale", "")
            }
    except:
        return {
            "username": "",
            "password": "",
            "donvi": "",
            "threads": "",
            "scale": ""
        }

def save_config(username, password, donvi, threads, scale):
    data = {
        "username": username,
        "password": password,
        "donvi": donvi,
        "threads": threads,
        "scale": scale
    }

    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)