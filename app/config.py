import json
import os
import shutil
import sys
from pathlib import Path

APP_NAME = "ADB Assistant"
VERSION = "0.1.0"

# Detectar si se ejecuta dentro de un bundle de PyInstaller
if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parents[1]


BUNDLED_TOOL_NAMES = ("adb.exe", "fastboot.exe", "AdbWinApi.dll", "AdbWinUsbApi.dll")


def _tools_cache_dir():
    # carpeta persistente para extraer binarios empaquetados
    if sys.platform == "win32":
        local = os.environ.get("LOCALAPPDATA")
        if local:
            return Path(local) / "ADB_Assistant" / "tools"
    return BASE_DIR / "tools"


def _extract_bundled_tools():
    """Extrae adb/fastboot empaquetados a una carpeta persistente y devuelve su ruta."""
    tools_dir = _tools_cache_dir()
    meipass = getattr(sys, "_MEIPASS", None)
    if not meipass:
        return tools_dir
    if all((tools_dir / n).is_file() for n in BUNDLED_TOOL_NAMES):
        return tools_dir
    tools_dir.mkdir(parents=True, exist_ok=True)
    src = Path(meipass)
    for n in BUNDLED_TOOL_NAMES:
        s = src / n
        if s.is_file():
            try:
                shutil.copy2(str(s), str(tools_dir / n))
            except Exception:
                pass
    return tools_dir


def _find_tool(name):
    # prioridad 1: directamente al lado del ejecutable
    direct = BASE_DIR / name
    if direct.is_file():
        return direct
    # prioridad 2: dentro de Minimal ADB and Fastboot/
    nested = BASE_DIR / "Minimal ADB and Fastboot" / name
    if nested.is_file():
        return nested
    # prioridad 3: binarios empaquetados dentro del .exe (modo frozen)
    if getattr(sys, "frozen", False):
        tools_dir = _extract_bundled_tools()
        bundled = tools_dir / name
        if bundled.is_file():
            return bundled
    return direct


def default_config():
    return {
        "adb_path": str(_find_tool("adb.exe")),
        "fastboot_path": str(_find_tool("fastboot.exe")),
        "poll_interval_ms": 5000,
        "auto_refresh": True,
    }


CONFIG_FILE = BASE_DIR / "adb_assistant_config.json"


def load_config():
    cfg = default_config()
    if CONFIG_FILE.exists():
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict):
                cfg.update(data)
        except Exception:
            pass
    return cfg


def save_config(cfg):
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(cfg, f, indent=2, ensure_ascii=False)
    except Exception:
        pass
