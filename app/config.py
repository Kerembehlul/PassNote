import os
from appdirs import AppDirs


APP_NAME = "PassNote"
APP_AUTHOR = "Personal"


def get_app_dirs() -> AppDirs:
    return AppDirs(APP_NAME, APP_AUTHOR)


def ensure_data_dir() -> str:
    dirs = get_app_dirs()
    data_dir = dirs.user_data_dir
    os.makedirs(data_dir, exist_ok=True)
    return data_dir


def get_db_path() -> str:
    data_dir = ensure_data_dir()
    return os.path.join(data_dir, "store.db")
