"""Pull this mod's lines and any exceptions out of the latest KSP log.

Reads whichever is newer: the dev install's KSP.log, or Unity's Player.log (live while KSP
runs; KSP.log is buffered). `--ksp-log` forces KSP.log. Both are rewritten on every launch
and run to several MB, so never read them whole.
This prints:
  - every line tagged [KSPCurriculum] (see src/KSPCurriculumMod/Log.cs)
  - exceptions, with a few lines of stack trace, when the trace mentions our assembly
    (or every exception with --all-exceptions)
  - a one-line summary: whether the mod loaded, counts of our errors and exceptions

Usage:
    python execution/ksp_log.py                  # our lines + our exceptions (max 80 lines)
    python execution/ksp_log.py --all-exceptions
    python execution/ksp_log.py --grep "PartLoader"   # extra case-insensitive pattern
    python execution/ksp_log.py --max 200
"""
import os
import re
import sys
from pathlib import Path

from ksp_paths import ASSEMBLY, KSP_DEV_DIR

TAG = "[KSPCurriculum]"
EXC = re.compile(r"(Exception|NullReference|MissingMethod|TypeLoad|ReflectionTypeLoad)", re.I)


def arg_value(name: str, default=None):
    if name in sys.argv:
        i = sys.argv.index(name)
        if i + 1 < len(sys.argv):
            return sys.argv[i + 1]
    return default


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    # KSP.log is buffered and lags while KSP runs; Unity's Player.log is written live.
    # Player.log is shared by every KSP install on this machine, so it is used only when
    # it is newer than the dev install's KSP.log (i.e. the most recent run).
    ksp_log = KSP_DEV_DIR / "KSP.log"
    player_log = Path(os.environ.get("USERPROFILE", "~")).expanduser() / \
        "AppData/LocalLow/Squad/Kerbal Space Program/Player.log"
    candidates = [p for p in (ksp_log, player_log) if p.exists()]
    if "--ksp-log" in sys.argv:
        candidates = [p for p in candidates if p == ksp_log]
    if not candidates:
        print(f"NO LOG: {ksp_log} (KSP has not been run from the dev install yet)")
        return 1
    log = max(candidates, key=lambda p: p.stat().st_mtime)
    print(f"LOG: {log.name}")
    lines = log.read_text(encoding="utf-8", errors="replace").splitlines()
    max_lines = int(arg_value("--max", 80))
    extra = arg_value("--grep")
    extra_re = re.compile(extra, re.I) if extra else None
    all_exc = "--all-exceptions" in sys.argv

    out, ours, exc_count, err_count = [], 0, 0, 0
    loaded = any(f"{ASSEMBLY}" in l and "AssemblyLoader" in l for l in lines) or \
        any(f"{ASSEMBLY}.dll" in l for l in lines)
    for i, line in enumerate(lines):
        if TAG in line:
            ours += 1
            if "[ERR" in line or "[EXC" in line:
                err_count += 1
            out.append(line)
        elif extra_re and extra_re.search(line):
            out.append(line)
        elif EXC.search(line):
            trace = lines[i:i + 8]
            if all_exc or any(ASSEMBLY in t or "KSPCurriculum" in t for t in trace):
                exc_count += 1
                out.append("---- " + line)
                out.extend("     " + t for t in trace[1:])

    for line in out[:max_lines]:
        print(line)
    if len(out) > max_lines:
        print(f"... {len(out) - max_lines} more lines (use --max)")
    print(f"SUMMARY: assembly {'seen' if loaded else 'NOT seen'} in log; "
          f"{ours} tagged lines, {err_count} tagged errors, {exc_count} exceptions")
    return 0


if __name__ == "__main__":
    sys.exit(main())
