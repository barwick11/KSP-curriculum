"""Shared paths for the execution scripts.

Machine-specific locations come from `.env` at the project root (see `.env.example`).
Defaults match the original development machine. Stdlib only.

    KSP_STEAM_DIR  the Steam KSP install (read-only source for the dev copy)
    KSP_DEV_DIR    the dev copy that builds are deployed to and tested in
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MOD_FOLDER = "SpacecraftCurriculum"          # folder name under GameData/
ASSEMBLY = "KSPCurriculumMod"                # project / DLL name
CSPROJ = ROOT / "src" / ASSEMBLY / f"{ASSEMBLY}.csproj"
REPO_GAMEDATA = ROOT / "GameData" / MOD_FOLDER

_DEFAULTS = {
    "KSP_STEAM_DIR": r"E:\SteamLibrary\steamapps\common\Kerbal Space Program",
    "KSP_DEV_DIR": r"E:\KSP-Dev",
}


def _load_env() -> dict:
    """Read KEY=VALUE lines from .env (no quotes handling beyond stripping)."""
    values = dict(_DEFAULTS)
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                key, _, val = line.partition("=")
                values[key.strip()] = val.strip().strip('"')
    for key in _DEFAULTS:                     # real environment wins
        if os.environ.get(key):
            values[key] = os.environ[key]
    return values


_ENV = _load_env()
KSP_STEAM_DIR = Path(_ENV["KSP_STEAM_DIR"])
KSP_DEV_DIR = Path(_ENV["KSP_DEV_DIR"])
