#!/usr/bin/env python3
"""Allège les images du site pour rester sous la limite de 1 Go de GitHub Pages.

Usage :
    python3 optimize_images.py              convertit les nouveaux PNG lourds en WebP
    python3 optimize_images.py --dry-run    montre ce qui serait fait, sans rien modifier
    python3 optimize_images.py --max 150    traite au plus 150 images (à relancer pour la suite)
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

def png_candidates() -> list[Path]:
    """PNG éligibles : assez lourds, au nom unique, sans WebP homonyme à côté."""
    if not SCAN_DIR.exists():
        return []

    all_png = [p for p in CONTENT.rglob("*") if p.suffix.lower() == ".png" and p.is_file()]
    counts: dict[str, int] = {}
    for p in all_png:
        counts[norm(p.name)] = counts.get(norm(p.name), 0) + 1

    result = []
    for p in SCAN_DIR.rglob("*"):
        if p.suffix.lower() != ".png" or not p.is_file():
            continue
        if p.stat().st_size < MIN_BYTES:
            continue
        if counts[norm(p.name)] > 1:
            print(f"  ! ignoré (nom présent plusieurs fois, liens ambigus) : {p}")
            continue
        if p.with_suffix(".webp").exists():
            print(f"  ! ignoré (un .webp du même nom existe déjà) : {p}")
            continue
        result.append(p)
    return sorted(result)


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


def optimize(dry_run: bool = False, limit: int | None = None) -> None:
    try:
        import PIL  # noqa: F401
    except ImportError:
        print("⚠ Pillow n'est pas installé : conversion des images ignorée (pip install pillow).")
        return

    # Restes d'une exécution interrompue : fichiers temporaires jamais finalisés.
    for leftover in CONTENT.rglob("*.webp.part"):
        leftover.unlink()

    candidates = png_candidates()
    if not candidates:
        print("✓ Images : rien à convertir")
        return

    total_before = sum(p.stat().st_size for p in candidates)
    print(f"→ {len(candidates)} PNG à convertir ({human(total_before)})")

    if dry_run:
        for p in candidates[:15]:
            print(f"   {human(p.stat().st_size):>9}  {p}")
        if len(candidates) > 15:
            print(f"   … et {len(candidates) - 15} autres")
        print("(simulation : rien n'a été modifié)")
        return

    batch = candidates[:limit] if limit else candidates

    # 1. Création des WebP temporaires.
    done: list[tuple[Path, Path]] = []
    saved = 0
    for index, src in enumerate(batch, 1):
        before = src.stat().st_size
        try:
            part = convert_one(src)
        except Exception as error:  # image illisible : on la laisse telle quelle
            print(f"  ! échec ({error}) : {src}")
            continue
        if part is None:
            print(f"  ! pas de gain, conservé en PNG : {src}")
            continue
        done.append((src, part))
        saved += before - part.stat().st_size
        if index % 50 == 0:
            print(f"   {index}/{len(batch)}…", flush=True)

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

    for src, error in undeleted:
        print(f"  ! PNG non supprimé ({error}) : {src}")

    remaining = len(candidates) - len(batch)
    print(f"✓ Images : {len(done)} converties en WebP, {human(saved)} économisés, "
          f"{links} note(s) mise(s) à jour")
    if remaining > 0:
        print(f"  Il reste {remaining} image(s) : relance la commande pour continuer.")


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


def report() -> None:
    total, per_folder = published_size()
    margin = LIMIT_BYTES - total
    status = "OK" if total < WARN_BYTES else ("ATTENTION" if total < LIMIT_BYTES else "TROP LOURD")
    print(f"Site publié (estimation) : {human(total)} sur {human(LIMIT_BYTES)}  [{status}]")
    print(f"Marge restante           : {human(max(margin, 0))}\n")

    print("Dossiers les plus lourds :")
    for key, size in sorted(per_folder.items(), key=lambda kv: -kv[1])[:10]:
        print(f"  {human(size):>9}  {key}")

    print("\nFichiers les plus lourds :")
    files = [p for p in CONTENT.rglob("*") if p.is_file() and p.relative_to(CONTENT).parts[0] not in IGNORED_TOP]
    for p in sorted(files, key=lambda p: -p.stat().st_size)[:8]:
        print(f"  {human(p.stat().st_size):>9}  {p}")

    unused = unused_images()
    unused_total = sum(p.stat().st_size for p in unused)
    print(f"\nImages jamais citées dans une note ni dans le code : {len(unused)} ({human(unused_total)})")
    for p in unused[:10]:
        print(f"  {human(p.stat().st_size):>9}  {p}")
    if len(unused) > 10:
        print(f"  … et {len(unused) - 10} autres")
    print("(rien n'est supprimé automatiquement : vérifie avant de retirer un fichier)")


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
    optimize(dry_run="--dry-run" in argv, limit=limit)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
