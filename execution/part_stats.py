"""Print stock part stats straight from KSP's part configs (the dev install).

Used to choose session part lists and to check numbers quoted in lessons (TWR, Δv),
so no figure comes from memory. Reads GameData/Squad/Parts/**.cfg and resolves
#autoLOC titles from the English localization dictionary. Prints only a table.

Usage:
    python execution/part_stats.py mk1pod_v2 liquidEngine3_v2 ...   # by internal part name
    python execution/part_stats.py --search "Fuel Tank"              # by title substring
Columns: internal name, title, dry/wet mass (t), engines' max thrust (kN) and Isp at
sea level / vacuum (s), and fuel units.
"""
import re
import sys
from pathlib import Path

from ksp_paths import KSP_DEV_DIR

SQUAD = KSP_DEV_DIR / "GameData" / "Squad"
# Resource densities in t/unit, from Squad/Resources/ResourcesGeneric.cfg (stock 1.12.5).
DENSITY = {"LiquidFuel": 0.005, "Oxidizer": 0.005, "SolidFuel": 0.0075, "MonoPropellant": 0.004}
KV = re.compile(r"^\s*([A-Za-z_][\w.]*)\s*=\s*(.*?)\s*(//.*)?$")


def load_loc() -> dict:
    """Map #autoLOC_xxx -> English text."""
    loc = {}
    f = SQUAD / "Localization" / "dictionary.cfg"
    if f.exists():
        for line in f.read_text(encoding="utf-8-sig", errors="replace").splitlines():
            m = re.match(r"^\s*(#autoLOC_\w+)\s*=\s*(.*)$", line)
            if m:
                loc[m.group(1)] = m.group(2).strip()
    return loc


def parse_parts(path: Path):
    """Yield one dict per PART node in a cfg file (simple brace-depth parser)."""
    stack, part, block = [], None, None
    pending = None
    for raw in path.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        line = raw.split("//")[0].strip()
        if not line:
            continue
        if line == "{":
            stack.append(pending or "")
            if stack == ["PART"]:
                part = {"engines": [], "res": {}}
            block = {} if part is not None else None
            if part is not None and len(stack) >= 2:
                part.setdefault("_blocks", []).append((list(stack), block))
            pending = None
            continue
        if line == "}":
            if stack == ["PART"] and part is not None:
                yield finish(part)
                part = None
            if stack:
                stack.pop()
            continue
        if part is None:
            pending = line if not KV.match(line) else None
            continue
        m = KV.match(line)
        if m:
            key, val = m.group(1), m.group(2)
            if len(stack) == 1:
                part.setdefault(key, val)
            elif part.get("_blocks"):
                part["_blocks"][-1][1].setdefault(key, []).append(val)
        else:
            pending = line


def finish(part: dict) -> dict:
    for path, blk in part.pop("_blocks", []):
        kind = path[-1]
        if kind == "MODULE" and any(v.startswith("ModuleEngines") for v in blk.get("name", [])):
            part["engines"].append({"thrust": float(blk.get("maxThrust", ["0"])[0])})
        elif kind == "atmosphereCurve" and part["engines"]:
            keys = {}
            for k in blk.get("key", []):
                bits = k.split()
                keys[float(bits[0])] = float(bits[1])
            part["engines"][-1]["isp_vac"] = keys.get(0.0)
            part["engines"][-1]["isp_sl"] = keys.get(1.0)
        elif kind == "RESOURCE":
            name = blk.get("name", [""])[0]
            amt = float(blk.get("maxAmount", blk.get("amount", ["0"]))[0])
            part["res"][name] = amt
    return part


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 1
    search = args[1].lower() if args[0] == "--search" and len(args) > 1 else None
    wanted = None if search else {a.replace("_", ".") for a in args}
    loc = load_loc()
    rows = []
    for cfg in (SQUAD / "Parts").rglob("*.cfg"):
        for p in parse_parts(cfg):
            name = p.get("name", "")
            title = loc.get(p.get("title", ""), p.get("title", ""))
            if wanted is not None and name.replace("_", ".") not in wanted:
                continue
            if search and search not in title.lower():
                continue
            dry = float(p.get("mass", "0"))
            fuel_t = sum(DENSITY.get(r, 0) * a for r, a in p["res"].items())
            eng = p["engines"][0] if p["engines"] else {}
            fuel = ", ".join(f"{r} {a:g}" for r, a in p["res"].items() if r in DENSITY)
            rows.append((name, title, dry, dry + fuel_t, eng.get("thrust"),
                         eng.get("isp_sl"), eng.get("isp_vac"), fuel))
    print(f"{'name':24} {'title':34} {'dry t':>6} {'wet t':>6} {'kN':>6} {'IspSL':>6} {'IspV':>6}  fuel")
    for r in sorted(rows, key=lambda r: r[1]):
        kn = f"{r[4]:g}" if r[4] is not None else "-"
        sl = f"{r[5]:g}" if r[5] else "-"
        vac = f"{r[6]:g}" if r[6] else "-"
        print(f"{r[0][:24]:24} {r[1][:34]:34} {r[2]:6.3g} {r[3]:6.3g} {kn:>6} {sl:>6} {vac:>6}  {r[7]}")
    if wanted is not None:
        found = {r[0].replace("_", ".") for r in rows}
        for miss in sorted(wanted - found):
            print(f"NOT FOUND: {miss}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
