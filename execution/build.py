"""Build the mod and deploy it to the dev install. Prints only what matters.

Steps:
  1. `dotnet build` the csproj against KSP_DEV_DIR's DLLs (Release by default).
  2. Copy the built DLL into the repo's GameData/<mod>/Plugins/ (gitignored).
  3. Mirror the repo's GameData/<mod>/ into KSP_DEV_DIR/GameData/<mod>/ (that one folder only).

Output is filtered to errors, warnings and a one-line result, so build logs never flood context.
The full build log is kept in .tmp/build.log.

Usage:
    python execution/build.py              # build + deploy
    python execution/build.py --no-deploy  # build only
    python execution/build.py --debug      # Debug configuration
    python execution/build.py --launch     # build + deploy, then start KSP from the dev install
Exit code: 0 OK, 1 build failed, 2 deploy failed (usually KSP is running and holds the DLL).
"""
import re
import shutil
import subprocess
import sys

from ksp_paths import ASSEMBLY, CSPROJ, KSP_DEV_DIR, MOD_FOLDER, REPO_GAMEDATA, ROOT

DIAG = re.compile(r":\s+(error|warning)\s+[A-Z]+\d+:")


def build(config: str) -> bool:
    cmd = ["dotnet", "build", str(CSPROJ), "-c", config, "-nologo", "-v", "minimal",
           f"-p:KSPDir={KSP_DEV_DIR}"]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = proc.stdout + proc.stderr
    log = ROOT / ".tmp" / "build.log"
    log.parent.mkdir(exist_ok=True)
    log.write_text(out, encoding="utf-8")
    # Each diagnostic is printed twice by MSBuild (inline and in the summary); dedupe.
    diags = list(dict.fromkeys(line.strip() for line in out.splitlines() if DIAG.search(line)))
    errors = [d for d in diags if ": error " in d]
    warnings = [d for d in diags if ": warning " in d]
    for d in errors + warnings[:20]:
        print(d.replace(str(ROOT) + "\\", ""))
    if len(warnings) > 20:
        print(f"... {len(warnings) - 20} more warnings in .tmp/build.log")
    ok = proc.returncode == 0
    print(f"BUILD {'OK' if ok else 'FAILED'}: {len(errors)} errors, {len(warnings)} warnings ({config})")
    if not ok and not errors:
        print("\n".join(out.splitlines()[-15:]))   # e.g. restore or SDK failure
    return ok


def deploy(config: str) -> bool:
    dll = CSPROJ.parent / "bin" / config / f"{ASSEMBLY}.dll"
    plugins = REPO_GAMEDATA / "Plugins"
    plugins.mkdir(parents=True, exist_ok=True)
    target = KSP_DEV_DIR / "GameData" / MOD_FOLDER
    try:
        shutil.copy2(dll, plugins / dll.name)
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(REPO_GAMEDATA, target, ignore=shutil.ignore_patterns(".gitkeep"))
    except OSError as exc:
        print(f"DEPLOY FAILED: {exc}\nIs KSP running? Close it and re-run.")
        return False
    print(f"DEPLOYED: {target}")
    return True


def main() -> int:
    config = "Debug" if "--debug" in sys.argv else "Release"
    if not build(config):
        return 1
    if "--no-deploy" in sys.argv:
        return 0
    if not deploy(config):
        return 2
    if "--launch" in sys.argv:
        subprocess.Popen([str(KSP_DEV_DIR / "KSP_x64.exe")], cwd=str(KSP_DEV_DIR))
        print("LAUNCHED: KSP (dev install). Check the log with: python execution/ksp_log.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
