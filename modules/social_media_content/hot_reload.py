"""
Safe Hot Reload Engine
Reloads ONLY project modules
"""

import importlib
import os

from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler


PROJECT_ROOT = os.getcwd()


class ReloadHandler(FileSystemEventHandler):

    def __init__(self, modules):
        self.modules = modules

    def on_modified(self, event):

        if not event.src_path.endswith(".py"):
            return

        print(f"\n🔄 File changed: {event.src_path}")

        for module in self.modules:

            try:

                path = getattr(module, "__file__", "")

                if not path:
                    continue

                # Only reload project modules
                if PROJECT_ROOT not in path:
                    continue

                importlib.reload(module)

                print(f"Reloaded: {module.__name__}")

            except Exception as e:

                print(f"Reload failed: {module.__name__} -> {e}")


def start_hot_reload(modules):

    handler = ReloadHandler(modules)

    observer = Observer()

    observer.schedule(handler, PROJECT_ROOT, recursive=True)

    observer.start()

    print("🔥 Hot Reload Active")

    return observer