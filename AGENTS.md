# AGENTS.md — Project Context

KSP Curriculum Mod is an educational Kerbal Space Program (KSP) mod for high-school students. The goal of the project is structured lesson progression through spacecraft design and orbital mechanics, delivered across an 8-session classroom curriculum (see `notes/session-outline.md`).

Code should be clean, modular, stock-friendly, and easy to maintain by a teacher or advanced student: separate curriculum logic from UI, part filtering, and milestone detection; use meaningful comments; prefer stock KSP APIs (`ScenarioModule`, `PopupDialog`, `FlightGlobals`/`Orbit`) with minimal hard dependencies.
