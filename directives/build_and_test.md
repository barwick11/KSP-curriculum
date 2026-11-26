# Directive: Build, deploy, and test the mod

**Goal:** turn a code change into a verified result in the dev install of KSP, with as little output in context as possible.

**Inputs:** a code or GameData change in the repo. `.env` with `KSP_DEV_DIR` (see `.env.example`).

**Tools:** `execution/build.py`, `execution/ksp_log.py`, `execution/setup_dev_install.py`.

## Steps

1. **Dev install present?** Only if a script reports a missing install: `python execution/setup_dev_install.py --check`. If MISSING, run it without `--check` (about 4.7 GB, run in the background). Never write to the Steam install.
2. **Build and deploy:** `python execution/build.py`.
   - `BUILD FAILED`: fix the listed errors, re-run once per batch of fixes (not after each fix).
   - `DEPLOY FAILED`: KSP is running and holds the DLL. Ask the user to close KSP, then re-run.
   - Treat new warnings as work to do, not noise.
3. **Run in game.** The user launches KSP, or you run `python execution/build.py --launch` when the user asked you to start it. Then tell the user exactly what to do in game to exercise the change (scene, craft, action), and wait for them to say they are done.
4. **Read the log:** `python execution/ksp_log.py`. Never open `KSP.log` directly; it is several MB. Use `--grep "<pattern>"` for extra lines, `--all-exceptions` when something fails with no tagged line.
   - `assembly NOT seen`: the DLL did not load. Check the deploy folder and `--grep AssemblyLoader`.
   - Any exception whose trace names `KSPCurriculum`: fix the root cause, back to step 2.
5. **Report:** what changed, the build result line, the log SUMMARY line, and what the user saw in game.

## Edge cases and learnings

- KSP rewrites `KSP.log` on every launch, so the log always reflects the last run only.
- While KSP runs, `KSP.log` is buffered and can stop well short of the main menu (2026-11-26: our main-menu line was missing from it but present in Unity's `Player.log`). `ksp_log.py` reads whichever is newer, and prints `LOG: <name>`. `Player.log` (`%USERPROFILE%\AppData\LocalLow\Squad\Kerbal Space Program\`) is shared with the Steam install, so it is only valid if the last KSP run was the dev install.
- KSP loads every DLL under `GameData/`. Deploy replaces only `GameData/SpacecraftCurriculum/`.
- `python -` (a script on stdin) hangs this Windows shell for 120 s; a hook blocks it. Write a script file instead.
