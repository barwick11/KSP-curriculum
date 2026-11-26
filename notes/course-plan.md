# Course Plan

Working design document for the classroom course. Decisions are agreed with the instructor; anything marked **DRAFT** or **OPEN** is still under discussion. The session topic list is in `session-outline.md`.

## Class format (agreed 2026-11-26)

- **Session 0 (setup, before the course):** pairs install KSP and the mod at home with a one-page guide (the teacher helps anyone stuck). The main menu then shows "Curriculum mod ready". Pairs show the teacher, so broken or slow laptops are found before Session 1.
- 8 sessions, one every two weeks, over about 3 months: **6 core + 2 open-ended**. The open-ended days also absorb missed days (the instructor's original intent), so core content must fit in 6 sessions and the two open days must not be required.
- **Absences:** a pair that misses a session must be able to catch up later (in an open day or at home) without redoing earlier work. Prepared starting points and unlock codes that open every session up to the current one support this.
- 45 minutes per session:

| Time | Block | What the mod does |
|---|---|---|
| 0–15 | Intro and discussion (teacher) | Nothing. Students launch KSP at minute 0 so it loads during the talk. |
| 15–25 | Guided | Recap popup (last session's key idea and controls), session start, one core objective with step-by-step prompts, milestone check. |
| 25–45 | Free learning and questions | "Objective complete", then optional challenges (harder, or with the pair's own design). |

  The instructor may lengthen the hands-on time later; the guided objective must still fit in about 10 minutes.
- Two students per computer, the same pair on the same machine for the whole course. The mod does not prompt or enforce role swaps.
- Two weeks between sessions means students forget controls: every session opens with a short recap. A printed controls card is recommended.

## Design principles (agreed)

- **One core objective per session**, achievable by a pair in about 10 minutes. Extra content goes into optional challenges for the free block.
- **Building rockets is part of the fun.** Many sessions (not necessarily all) include building in the VAB. Keep build tasks quick by limiting the visible parts to the session's set.
- **Prepared starting points** for sessions where re-doing earlier work would eat the guided block (for example, starting in orbit for maneuvers or a Mun trip), so a pair that struggled last time is not left behind.
- **Everyone works on the same session in class.** The teacher controls which session is open. Students cannot be prevented from playing at home, but the mod should stop them from opening sessions ahead of the class.

## Machines and installation (agreed)

- **Student-owned laptops**, one per pair, kept at home and brought to class. Files persist between sessions. Every student has a KSP license.
- **Any OS** (Windows, macOS, Linux), no ARM Windows machines. Note: every Mac since late 2020 is Apple Silicon (ARM). KSP 1.12.5 runs on those under Rosetta 2, and our mod is a plain .NET DLL, so it needs no per-OS build.
- Code consequences: no OS-specific paths (use KSP's own path helpers), file names must match case exactly (Linux and some Macs are case-sensitive), stock UI only.
- Testing: only Windows is available on the dev machine. Before the course, test the install guide and Session 1 on at least one Mac.
- Ideal: the instructor installs the mod, students only launch KSP. A student-run install script would help for home machines, but home environments vary; keep the install a plain "copy one folder into GameData" so a simple guide works everywhere.

## Session pattern (DRAFT, to discuss session by session)

Starting proposal for where building fits. **B** means the pair builds in the VAB; **S** means a supplied craft or prepared start.

| # | Topic (from outline) | Mode | Why |
|---|---|---|---|
| 1 | Rockets, TWR, staging, reaching space | B | First build with a small part set; reaching 70 km is forgiving. |
| 2 | Orbit | S (B as challenge) | A first orbit takes several tries; a rocket known to reach orbit keeps it to 10 minutes. |
| 3 | Delta-v and the rocket equation | B | Calculate on paper in the intro, build to a Δv target, compare with KSP's readout. |
| 4 | Orbital maneuvers | S | Start already in orbit, so all the time goes into maneuvers. |
| 5 | Scale and speed | S or B | OPEN: depends on the in-game activity. |
| 6 | Escape velocity, the Sun problem | B | Design a craft that can leave Kerbin's sphere of influence. |
| 7–8 | Mun / Minmus, open challenges | B from a prepared orbit | A Mun trip takes 20–40 minutes of play; start in low Kerbin orbit and split across both sessions. |

## Instructor's original topic list (2026-11, for scoping)

Not comprehensive, and some has changed; the session outline was drafted from it.
- Orbital dynamics: apoapsis and periapsis
- Delta-v and the rocket equation
- Orbit is really fast (orbital velocities vs everyday velocities)
- KSP's universe is very small (compare what Real Solar System requires)
- Why not dump nuclear waste into the Sun? (it is very hard to slow down that much)
- The universe follows God's rules exactly
- The universe is really, really big

Gaps between this list and `session-outline.md`, resolved 2026-11-26:
- **Wording and theme:** the mod's text uses the instructor's wording and theme, "the universe follows God's rules exactly", not a neutral rewording.
- **"The universe is really big"** is a thread through the whole course, not a single session (see below).

## Recurring thread: perspective moments (agreed)

Students feel the scale of things by seeing the view change as they go further. At set milestones the mod prompts the pair to zoom out and look, for example "Scroll out. What happened to the VAB?"
- Session 1: a little rocket on the pad next to the VAB.
- Orbit: the VAB is gone, even zoomed in, and Kerbin fills the screen. Zoom out: that hard-won orbit barely skims the surface.
- The Mun: look how far away it is ("whoa").
- Kerbin around the Sun: the Mun that was so far away is now a dot that blends into Kerbin.
- It keeps going in that theme beyond the Sun's view (map view, other planets, and in the intro block the real solar system and beyond).

Each prompt is short and asks a question rather than explaining. The teacher picks up the discussion.

## Open questions

- Can a Mac be borrowed for testing before Session 1?
- Laptop performance: slow laptops argue for small craft and few parts. Unknown until the first class; Session 1 should double as a check that every laptop runs KSP and the mod.
- How the teacher opens a session. Proposal: the teacher announces a short unlock code in class; entering it in the mod opens that session (codes are not stored in plain text in the mod's files). It works offline and on home machines, and stops casual skipping ahead, though not a determined student editing files.
- Session-by-session content review (the current outline was drafted by an agent from early notes and is not yet agreed).
