import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

import optimize_images

# python3 generate_activity.py --poids        : rapport de poids du site (taille, marge, images inutilisées)
# python3 generate_activity.py --sans-images  : génère l'activité sans convertir les images
# python3 generate_activity.py --i            : détaille les images ignorées et pourquoi
if "--poids" in sys.argv:
    optimize_images.report()
    sys.exit(0)

JOURNAL_PATH = Path("./content/journal")
PROFILS_PATH = Path("./content/Profil")
BADGES_PATH = Path("./content/Badges")
OUTPUT = Path("./quartz/static/activity.json")

# Fichier committé listant les périodes de CTF (début/fin) utilisées par la
# heatmap pour afficher un losange sur les jours concernés.
CTF_PERIODS_PATH = Path("./ctf_periods.json")


def load_ctf_periods() -> list[dict]:
    if not CTF_PERIODS_PATH.exists():
        return []

    with CTF_PERIODS_PATH.open(encoding="utf-8") as f:
        periods = json.load(f)

    valid = []
    for period in periods:
        start, end = period.get("start"), period.get("end")
        if not start or not end or not re.match(r"\d{4}-\d{2}-\d{2}$", start) or not re.match(r"\d{4}-\d{2}-\d{2}$", end):
            optimize_images.warn(f"Période CTF ignorée (dates invalides ou TODO) : {period.get('name', '?')}")
            continue
        valid.append({"name": period.get("name", ""), "start": start, "end": end})

    return valid

IMAGE_EXTS = {".jpg", ".jpeg", ".png"}

data = {}
totaux = Counter({"resolve": 0, "retex": 0, "autre": 0})


def classify_activity(activity: str) -> str:
    a = activity.strip().lower()
    if a.startswith("resolve"):
        return "resolve"
    if a.startswith("retex"):
        return "retex"
    return "autre"


def count_images(directory: Path, recursive: bool = False) -> int:
    if not directory.exists() or not directory.is_dir():
        return 0

    iterator = directory.rglob("*") if recursive else directory.iterdir()
    return sum(
        1
        for path in iterator
        if path.is_file() and path.suffix.lower() in IMAGE_EXTS
    )


# Les notes quotidiennes sont rangées par année (journal/2026/2026-02-13.md, ...).
# rglob lit aussi les éventuels fichiers laissés à la racine du dossier.
for file_path in sorted(JOURNAL_PATH.rglob("*.md")):
    if file_path.suffix.lower() != ".md":
        continue

    date = file_path.stem
    if not re.match(r"\d{4}-\d{2}-\d{2}$", date):
        continue

    content = file_path.read_text(encoding="utf-8")

    match = re.search(r"## Activités\n(.*?)(?=\n##|\Z)", content, re.DOTALL)
    if not match:
        continue

    activites = re.findall(r"^- (.+)$", match.group(1), re.MULTILINE)
    if not activites:
        continue

    stats = Counter({"resolve": 0, "retex": 0, "autre": 0})
    for activite in activites:
        cat = classify_activity(activite)
        stats[cat] += 1
        totaux[cat] += 1

    data[date] = {
        "count": len(activites),
        "activités": activites,
        "stats": {
            "resolve": stats["resolve"],
            "retex": stats["retex"],
            "autre": stats["autre"],
        },
    }

profil_count = count_images(PROFILS_PATH)
badge_count = count_images(BADGES_PATH)

data["__totaux__"] = {
    "resolve": totaux["resolve"],
    "retex": totaux["retex"],
    "autre": totaux["autre"],
}

data["__assets__"] = {
    "profils": profil_count,
    "badges": badge_count,
}

ctf_periods = load_ctf_periods()
data["__ctf_periods__"] = ctf_periods

# Photo de l'état précédent (avant d'écraser le fichier) pour afficher ce qui a changé.
previous = None
previous_time = None
if OUTPUT.exists():
    try:
        previous = json.loads(OUTPUT.read_text(encoding="utf-8"))
        previous_time = OUTPUT.stat().st_mtime
    except (json.JSONDecodeError, OSError):
        previous = None

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with OUTPUT.open("w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)


def day_keys(d: dict) -> list[str]:
    return [k for k in d if not k.startswith("__")]


def delta(new: int, old) -> str:
    """Variation colorée : +N en vert, -N en rouge, ±0 en gris, tiret s'il n'y a pas d'état précédent."""
    st = optimize_images.style
    if old is None:
        return st("—", "2")
    diff = new - old
    if diff > 0:
        return st(f"+{diff}", "1", "32")
    if diff < 0:
        return st(str(diff), "1", "31")
    return st("±0", "2")


old_totals = (previous or {}).get("__totaux__", {})
old_assets = (previous or {}).get("__assets__", {})
rows = [
    ("Jours actifs", len(day_keys(data)), len(day_keys(previous)) if previous else None),
    ("Resolve", totaux["resolve"], old_totals.get("resolve") if previous else None),
    ("RETEX", totaux["retex"], old_totals.get("retex") if previous else None),
    ("Autre", totaux["autre"], old_totals.get("autre") if previous else None),
    ("Profils", profil_count, old_assets.get("profils") if previous else None),
    ("Badges", badge_count, old_assets.get("badges") if previous else None),
    ("Périodes de CTF", len(ctf_periods), len((previous or {}).get("__ctf_periods__", [])) if previous else None),
]

optimize_images.title("Activité")
if previous_time:
    since = time.strftime("%d/%m à %H:%M", time.localtime(previous_time))
    print(f"  {optimize_images.dim('Comparé au lancement précédent (' + since + ')')}")
else:
    print(f"  {optimize_images.dim('Premier lancement : pas de comparaison possible')}")
print()
label_width = max(len(label) for label, _, _ in rows)
for label, new, old in rows:
    print(f"  {label:<{label_width}}  {optimize_images.strong(f'{new:>6}')}  {delta(new, old)}")

# Détail jour par jour de ce qui a changé (nouvelles activités ou notes modifiées).
if previous:
    st = optimize_images.style
    changes = []
    for date in sorted(day_keys(data), reverse=True):
        new_stats = data[date]["stats"]
        old_stats = previous.get(date, {}).get("stats", {"resolve": 0, "retex": 0, "autre": 0})
        diffs = {k: new_stats[k] - old_stats.get(k, 0) for k in ("resolve", "retex", "autre")}
        if any(diffs.values()):
            changes.append((date, diffs))
    removed = [d for d in day_keys(previous) if d not in data]

    if not changes and not removed:
        print(f"\n  {optimize_images.dim('Aucun changement depuis le lancement précédent')}")
    else:
        optimize_images.title("Nouveautés")
        colors = {"resolve": ("Resolve", "38;5;180"), "retex": ("RETEX", "38;5;208"), "autre": ("Autre", "2")}
        for date, diffs in changes[:8]:
            parts = []
            for key, value in diffs.items():
                if value:
                    name, code = colors[key]
                    sign = f"+{value}" if value > 0 else str(value)
                    parts.append(st(f"{sign} {name}", code))
            print(f"  {optimize_images.dim(date)}  {'  '.join(parts)}")
        if len(changes) > 8:
            print(f"  {optimize_images.dim('… et ' + str(len(changes) - 8) + ' autre(s) jour(s)')}")
        for date in sorted(removed, reverse=True)[:5]:
            print(f"  {optimize_images.dim(date)}  {st('journal supprimé', '31')}")

# Convertit en WebP les nouveaux PNG lourds des retex (voir optimize_images.py).
# Affiché après l'activité : c'est elle qu'on regarde en premier.
if "--sans-images" not in sys.argv:
    optimize_images.optimize(verbose="--i" in sys.argv)
print()
