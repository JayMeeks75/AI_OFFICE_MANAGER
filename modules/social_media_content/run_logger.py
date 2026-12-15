import os
import json
import datetime


def create_manifest(folder, mode):

    manifest = {
        "mode": mode,
        "timestamp": datetime.datetime.now().isoformat(),
        "inputs": {},
        "stats": {},
        "errors": []
    }

    path = os.path.join(folder, "run_info.json")

    with open(path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=4)

    return path


def update_manifest(folder, section, key, value):

    path = os.path.join(folder, "run_info.json")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    if section not in data:
        data[section] = {}

    data[section][key] = value

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def log_error(folder, error):

    path = os.path.join(folder, "run_info.json")

    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    data["errors"].append(str(error))

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)