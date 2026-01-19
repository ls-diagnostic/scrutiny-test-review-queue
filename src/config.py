"""Configuration management."""

import os

def get_config(key, default=None):
    return os.environ.get(key, default)

def load_config():
    return {
        "debug": get_config("DEBUG", "false") == "true",
        "port": int(get_config("PORT", "8080")),
    }
