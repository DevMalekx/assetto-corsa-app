# Galaxy Skydomes - Assetto Corsa App
# Core skydome engine + UI
# Stage 1: file-based sky replacement (honest: AC Python API has no runtime sky texture swap)

import ac
import os
import json
import shutil

APP_NAME = "Galaxy Skydomes"
APP_VERSION = "1.0.0"
APP_DIR = os.path.dirname(os.path.abspath(__file__))

# Paths
AC_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
# apps/python/GalaxySkydomes -> apps/python -> apps -> root? Actually apps/python/X, root is 3 up from X? apps/python/X -> apps/python -> apps -> root (3 up from file dir? file dir is X, ..=python, ..=apps, ..=root) yes
CONTENT_SKY = os.path.join(AC_ROOT, "content", "sky")
USER_CFG_DIR = os.path.join(AC_ROOT, "apps", "python", "GalaxySkydomes", "config")
CONFIG_FILE = os.path.join(USER_CFG_DIR, "settings.json")
LIBRARY_FILE = os.path.join(USER_CFG_DIR, "library.json")
BACKUP_SKY = os.path.join(USER_CFG_DIR, "sky_default_backup")

DEFAULT_SETTINGS = {
    "active_sky": None,
    "brightness": 1.0,
    "rotation": 0.0,
    "performance_mode": False,
    "auto_load": True,
    "favorites": []
}

state = {
    "settings": None,
    "library": None,
    "active_label": None,
}

def load_json(path, default):
    try:
        with open(path, "r") as f:
            return json.load(f)
    except Exception:
        return default

def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def init_config():
    os.makedirs(USER_CFG_DIR, exist_ok=True)
    s = load_json(CONFIG_FILE, None)
    if s is None:
        s = dict(DEFAULT_SETTINGS)
        save_json(CONFIG_FILE, s)
    state["settings"] = s
    state["library"] = load_json(LIBRARY_FILE, {"skydomes": []})

def backup_default_sky():
    # Backup original sky.dds / cubemap files once
    if os.path.exists(BACKUP_SKY):
        return
    if os.path.isdir(CONTENT_SKY):
        os.makedirs(BACKUP_SKY, exist_ok=True)
        for fn in os.listdir(CONTENT_SKY):
            src = os.path.join(CONTENT_SKY, fn)
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(BACKUP_SKY, fn))

def restore_default():
    if not os.path.isdir(BACKUP_SKY):
        return False
    for fn in os.listdir(BACKUP_SKY):
        src = os.path.join(BACKUP_SKY, fn)
        dst = os.path.join(CONTENT_SKY, fn)
        if os.path.isfile(src):
            shutil.copy2(src, dst)
    state["settings"]["active_sky"] = None
    save_json(CONFIG_FILE, state["settings"])
    return True

def apply_skydome(sky_id):
    # Find entry
    entry = None
    for s in state["library"].get("skydomes", []):
        if s.get("id") == sky_id:
            entry = s
            break
    if entry is None:
        ac.log("GalaxySkydomes: unknown sky id " + str(sky_id))
        return False
    src_dir = entry.get("path")
    if src_dir and not os.path.isabs(src_dir):
        src_dir = os.path.join(APP_DIR, src_dir)
    if not src_dir or not os.path.isdir(src_dir):
        ac.log("GalaxySkydomes: missing sky files " + str(src_dir))
        return False
    backup_default_sky()
    os.makedirs(CONTENT_SKY, exist_ok=True)
    # Copy sky texture files into content/sky
    for fn in os.listdir(src_dir):
        src = os.path.join(src_dir, fn)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(CONTENT_SKY, fn))
    state["settings"]["active_sky"] = sky_id
    save_json(CONFIG_FILE, state["settings"])
    state["active_label"] = entry.get("name", sky_id)
    return True

def list_skydomes(query=None, favorites_only=False):
    out = []
    favs = set(state["settings"].get("favorites", []))
    for s in state["library"].get("skydomes", []):
        if favorites_only and s.get("id") not in favs:
            continue
        if query:
            q = query.lower()
            hay = (s.get("name","") + " " + s.get("description","") + " " + " ".join(s.get("tags",[]))).lower()
            if q not in hay:
                continue
        out.append(s)
    return out

def toggle_favorite(sky_id):
    favs = state["settings"].setdefault("favorites", [])
    if sky_id in favs:
        favs.remove(sky_id)
    else:
        favs.append(sky_id)
    save_json(CONFIG_FILE, state["settings"])
    return sky_id in favs

def set_setting(key, value):
    state["settings"][key] = value
    save_json(CONFIG_FILE, state["settings"])

# AC app callbacks
LOG_FILE = os.path.join(APP_DIR, "galaxy_skydomes.log")

def _log(msg):
    try:
        with open(LOG_FILE, "a") as f:
            f.write(str(msg) + "\n")
    except Exception:
        pass
    try:
        ac.log("GalaxySkydomes: " + str(msg))
    except Exception:
        pass

def acMain(ac_version):
    try:
        _log("acMain start, ac_version=" + str(ac_version))
        init_config()
        if state["settings"].get("auto_load") and state["settings"].get("active_sky"):
            try:
                apply_skydome(state["settings"]["active_sky"])
            except Exception as e:
                _log("auto apply failed: " + repr(e))
        app_window = ac.newApp(APP_NAME)
        ac.setTitle(app_window, APP_NAME)
        y = 30
        ac.addLabel(app_window, "Active: " + (state["active_label"] or "Default"))
        for s in state["library"].get("skydomes", [])[:8]:
            try:
                btn = ac.addButton(app_window, s.get("name", s.get("id")))
                ac.setPosition(btn, 10, y)
                ac.setSize(btn, 200, 24)
                def make_cb(sid):
                    def cb(x):
                        try:
                            ok = apply_skydome(sid)
                            _log("apply " + sid + " -> " + str(ok))
                        except Exception as e:
                            _log("apply exception: " + repr(e))
                    return cb
                ac.addOnClickedListener(btn, make_cb(s.get("id")))
                y += 28
            except Exception as e:
                _log("button init failed: " + repr(e))
        try:
            rb = ac.addButton(app_window, "Restore Default")
            ac.setPosition(rb, 10, y + 6)
            ac.setSize(rb, 200, 24)
            def restore_cb(x):
                try:
                    restore_default()
                    _log("restored default")
                except Exception as e:
                    _log("restore exception: " + repr(e))
            ac.addOnClickedListener(rb, restore_cb)
        except Exception as e:
            _log("restore button init failed: " + repr(e))
        _log("acMain ok")
        return APP_NAME
    except Exception as e:
        _log("acMain CRASH: " + repr(e))
        try:
            return APP_NAME
        except Exception:
            return "Galaxy Skydomes"

def acUpdate(deltaT):
    pass

def acShutdown():
    try:
        if state.get("settings") is not None:
            save_json(CONFIG_FILE, state["settings"])
    except Exception as e:
        _log("shutdown save failed: " + repr(e))
