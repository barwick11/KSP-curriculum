"""Create the dev copy of KSP (KSP_DEV_DIR) from the Steam install (KSP_STEAM_DIR).

Why a copy: Steam updates or "verify files" can wipe mods, and the user's own saves stay
untouched. The Steam install is only read, never written.

Skipped: personal saves (only the stock `scenarios` and `training` folders are copied),
Steam cloud/cache files, screenshots, and the old KSP.log.

Usage:
    python execution/setup_dev_install.py            # refuses if the dev copy exists
    python execution/setup_dev_install.py --check    # report whether the dev copy looks valid
"""
import shutil
import sys

from ksp_paths import KSP_DEV_DIR, KSP_STEAM_DIR

KEEP_SAVES = {"scenarios", "training"}
SKIP_TOP = {"SteamCache", "Screenshots", "KSP.log", "steam_appid.txt"}


def ignore(dirpath, names):
    """shutil.copytree ignore hook: drop personal saves and Steam/log noise."""
    skip = set()
    rel = str(dirpath).replace("\\", "/").rstrip("/")
    top = str(KSP_STEAM_DIR).replace("\\", "/").rstrip("/")
    if rel == top:
        skip |= {n for n in names if n in SKIP_TOP}
    if rel == top + "/saves":
        skip |= {n for n in names if n not in KEEP_SAVES}
    return skip


def check() -> int:
    exe = KSP_DEV_DIR / "KSP_x64.exe"
    dll = KSP_DEV_DIR / "KSP_x64_Data" / "Managed" / "Assembly-CSharp.dll"
    ok = exe.exists() and dll.exists()
    print(f"{'OK' if ok else 'MISSING'}: dev install at {KSP_DEV_DIR}")
    return 0 if ok else 1


def main() -> int:
    if "--check" in sys.argv:
        return check()
    if not (KSP_STEAM_DIR / "KSP_x64.exe").exists():
        print(f"ERROR: no KSP_x64.exe in KSP_STEAM_DIR={KSP_STEAM_DIR}")
        return 1
    if KSP_DEV_DIR.exists():
        print(f"ERROR: {KSP_DEV_DIR} already exists. Delete it by hand to re-create it.")
        return 1
    print(f"Copying {KSP_STEAM_DIR} -> {KSP_DEV_DIR} (about 4.7 GB)...", flush=True)
    shutil.copytree(KSP_STEAM_DIR, KSP_DEV_DIR, ignore=ignore)
    (KSP_DEV_DIR / "saves").mkdir(exist_ok=True)
    return check()


if __name__ == "__main__":
    sys.exit(main())
