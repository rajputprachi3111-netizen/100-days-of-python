
import math
import numpy as np
import imageio.v2 as imageio

from PIL import Image, ImageDraw, ImageFont

# ==========================================
# THE ANGRY EAST INDIAN
# TOP 10 MOST POWERFUL NAVIES - 2026
# ==========================================

WIDTH, HEIGHT = 1080, 1920
FPS = 30
DURATION = 25
TOTAL_FRAMES = FPS * DURATION

OUTPUT = "top_10_powerful_navies_2026.mp4"

NAVIES = [
    ("UNITED STATES", "USA", 100.0),
    ("CHINA", "CHN", 93.8),
    ("RUSSIA", "RUS", 71.5),
    ("JAPAN", "JPN", 50.7),
    ("INDIA", "IND", 48.8),
    ("UNITED KINGDOM", "UK", 41.9),
    ("SOUTH KOREA", "KOR", 40.9),
    ("FRANCE", "FRA", 39.6),
    ("ITALY", "ITA", 28.7),
    ("GERMANY", "GER", 26.7),
]

# Fonts
FONT_PATH = "C:/Windows/Fonts/arial.ttf"
BOLD_PATH = "C:/Windows/Fonts/arialbd.ttf"

def font(size, bold=False):
    path = BOLD_PATH if bold else FONT_PATH
    return ImageFont.truetype(path, size)

TITLE_FONT = font(88, True)
RANK_FONT = font(230, True)
COUNTRY_FONT = font(75, True)
SCORE_FONT = font(55, True)
SMALL_FONT = font(30)

# ==========================================
# BACKGROUND
# ==========================================

def create_background():
    y = np.linspace(0, 1, HEIGHT)[:, None]

    top = np.array([5, 12, 26])
    bottom = np.array([8, 37, 57])

    gradient = (
        top * (1-y[:, :, None]) +
        bottom * y[:, :, None]
    )

    gradient = np.repeat(gradient, WIDTH, axis=1)

    return Image.fromarray(
        gradient.astype(np.uint8)
    ).convert("RGBA")


BACKGROUND = create_background()

# ==========================================
# DRAW NAVAL SHIP SILHOUETTE
# ==========================================

def draw_ship(draw, x, y, scale=1.0, alpha=210):

    color = (130, 165, 185, alpha)

    points = [
        (x, y),
        (x + 650*scale, y),
        (x + 570*scale, y + 90*scale),
        (x + 100*scale, y + 90*scale)
    ]

    draw.polygon(points, fill=color)

    # Deck structures
    draw.rectangle(
        (x+220*scale, y-70*scale,
         x+410*scale, y),
        fill=color
    )

    # Radar tower
    draw.rectangle(
        (x+310*scale, y-180*scale,
         x+330*scale, y-70*scale),
        fill=color
    )

    draw.line(
        (x+320*scale, y-180*scale,
         x+320*scale, y-240*scale),
        fill=color,
        width=max(2, int(5*scale))
    )

# ==========================================
# DRAW WAVES
# ==========================================

def draw_waves(draw, frame):

    for i in range(12):
        y = 1430 + i * 32

        points = []

        for x in range(-100, WIDTH+100, 20):

            wave_y = (
                y +
                math.sin(x/100 + frame/20 + i) * 15
            )

            points.append((x, wave_y))

        draw.line(
            points,
            fill=(35, 110, 145, 100),
            width=3
        )

# ==========================================
# TEXT HELPER
# ==========================================

def centered_text(draw, text, y, selected_font, fill):

    box = draw.textbbox(
        (0, 0), text, font=selected_font
    )

    x = (WIDTH - (box[2] - box[0])) // 2

    draw.text(
        (x, y),
        text,
        font=selected_font,
        fill=fill
    )

# ==========================================
# ANIMATION FRAME
# ==========================================

def render_frame(frame):

    t = frame / FPS

    img = BACKGROUND.copy()
    draw = ImageDraw.Draw(img, "RGBA")

    # Animated waves
    draw_waves(draw, frame)

    # Moving ship
    ship_x = int(
        180 + math.sin(frame/45) * 35
    )

    draw_ship(
        draw,
        ship_x,
        1370,
        scale=1.0
    )

    # Header
    draw.text(
        (65, 65),
        "THE ANGRY EAST INDIAN",
        font=font(32, True),
        fill=(180, 205, 220, 255)
    )

    draw.line(
        (65, 125, 1015, 125),
        fill=(70, 145, 175, 180),
        width=3
    )

    # INTRO: 0-2 seconds
    if t < 2:

        fade = min(1, t/0.6)

        centered_text(
            draw,
            "TOP 10",
            420,
            TITLE_FONT,
            (255, 255, 255, int(255*fade))
        )

        centered_text(
            draw,
            "MOST POWERFUL",
            570,
            font(65, True),
            (80, 200, 255, int(255*fade))
        )

        centered_text(
            draw,
            "NAVIES IN THE WORLD",
            690,
            font(62, True),
            (255, 255, 255, int(255*fade))
        )

        centered_text(
            draw,
            "2026",
            840,
            font(110, True),
            (255, 190, 80, int(255*fade))
        )

    # NAVY RANKINGS: 2-23 seconds
    elif t < 23:

        index = min(
            9,
            int((t-2) / 2.1)
        )

        local_t = (t-2) % 2.1

        country, code, score = NAVIES[index]

        progress = min(1, local_t/0.45)

        # Ranking number
        centered_text(
            draw,
            f"#{index+1:02d}",
            300,
            RANK_FONT,
            (255, 255, 255, int(255*progress))
        )

        centered_text(
            draw,
            country,
            660,
            COUNTRY_FONT,
            (255, 255, 255, int(255*progress))
        )

        centered_text(
            draw,
            "NAVAL POWER INDEX",
            800,
            SMALL_FONT,
            (115, 190, 220, 255)
        )

        centered_text(
            draw,
            f"{score:.1f}",
            900,
            SCORE_FONT,
            (255, 190, 80, int(255*progress))
        )

        # Animated score bar
        bar_width = int(850 * score/100 * progress)

        draw.rounded_rectangle(
            (115, 1050, 965, 1080),
            radius=15,
            fill=(45, 65, 85, 200)
        )

        draw.rounded_rectangle(
            (115, 1050, 115+bar_width, 1080),
            radius=15,
            fill=(30, 175, 230, 255)
        )

        centered_text(
            draw,
            "GLOBAL NAVAL STRENGTH",
            1120,
            SMALL_FONT,
            (170, 190, 210, 255)
        )

        # India highlight
        if code == "IND":

            centered_text(
                draw,
                "INDIA RANKS FIFTH",
                1230,
                font(55, True),
                (255, 180, 65, 255)
            )

    # OUTRO: 23-25 seconds
    else:

        centered_text(
            draw,
            "POWER AT SEA",
            470,
            TITLE_FONT,
            (255, 255, 255, 255)
        )

        centered_text(
            draw,
            "WHO RULES THE OCEANS?",
            650,
            font(48, True),
            (75, 190, 240, 255)
        )

        centered_text(
            draw,
            "FOLLOW FOR MORE",
            850,
            font(55, True),
            (255, 190, 80, 255)
        )

        centered_text(
            draw,
            "THE ANGRY EAST INDIAN",
            980,
            SMALL_FONT,
            (255, 255, 255, 255)
        )

    # Footer
    draw.text(
        (65, 1800),
        "SOURCE: SEAS INDEX | 29 NOV 2026",
        font=font(23),
        fill=(155, 180, 195, 255)
    )

    return np.array(img.convert("RGB"))


# ==========================================
# VIDEO RENDERING
# ==========================================

print("Starting cinematic naval video render...")

with imageio.get_writer(
    OUTPUT,
    fps=FPS,
    codec="libx264",
    quality=8,
    pixelformat="yuv420p",
    macro_block_size=1
) as writer:

    for frame in range(TOTAL_FRAMES):

        writer.append_data(
            render_frame(frame)
        )

        if frame % 30 == 0:
            print(
                f"Rendering: {frame/TOTAL_FRAMES*100:.1f}%"
            )

print("\nVIDEO SUCCESSFULLY CREATED!")
print("Output:", OUTPUT)
print("Duration: 25 seconds")
print("Resolution: 1080x1920")
