"""Centralized environment configuration."""
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")

def _as_bool(value: str, default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "y", "on"}

BASE_URL = os.getenv("BASE_URL", "https://demo.guru99.com/V4/")
BROWSER = os.getenv("BROWSER", "chrome").strip().lower()
LOGIN_PAGE_TITLE = os.getenv("LOGIN_PAGE_TITLE", "Guru99 Bank Home Page")
HOME_PAGE_TITLE = os.getenv("HOME_PAGE_TITLE", "Guru99 Bank Manager HomePage")
EXPLICIT_WAIT = int(os.getenv("EXPLICIT_WAIT", "15"))
IMPLICIT_WAIT = int(os.getenv("IMPLICIT_WAIT", "0"))
HEADLESS = _as_bool(os.getenv("HEADLESS"), False)
SCREENSHOT_ON_FAILURE = _as_bool(os.getenv("SCREENSHOT_ON_FAILURE"), True)

if BROWSER not in {"chrome", "edge"}:
    raise ValueError("BROWSER must be either 'chrome' or 'edge'.")
