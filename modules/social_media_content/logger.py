import os
import datetime


def log(folder, message):

    path = os.path.join(folder, "logs.txt")

    timestamp = datetime.datetime.now().strftime("%H:%M:%S")

    with open(path, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")