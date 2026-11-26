# KSP Curriculum Mod: Project Instructions

This file supplements the global `~/.claude/CLAUDE.md`. Follow the global 3-layer architecture: directives (`directives/`), orchestration (you), execution (`execution/`, stdlib-only Python). Before doing a task by hand, check `directives/` and `execution/` for one that covers it.

## What this is
An educational Kerbal Space Program mod for high-school students: an 8-session classroom curriculum on spacecraft design and orbital mechanics, about 45 minutes of usable time per session. The curriculum is in `notes/session-outline.md` (canonical: sessions 1–6 core, 7–8 open-ended). It must be structured, progressive, fun, and physically accurate. The course theme, in the instructor's wording, is "the universe follows God's rules exactly"; keep that wording and theme in the mod's text, never a neutral rewording. Spacecraft over aircraft. The agreed class format and design are in `notes/course-plan.md`.

## Decisions (2026-11-26)
- **Target:** KSP 1.12.5 (build 03190), stock, **no DLC**, on both the dev machine and classroom machines. Use only stock parts and stock APIs.
- **Game mode:** Sandbox. Session-based unlocking is done by **hiding parts** not allowed in the current session, not with a tech tree or career.
- **Framework:** .NET Framework 4.7.2 (`net472`), C# 9. KSP runs on Mono/Unity 2019.4: avoid features that need newer runtime support.
- **Dev install:** builds deploy to a copy of KSP at `KSP_DEV_DIR` (`E:\KSP-Dev`). The Steam install is the read-only source for that copy; never write to it.
- **Names:** assembly `KSPCurriculumMod`, namespace `KSPCurriculum`, GameData folder `SpacecraftCurriculum`, log tag `[KSPCurriculum]`.
- **Workflow:** lean. No subagent waves, budget hooks, or check-in skill unless a recurring need appears.

## Required features
Session-based progression with clear objectives; contextual popups that explain a concept and give next steps; per-session part visibility in the VAB; milestone detection (suborbital, stable LKO, circularization, Δv usage, Mun transfer attempts); progress that persists between launches; minimal hard dependencies (a light QoL mod such as a Δv readout is acceptable).

## Code rules
- Keep these modules separate, one folder each under `src/KSPCurriculumMod/` as they are created: `Curriculum/` (session definitions, progression, state), `UI/`, `Parts/` (part filtering), `Milestones/` (vessel-state detection).
- Prefer stock APIs: `ScenarioModule` for persistent state, `PopupDialog` for UI, `AvailablePart` / `PartLoader` for part lists, `FlightGlobals`, `Orbit`, `vessel.situation` for vessel state.
- Defensive, readable C# with meaningful comments. A teacher or advanced student must be able to maintain it. Avoid over-engineering; reliability and clarity for classroom use come first.
- Watch the usual KSP pitfalls: staging, part-loading order, ConfigNode serialization, UI scaling.
- Log through `Log.Info/Warn/Error` so `ksp_log.py` can find the lines.
- Iterate on existing code rather than rewriting it. After writing code, review it for bugs, edge cases, performance, and educational fit.

## Layout
- `src/KSPCurriculumMod/`: the C# project (`KSPCurriculumMod.csproj`, references the KSP DLLs in `$(KSPDir)\KSP_x64_Data\Managed`, which is never copied).
- `GameData/SpacecraftCurriculum/`: the mod as installed. Configs and assets are committed. `Plugins/*.dll` is build output and gitignored.
- `notes/`: curriculum notes written by the instructor.
- `directives/`: SOPs. `build_and_test.md` covers the build, deploy, in-game test, and log loop.
- `execution/`: scripts. `ksp_paths.py` holds the shared paths (read from `.env`).
- `.tmp/`: intermediates (for example `.tmp/build.log`). Never committed.

## Commands
- `python execution/build.py [--no-deploy] [--debug] [--launch]`: build, then deploy to the dev install. Prints only errors, warnings, and a result line; the full log goes to `.tmp/build.log`. Exit 2 means KSP is running.
- `python execution/ksp_log.py [--grep P] [--all-exceptions] [--max N] [--ksp-log]`: our tagged lines and our exceptions from the newest log (Unity's live `Player.log`, or the dev `KSP.log`, which is buffered while KSP runs), plus a SUMMARY line. Never read either log whole.
- `python execution/setup_dev_install.py [--check]`: create or check the dev copy of KSP.

## Working style
- For a complex task, start with a short plan, then work in small, testable steps.
- When fixing a bug, state the root cause briefly, then the fix.
- When several approaches exist, compare the trade-offs briefly and recommend one.
- Explanations for students must be high-school appropriate and accurate.

## Gotchas
- KSP must be closed before a deploy (it locks the DLL).
- `python -` (a script on stdin) hangs this Windows shell; a PreToolUse hook blocks it.
- Git Bash: write `/e/...` paths or quote `"E:\\..."`.
