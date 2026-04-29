"""Génère des affiches stylisées pour les films existants et les attache au champ `affiche`."""
import os
import io
import django
from PIL import Image, ImageDraw, ImageFont
from django.core.files.base import ContentFile

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestion_films.settings")
django.setup()

from films.models import Film  # noqa: E402

PALETTES = [
    ((24, 24, 60), (90, 24, 154)),
    ((30, 60, 90), (10, 30, 50)),
    ((120, 30, 30), (40, 10, 10)),
    ((20, 80, 60), (10, 30, 30)),
    ((90, 60, 20), (40, 20, 5)),
    ((50, 20, 80), (15, 5, 30)),
    ((30, 90, 120), (10, 30, 50)),
    ((100, 40, 80), (40, 15, 30)),
]

WIDTH, HEIGHT = 600, 900


def gradient(top, bottom):
    img = Image.new("RGB", (WIDTH, HEIGHT), top)
    draw = ImageDraw.Draw(img)
    for y in range(HEIGHT):
        ratio = y / HEIGHT
        r = int(top[0] * (1 - ratio) + bottom[0] * ratio)
        g = int(top[1] * (1 - ratio) + bottom[1] * ratio)
        b = int(top[2] * (1 - ratio) + bottom[2] * ratio)
        draw.line([(0, y), (WIDTH, y)], fill=(r, g, b))
    return img


def load_font(size):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    ]
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def wrap_text(text, font, draw, max_width):
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def make_poster(film, palette):
    img = gradient(*palette)
    draw = ImageDraw.Draw(img)

    draw.rectangle([(30, 30), (WIDTH - 30, HEIGHT - 30)], outline=(255, 255, 255, 80), width=3)

    icon_font = load_font(120)
    draw.text((WIDTH // 2, 200), "🎬", font=icon_font, fill=(255, 255, 255), anchor="mm")

    title_font = load_font(54)
    lines = wrap_text(film.titre.upper(), title_font, draw, WIDTH - 120)
    y = 380
    for line in lines:
        draw.text((WIDTH // 2, y), line, font=title_font, fill=(255, 255, 255), anchor="mm")
        y += 64

    sub_font = load_font(28)
    draw.text((WIDTH // 2, HEIGHT - 180), film.realisateur, font=sub_font, fill=(230, 230, 230), anchor="mm")
    draw.text((WIDTH // 2, HEIGHT - 130), str(film.date_sortie.year), font=sub_font, fill=(200, 200, 200), anchor="mm")

    note_font = load_font(36)
    draw.text((WIDTH // 2, HEIGHT - 75), f"★ {film.note}/10", font=note_font, fill=(255, 200, 50), anchor="mm")

    return img


def save_to_field(film, img):
    buf = io.BytesIO()
    img.save(buf, format="JPEG", quality=88)
    buf.seek(0)
    safe_name = "".join(c if c.isalnum() else "_" for c in film.titre.lower())
    film.affiche.save(f"{safe_name}.jpg", ContentFile(buf.read()), save=True)


def main():
    films = list(Film.objects.all())
    for i, film in enumerate(films):
        palette = PALETTES[i % len(PALETTES)]
        img = make_poster(film, palette)
        save_to_field(film, img)
        print(f"  → {film.titre} : affiche générée")
    print(f"OK : {len(films)} affiches générées dans media/affiches/")


if __name__ == "__main__":
    main()
