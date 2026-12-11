#!/usr/bin/env python3
"""Allège les images du site pour rester sous la limite de 1 Go de GitHub Pages.

Usage :
    python3 optimize_images.py              convertit les nouveaux PNG lourds en WebP
    python3 optimize_images.py --dry-run    montre ce qui serait fait, sans rien modifier
    python3 optimize_images.py --max 150    traite au plus 150 images (à relancer pour la suite)
    python3 optimize_images.py --i          détaille les images ignorées et pourquoi
    python3 optimize_images.py --poids      rapport de poids (taille, marge, dossiers lourds,
                                            images inutilisées)
    python3 optimize_images.py --site public  mesure le site construit (utilisé par le workflow)

Ce qui est converti :
    - uniquement les PNG de content/Notes plus lourds que MIN_BYTES ;
    - en WebP (qualité WEBP_QUALITY, largeur maximale MAX_WIDTH) ;
    - puis les liens des notes (![[x.png]], ![](x.png), <img src="x.png">) sont réécrits
      en .webp et le PNG est supprimé (il reste récupérable dans l'historique git).

Le script est idempotent : relancé, il ne refait rien sur ce qui est déjà converti.
"""

import os
import re
import sys
import unicodedata
from pathlib import Path

CONTENT = Path("./content")
SCAN_DIR = CONTENT / "Notes"          # seules les images des retex sont converties
MIN_BYTES = 200_000                   # en dessous, le gain est négligeable
MAX_WIDTH = 1800
WEBP_QUALITY = 90
LIMIT_BYTES = 1_000_000_000           # limite de GitHub Pages
WARN_BYTES = 800_000_000              # avertissement avant la limite

# Dossiers que Quartz ne publie pas (voir ignorePatterns dans quartz.config.ts)
IGNORED_TOP = {"journal", "private", "templates", ".obsidian", "Readme"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}
CODE_FILES = ["quartz/static", "quartz/components", "quartz/styles", "quartz.config.ts", "quartz.layout.ts"]


# --------------------------------------------------------------------------- affichage

# Couleurs seulement dans un vrai terminal (pas dans GitHub Actions, ni si NO_COLOR est défini).
USE_COLOR = sys.stdout.isatty() and "NO_COLOR" not in os.environ


def style(text: str, *codes: str) -> str:
    return f"\033[{';'.join(codes)}m{text}\033[0m" if USE_COLOR and codes else text


def title(text: str) -> None:
    print()
    print(style(text, "1", "36"))


def ok(text: str) -> None:
    print(f"  {style('✓', '32')} {text}")


def warn(text: str) -> None:
    print(f"  {style('!', '33')} {style(text, '33')}")


def info(text: str) -> None:
    print(f"  {style('›', '36')} {text}")


def dim(text: str) -> str:
    return style(text, "2")


def strong(text) -> str:
    return style(str(text), "1")



def norm(text: str) -> str:
    """Clé de comparaison : accents normalisés, insensible à la casse."""
    return unicodedata.normalize("NFC", text).lower()


def human(n: float) -> str:
    for unit in ("o", "Ko", "Mo", "Go"):
        if n < 1000 or unit == "Go":
            return f"{n:.0f} {unit}" if unit == "o" else f"{n:.1f} {unit}"
        n /= 1000
    return f"{n:.1f} Go"


def md_files() -> list[Path]:
    return [p for p in CONTENT.rglob("*.md") if p.is_file()]


# --------------------------------------------------------------------------- conversion

REASON_DUPLICATE = "nom présent plusieurs fois (liens ambigus)"
REASON_WEBP_EXISTS = "un .webp du même nom existe déjà"
REASON_NO_GAIN = "pas de gain en WebP, conservé en PNG"
REASON_FAILED = "image illisible"


def png_candidates() -> tuple[list[Path], list[tuple[Path, str]]]:
    """PNG éligibles (assez lourds, au nom unique, sans WebP homonyme) et PNG ignorés avec la raison."""
    if not SCAN_DIR.exists():
        return [], []

    all_png = [p for p in CONTENT.rglob("*") if p.suffix.lower() == ".png" and p.is_file()]
    counts: dict[str, int] = {}
    for p in all_png:
        counts[norm(p.name)] = counts.get(norm(p.name), 0) + 1

    result: list[Path] = []
    skipped: list[tuple[Path, str]] = []
    for p in SCAN_DIR.rglob("*"):
        if p.suffix.lower() != ".png" or not p.is_file():
            continue
        if p.stat().st_size < MIN_BYTES:
            continue
        if counts[norm(p.name)] > 1:
            skipped.append((p, REASON_DUPLICATE))
            continue
        if p.with_suffix(".webp").exists():
            skipped.append((p, REASON_WEBP_EXISTS))
            continue
        result.append(p)
    return sorted(result), sorted(skipped)


def print_skipped(skipped: list[tuple[Path, str]], verbose: bool) -> None:
    """Résumé des images ignorées ; le détail et les raisons avec --i."""
    if not skipped:
        return
    if not verbose:
        print(f"  {dim('○')} {dim(f'{len(skipped)} image(s) ignorée(s)')}  {dim('· --i pour le détail')}")
        return
    reasons: dict[str, list[Path]] = {}
    for path, reason in skipped:
        reasons.setdefault(reason, []).append(path)
    print(f"  {style('○', '33')} {strong(f'{len(skipped)} image(s) ignorée(s)')}")
    for reason, paths in reasons.items():
        print(f"    {style(reason, '33')} {dim(f'({len(paths)})')}")
        for path in paths:
            try:
                shown = path.relative_to(SCAN_DIR)
            except ValueError:
                shown = path
            print(f"      {dim(str(shown))}")


def convert_one(src: Path) -> Path | None:
    """Crée le WebP (en .webp.part) à côté du PNG. Retourne son chemin, ou None si pas de gain."""
    from PIL import Image

    dst = src.with_name(src.stem + ".webp.part")
    with Image.open(src) as im:
        has_alpha = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
        im = im.convert("RGBA" if has_alpha else "RGB")
        if im.width > MAX_WIDTH:
            height = round(im.height * MAX_WIDTH / im.width)
            im = im.resize((MAX_WIDTH, height), Image.LANCZOS)
        im.save(dst, format="WEBP", quality=WEBP_QUALITY, method=4)

    if dst.stat().st_size >= src.stat().st_size * 0.9:
        dst.unlink()
        return None
    return dst


LINK_PATTERNS = [
    # ![[cible.png]] / [[cible.png|300]] / ![[dossier/cible.png#ancre]]
    re.compile(r"(\[\[)([^\]|#]+?\.png)([|#\]])", re.IGNORECASE),
    # ![alt](cible.png) / ![alt](cible.png "titre")
    re.compile(r"(\]\()([^)\s]+?\.png)([\s)])", re.IGNORECASE),
    # <img src="cible.png">
    re.compile(r"""(src=["'])([^"']+?\.png)(["'])""", re.IGNORECASE),
]


def rewrite_links(converted: set[str]) -> int:
    """Remplace .png par .webp dans les notes pour les images converties."""
    changed_files = 0

    def make_sub(match: re.Match) -> str:
        target = match.group(2)
        filename = norm(target.replace("%20", " ").rsplit("/", 1)[-1])
        if filename in converted:
            target = target[:-3] + ("webp" if target[-3:].islower() else "WEBP")
        return f"{match.group(1)}{target}{match.group(3)}"

    for path in md_files():
        text = path.read_text(encoding="utf-8")
        new_text = text
        for pattern in LINK_PATTERNS:
            new_text = pattern.sub(make_sub, new_text)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            changed_files += 1
    return changed_files


def optimize(dry_run: bool = False, limit: int | None = None, verbose: bool = False) -> None:
    title("Images")
    try:
        import PIL  # noqa: F401
    except ImportError:
        warn("Pillow n'est pas installé : conversion des images ignorée")
        print(f"    {dim('Installation : .venv/bin/pip install pillow')}")
        return

    # Restes d'une exécution interrompue : fichiers temporaires jamais finalisés.
    for leftover in CONTENT.rglob("*.webp.part"):
        leftover.unlink()

    candidates, skipped = png_candidates()
    if not candidates:
        ok("Rien à convertir")
        print_skipped(skipped, verbose)
        return

    total_before = sum(p.stat().st_size for p in candidates)
    info(f"{strong(len(candidates))} PNG à convertir ({human(total_before)})")

    if dry_run:
        for p in candidates[:15]:
            print(f"    {dim(f'{human(p.stat().st_size):>9}  {p}')}")
        if len(candidates) > 15:
            print(f"    {dim(f'… et {len(candidates) - 15} autres')}")
        print_skipped(skipped, verbose)
        print("  " + dim("(simulation : rien n'a été modifié)"))
        return

    batch = candidates[:limit] if limit else candidates

    # 1. Création des WebP temporaires.
    done: list[tuple[Path, Path]] = []
    saved = 0
    for index, src in enumerate(batch, 1):
        before = src.stat().st_size
        try:
            part = convert_one(src)
        except Exception:  # image illisible : on la laisse telle quelle
            skipped.append((src, REASON_FAILED))
            continue
        if part is None:
            skipped.append((src, REASON_NO_GAIN))
            continue
        done.append((src, part))
        saved += before - part.stat().st_size
        if index % 50 == 0:
            print(f"    {dim(f'{index}/{len(batch)}…')}", flush=True)

    # 2. Finalisation : renommage, réécriture des liens, puis suppression des PNG.
    for src, part in done:
        part.replace(src.with_suffix(".webp"))
    links = rewrite_links({norm(src.name) for src, _ in done})
    undeleted = []
    for src, _ in done:
        try:
            src.unlink()
        except OSError as error:
            undeleted.append((src, error))

    ok(f"{strong(len(done))} converties en WebP · {strong(human(saved))} économisés · "
       f"{strong(links)} note(s) mise(s) à jour")
    for src, error in undeleted:
        warn(f"PNG non supprimé ({error}) : {src}")
    print_skipped(skipped, verbose)

    remaining = len(candidates) - len(batch)
    if remaining > 0:
        info(f"Il reste {remaining} image(s) : relance la commande pour continuer.")


# --------------------------------------------------------------------------- rapport de poids

def published_size() -> tuple[int, dict[str, int]]:
    """Poids approximatif du site publié (content hors dossiers ignorés + quartz/static)."""
    total = 0
    per_folder: dict[str, int] = {}
    for p in CONTENT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(CONTENT)
        if rel.parts[0] in IGNORED_TOP or any(part.startswith(".") for part in rel.parts):
            continue
        size = p.stat().st_size
        total += size
        key = "/".join(rel.parts[:2]) if len(rel.parts) > 2 else rel.parts[0]
        per_folder[key] = per_folder.get(key, 0) + size
    static = Path("./quartz/static")
    if static.exists():
        for p in static.rglob("*"):
            if p.is_file():
                total += p.stat().st_size
    return total, per_folder


def unused_images() -> list[Path]:
    """Images de content/ dont le nom n'apparaît dans aucune note ni dans le code."""
    haystack = []
    for p in md_files():
        haystack.append(unicodedata.normalize("NFC", p.read_text(encoding="utf-8")).lower())
    for entry in CODE_FILES:
        path = Path(entry)
        files = [path] if path.is_file() else (list(path.rglob("*")) if path.exists() else [])
        for f in files:
            if f.is_file() and f.suffix.lower() in {".js", ".ts", ".tsx", ".scss", ".json", ".css"}:
                try:
                    haystack.append(unicodedata.normalize("NFC", f.read_text(encoding="utf-8")).lower())
                except UnicodeDecodeError:
                    pass
    blob = "\n".join(haystack)
    blob_plain = blob.replace("%20", " ")

    unused = []
    for p in CONTENT.rglob("*"):
        if p.suffix.lower() not in IMAGE_EXTS or not p.is_file():
            continue
        rel = p.relative_to(CONTENT)
        if rel.parts[0] in IGNORED_TOP:
            continue
        name = norm(p.name)
        if name not in blob_plain:
            unused.append(p)
    return sorted(unused, key=lambda p: -p.stat().st_size)


def meter(ratio: float, width: int, color: str, thin: bool = False) -> str:
    """Jauge : pleine (█░) pour le total, fine (━─) pour les listes."""
    filled = max(0, min(width, round(ratio * width)))
    full, empty = ("━", "─") if thin else ("█", "░")
    return style(full * filled, color) + dim(empty * (width - filled))


def report() -> None:
    total, per_folder = published_size()
    margin = LIMIT_BYTES - total
    if total < WARN_BYTES:
        color, label = "32", "OK"
    elif total < LIMIT_BYTES:
        color, label = "33", "ATTENTION"
    else:
        color, label = "31", "TROP LOURD"

    title("Poids du site publié")
    percent = f"{total / LIMIT_BYTES * 100:.0f} %"
    print(f"  {meter(total / LIMIT_BYTES, 30, color)}  {style(percent, '1', color)}")
    print(f"  {strong(human(total))} sur {human(LIMIT_BYTES)}  ·  marge {strong(human(max(margin, 0)))}"
          f"  ·  {style(label, '1', color)}")
    print(f"  {dim('(estimation sur les fichiers ; le site construit peut varier de quelques dizaines de Mo)')}")

    title("Dossiers les plus lourds")
    folders = sorted(per_folder.items(), key=lambda kv: -kv[1])[:10]
    biggest = folders[0][1] if folders else 1
    for key, size in folders:
        print(f"  {human(size):>9}  {meter(size / biggest, 16, '36', thin=True)}  {key}")

    title("Fichiers les plus lourds")
    files = [p for p in CONTENT.rglob("*") if p.is_file() and p.relative_to(CONTENT).parts[0] not in IGNORED_TOP]
    for p in sorted(files, key=lambda p: -p.stat().st_size)[:8]:
        print(f"  {human(p.stat().st_size):>9}  {dim(str(p.relative_to(CONTENT)))}")

    unused = unused_images()
    unused_total = sum(p.stat().st_size for p in unused)
    title("Images jamais citées dans une note ni dans le code")
    print(f"  {strong(len(unused))} fichier(s) · {strong(human(unused_total))}")
    for p in unused[:10]:
        print(f"  {human(p.stat().st_size):>9}  {dim(str(p.relative_to(CONTENT)))}")
    if len(unused) > 10:
        print(f"  {dim(f'… et {len(unused) - 10} autres')}")
    print("  " + dim("Rien n'est supprimé automatiquement : vérifie avant de retirer un fichier."))
    print()


def check_built_site(path: str) -> int:
    """Pour le workflow : mesure le dossier construit et signale les dépassements."""
    root = Path(path)
    total = sum(p.stat().st_size for p in root.rglob("*") if p.is_file())
    print(f"Taille du site construit : {human(total)} (limite {human(LIMIT_BYTES)})")
    if total >= LIMIT_BYTES:
        print(f"::error::Site trop lourd pour GitHub Pages : {human(total)} > {human(LIMIT_BYTES)}. "
              "Lance 'python3 optimize_images.py --poids' en local pour voir quoi alléger.")
        return 1
    if total >= WARN_BYTES:
        print(f"::warning::Le site approche la limite de GitHub Pages : {human(total)} sur {human(LIMIT_BYTES)}.")
    return 0


def main(argv: list[str]) -> int:
    if "--site" in argv:
        return check_built_site(argv[argv.index("--site") + 1])
    if "--poids" in argv:
        report()
        return 0
    limit = int(argv[argv.index("--max") + 1]) if "--max" in argv else None
    optimize(dry_run="--dry-run" in argv, limit=limit, verbose="--i" in argv)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
