#!/usr/bin/env python3
"""Today's News in One Image: Monday 7 December 2026.

Builds ONE newspaper-style front page (1024x1024 PNG, <= 1 MiB) summing
up the world news of Monday 7 December 2026. Every story is real, sourced
and dated on the page; older developments are labelled as background.

Deterministic: no clock, no randomness, no network. Only Pillow + stdlib.

Usage:  python3 main.py            # writes /output/entry.png
        MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 230)
INK = (22, 22, 22)
SOFT = (74, 70, 60)
RED = (155, 27, 30)
RULE = (120, 110, 90)
SKY = (196, 214, 226)
SAND = (214, 190, 150)
MOUNT = (146, 122, 96)
SEA = (58, 102, 138)
SEA_D = (34, 66, 96)

FD = "/usr/share/fonts/truetype/dejavu"


def f_serif_b(size):
    return ImageFont.truetype(f"{FD}/DejaVuSerif-Bold.ttf", size)


def f_serif(size):
    return ImageFont.truetype(f"{FD}/DejaVuSerif.ttf", size)


def f_serif_i(size):
    # No DejaVuSerif-Italic on this box; fall back to regular serif.
    return ImageFont.truetype(f"{FD}/DejaVuSerif.ttf", size)


def f_sans(size):
    return ImageFont.truetype(f"{FD}/DejaVuSans.ttf", size)


def f_sans_b(size):
    return ImageFont.truetype(f"{FD}/DejaVuSans-Bold.ttf", size)


def wrap(d, text, font, width):
    """Greedy word wrap returning list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=font) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def para(d, text, font, x, y, width, leading, fill=INK):
    lines = wrap(d, text, font, width)
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def kicker(d, text, x, y):
    d.text((x, y), text, font=f_sans_b(13), fill=RED)
    return y + 19


def source(d, text, x, y, width):
    return para(d, text, f_sans(11), x, y, width, 15, fill=SOFT)


def hrule(d, x0, x1, y, wdt=2):
    d.line([(x0, y), (x1, y)], fill=INK, width=wdt)


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 62, y + 12, x + w - 22, y + 52], fill=(232, 190, 90))
    d.polygon([(x, y + h * 0.55), (x + w * 0.30, y + h * 0.18),
               (x + w * 0.55, y + h * 0.55)], fill=(168, 148, 122))
    d.polygon([(x + w * 0.42, y + h * 0.55), (x + w * 0.68, y + h * 0.12),
               (x + w, y + h * 0.55)], fill=MOUNT)
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=SAND)
    d.rectangle([x, y + h * 0.62, x + w, y + h * 0.66], fill=(120, 96, 70))
    # headframe tower
    bx, by = x + w * 0.18, y + h * 0.62
    d.line([(bx, by), (bx + 26, by - 78)], fill=INK, width=5)
    d.line([(bx + 52, by), (bx + 26, by - 78)], fill=INK, width=5)
    d.line([(bx + 8, by - 46), (bx + 44, by - 46)], fill=INK, width=4)
    d.ellipse([bx + 16, by - 92, bx + 36, by - 72], outline=INK, width=4)
    d.line([(bx + 26, by - 82), (bx + 26, by - 46)], fill=INK, width=3)
    # conveyor + truck
    d.line([(bx + 52, by - 8), (x + w * 0.78, by + 6)], fill=INK, width=4)
    tx = x + w * 0.70
    d.rectangle([tx, by - 6, tx + 62, by + 14], fill=(90, 60, 40))
    d.rectangle([tx + 62, by + 2, tx + 84, by + 14], fill=(60, 60, 60))
    d.ellipse([tx + 8, by + 12, tx + 24, by + 24], fill=INK)
    d.ellipse([tx + 58, by + 12, tx + 74, by + 24], fill=INK)
    # blast smoke (small muted plume above the headframe)
    cx, cy = x + w * 0.52, y + h * 0.30
    for dx, dy, r in ((0, 0, 12), (10, -10, 9), (-8, -12, 8), (2, -22, 7)):
        d.ellipse([cx + dx - r, cy + dy - r, cx + dx + r, cy + dy + r],
                  fill=(198, 188, 168))


def scene_sea(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 232))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=SEA)
    d.line([(x, y + h * 0.55), (x + w, y + h * 0.55)], fill=SEA_D, width=2)
    # tanker
    tx, ty = x + w * 0.08, y + h * 0.42
    d.rectangle([tx, ty, tx + w * 0.52, ty + h * 0.22], fill=(52, 52, 56))
    d.rectangle([tx + w * 0.38, ty - h * 0.16, tx + w * 0.48, ty], fill=(52, 52, 56))
    d.line([(tx + w * 0.42, ty - h * 0.30), (tx + w * 0.42, ty - h * 0.16)],
           fill=(52, 52, 56), width=3)
    # mine with spikes
    mx, my = x + w * 0.78, y + h * 0.60
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([(mx + dx * 8, my + dy * 8), (mx + dx * 16, my + dy * 16)],
               fill=INK, width=2)
    d.ellipse([mx - 9, my - 9, mx + 9, my + 9], fill=INK)
    # second mine, waves
    mx2 = x + w * 0.62
    d.ellipse([mx2 - 6, my + 8 - 6, mx2 + 6, my + 8 + 6], fill=INK)
    for wx in (x + 10, x + w * 0.30, x + w * 0.55):
        d.arc([wx, y + h * 0.72, wx + 34, y + h * 0.86], 180, 360, fill=(220, 232, 240), width=2)


def scene_skyline(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 220, 205))
    d.ellipse([x + w - 34, y + 8, x + w - 10, y + 32], fill=(232, 190, 90))
    base = y + h
    heights = [0.42, 0.62, 0.34, 0.72, 0.50, 0.58, 0.30]
    bw = w / len(heights)
    for i, f in enumerate(heights):
        d.rectangle([x + i * bw + 2, base - h * f, x + (i + 1) * bw - 2, base],
                    fill=(96, 92, 84))
    # dove
    dx, dy = x + w * 0.22, y + h * 0.28
    d.ellipse([dx, dy, dx + 26, dy + 12], fill=(250, 250, 246))
    d.polygon([(dx + 20, dy + 2), (dx + 40, dy - 8), (dx + 34, dy + 8)], fill=(250, 250, 246))
    d.polygon([(dx + 2, dy + 8), (dx - 12, dy + 16), (dx + 4, dy + 12)], fill=(250, 250, 246))
    d.line([(dx + 34, dy + 10), (dx + 44, dy + 16)], fill=(120, 140, 90), width=2)


def scene_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    # ballot drum
    dx, dy = x + w * 0.30, y + h * 0.18
    d.ellipse([dx, dy, dx + w * 0.40, dy + h * 0.22], fill=(64, 90, 64))
    d.rectangle([dx, dy + h * 0.11, dx + w * 0.40, y + h * 0.82], fill=(88, 122, 88))
    d.ellipse([dx, y + h * 0.71, dx + w * 0.40, y + h * 0.93], fill=(64, 90, 64))
    d.rectangle([dx + w * 0.16, dy - h * 0.06, dx + w * 0.24, dy + h * 0.06],
                fill=(250, 250, 246), outline=INK)
    # marble dropping in
    d.ellipse([dx + w * 0.18, dy - h * 0.30, dx + w * 0.28, dy - h * 0.12],
              fill=(155, 27, 30))


def scene_flags(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    # France (left) and Italy (right) vertical tricolores
    fw, fh = w * 0.34, h * 0.78
    fx, fy = x + w * 0.06, y + h * 0.10
    for i, col in enumerate(((0, 85, 164), (250, 250, 246), (239, 65, 53))):
        d.rectangle([fx + i * fw / 3, fy, fx + (i + 1) * fw / 3, fy + fh], fill=col)
    ix = x + w * 0.58
    for i, col in enumerate(((0, 146, 70), (250, 250, 246), (206, 43, 55))):
        d.rectangle([ix + i * fw / 3, fy, ix + (i + 1) * fw / 3, fy + fh], fill=col)
    d.line([(fx, fy + fh), (fx, y + h - 4)], fill=INK, width=2)
    d.line([(ix, fy + fh), (ix, y + h - 4)], fill=INK, width=2)


def scene_capitol(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 226, 210))
    cx = x + w / 2
    base = y + h - 3
    d.rectangle([x + w * 0.14, base - h * 0.12, x + w * 0.86, base], fill=(96, 92, 84))
    d.rectangle([x + w * 0.20, base - h * 0.28, x + w * 0.80, base - h * 0.12],
                fill=(120, 116, 108))
    # columns
    for i in range(5):
        colx = x + w * (0.24 + i * 0.13)
        d.rectangle([colx, base - h * 0.52, colx + 7, base - h * 0.28],
                    fill=(150, 146, 136))
    d.rectangle([x + w * 0.20, base - h * 0.58, x + w * 0.80, base - h * 0.52],
                fill=(120, 116, 108))
    # dome (sized to the box so it never pokes out)
    r = h * 0.22
    d.pieslice([cx - r, base - h * 0.58 - r, cx + r, base - h * 0.58 + r],
               180, 360, fill=(150, 146, 136))
    d.rectangle([cx - 2, base - h * 0.58 - r - 4, cx + 2, base - h * 0.58 - r],
                fill=(150, 146, 136))


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin
    X1 = W - M

    # top info line
    d.text((M, 12), "MONDAY 7 DECEMBER 2026", font=f_sans_b(12), fill=INK)
    rt = "WORLD EDITION  •  ONE PAGE"
    d.text((X1 - d.textlength(rt, font=f_sans_b(12)), 12), rt,
           font=f_sans_b(12), fill=INK)
    hrule(d, M, X1, 32)

    # masthead
    title = "THE WORLD TODAY"
    tf = f_serif_b(64)
    d.text(((W - d.textlength(title, font=tf)) / 2, 38), title, font=tf, fill=INK)
    hrule(d, M, X1, 112, 3)
    d.line([(M, 117), (X1, 117)], fill=INK, width=1)
    tag = "One day. One page. Every story sourced and dated."
    d.text(((W - d.textlength(tag, font=f_serif_i(15))) / 2, 122), tag,
           font=f_serif_i(15), fill=SOFT)

    # ---------------- LEAD
    y = 152
    y = kicker(d, "THE LEAD  —  BALOCHISTAN, PAKISTAN", M, y)
    head = "2,000-KG CAR BOMB AT GIANT GOLD MINE KILLS EIGHT; BARRICK HALTS ALL WORK"
    y = para(d, head, f_serif_b(32), M, y, 640, 38)
    y += 6
    lx, lw = M, 620
    body = ("Militants detonated a 2,000-kg car bomb at Barrick's Reko Diq "
            "copper-gold project on Saturday and seized 23 workers. Security "
            "forces freed 19; four hostages were killed on the first night, "
            "among them an Australian and two South Africans.")
    y2 = para(d, body, f_serif(15), lx, y, lw, 20)
    body2 = ("Barrick has suspended all operations at the site — one of the "
             "world's largest undeveloped copper-gold deposits — with no date "
             "to resume. The Baloch Liberation Front claimed the attack; all "
             "seven attackers were killed.")
    y2 = para(d, body2, f_serif(15), lx, y2 + 6, lw, 20)
    # illustration, right of lead text, aligned with the headline
    ix, iy, iw, ih = 692, 171, 304, 190
    scene_mine(d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=2)
    cap = "Reko Diq, Balochistan — the camp held 347 foreigners and 1,356 Pakistanis. (Illustration)"
    para(d, cap, f_sans(11), ix, iy + ih + 6, iw, 14, fill=SOFT)
    y = max(y2, iy + ih + 40)
    y = source(d, "Sources: Reuters, 6 Dec 2026; Associated Press, 6 Dec 2026. "
                  "Attack Sat 5 Dec; toll confirmed Sun 6 Dec; fallout continues Mon 7 Dec.",
               M, y + 2, 968)
    hrule(d, M, X1, y + 10)

    # ---------------- ROW 2 (two stories)
    y = y + 14
    colw = 472
    # A — Gulf
    ax = M
    yy = kicker(d, "THE GULF  —  U.S.–IRAN WAR", ax, y)
    yy = para(d, "TANKERS MINED IN HORMUZ; MISSILE DOWNED OVER RIYADH",
              f_serif_b(21), ax, yy, colw, 25)
    yy = para(d, "Three oil tankers were struck by mines trying to leave the "
                 "Strait of Hormuz, Saudi Arabia intercepted a missile over "
                 "Riyadh, and the UN warned of severe winter flooding in Gaza. "
                 "A U.S. F-16 that went down near Hormuz on Friday is being "
                 "investigated as possible friendly fire.",
              f_serif(14), ax, yy + 4, colw - 150, 18)
    scene_sea(d, ax + colw - 138, yy - 96, 138, 96)
    d.rectangle([ax + colw - 138, yy - 96, ax + colw, yy], outline=INK, width=1)
    yy = source(d, "Sources: Reuters / daily briefing, 7 Dec 2026.",
                ax, yy + 6, colw)
    row2_bottom = yy
    # B — Gaza
    bx = M + colw + 24
    yy = kicker(d, "GAZA", bx, y)
    yy = para(d, "ISRAEL SAYS IT KILLED HAMAS MILITARY CHIEF IN GAZA STRIKE",
              f_serif_b(21), bx, yy, colw, 25)
    yy = para(d, "Israel's military says its forces killed the head of Hamas' "
                 "armed wing in a Gaza strike. Pope Leo condemned attacks on "
                 "Ukrainian civilians and urged relief for Gaza's flooding, "
                 "as Lebanon's president called for calm after days of "
                 "protests by Hezbollah supporters.",
              f_serif(14), bx, yy + 4, colw - 150, 18)
    scene_skyline(d, bx + colw - 138, yy - 96, 138, 96)
    d.rectangle([bx + colw - 138, yy - 96, bx + colw, yy], outline=INK, width=1)
    yy = source(d, "Sources: Reuters / AP, 7 Dec 2026.",
                bx, yy + 6, colw)
    row2_bottom = max(row2_bottom, yy)
    hrule(d, M, X1, row2_bottom + 12)

    # ---------------- ROW 3 (three stories)
    y = row2_bottom + 14
    cw = 306
    cards = [
        ("THE GAMBIA",
         "BARROW SEEKS THIRD TERM AS GAMBIA VOTES",
         "Polls closed Saturday in the Gambia, where incumbent Adama Barrow "
         "seeks a third term. Over 1.14 million voters cast marbles into drums.",
         "Sources: Al Jazeera / AP, 7 Dec 2026.",
         scene_ballot),
        ("ROME",
         "LE PEN MEETS MELONI IN ROME TODAY",
         "French leader Marine Le Pen meets Italian Prime Minister Giorgia "
         "Meloni in Rome today to discuss political cooperation ahead of "
         "upcoming elections.",
         "Source: Reuters, 7 Dec 2026.",
         scene_flags),
        ("WASHINGTON",
         "SCHUMER TO RETIRE IN 2028",
         "Senate Democratic leader Chuck Schumer says he will retire "
         "in 2028, ending a long run at the top of his party and opening "
         "the race to succeed him.",
         "Source: AP, 7 Dec 2026.",
         scene_capitol),
    ]
    bottom = y
    for i, (kick, hd, bd, src, scene) in enumerate(cards):
        cx = M + i * (cw + 24)
        yy = y
        scene(d, cx, yy, cw, 34)
        d.rectangle([cx, yy, cx + cw, yy + 34], outline=INK, width=1)
        yy += 40
        yy = kicker(d, kick, cx, yy)
        yy = para(d, hd, f_serif_b(18), cx, yy, cw, 21)
        yy = para(d, bd, f_serif(13), cx, yy + 4, cw, 17)
        yy = source(d, src, cx, yy + 3, cw)
        bottom = max(bottom, yy)
        if i < 2:
            d.line([(cx + cw + 12, y), (cx + cw + 12, bottom)], fill=RULE, width=1)
    hrule(d, M, X1, bottom + 10)

    # ---------------- IN BRIEF
    y = bottom + 14
    d.text((M, y), "IN BRIEF — MONDAY 7 DECEMBER 2026",
           font=f_sans_b(13), fill=RED)
    y += 18
    left = ("•  Nigeria: voter-card collection opens nationwide today and "
            "runs to 13 Dec ahead of the 2027 general election. (INEC, 7 Dec 2026)")
    right = ("•  Arizona: the U.S. begins removing sacred saguaro cacti today "
             "for border-wall work on Tohono O'odham land. (Censored News, 5 Dec 2026)")
    y1 = para(d, left, f_sans(12), M, y, 460, 16, fill=INK)
    y2 = para(d, right, f_sans(12), M + 508, y, 460, 16, fill=INK)
    y = max(y1, y2)
    left2 = ("•  Markets: the U.S. Federal Reserve meets Tue–Wed; its rate "
             "decision lands Wed 9 Dec. (Reuters, 7 Dec 2026)")
    right2 = ("•  Background: India's central bank raised its repo rate to 6% "
              "on Fri 4 Dec as inflation topped its ceiling. (RBI, 4 Dec 2026)")
    y1 = para(d, left2, f_sans(12), M, y, 460, 16, fill=INK)
    y2 = para(d, right2, f_sans(12), M + 508, y, 460, 16, fill=INK)
    y = max(y1, y2)
    assert y <= H - 34, f"page overflow: content ends at y={y}"

    # footer
    hrule(d, M, X1, H - 30, 2)
    foot = ("THE WORLD TODAY  •  MONDAY 7 DECEMBER 2026  •  All stories sourced and "
            "dated on this page  •  Illustrations are original drawings")
    d.text(((W - d.textlength(foot, font=f_sans(11))) / 2, H - 24), foot,
           font=f_sans(11), fill=SOFT)

    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.png")
    img.save(path, "PNG", optimize=True)
    data = open(path, "rb").read()
    print(f"wrote {path}")
    print(f"size={len(data)} bytes sha256={hashlib.sha256(data).hexdigest()}")
    print(f"dimensions={img.size}")
    assert img.size == (1024, 1024), "dimensions must be 1024x1024"
    assert len(data) <= 1_048_576, "PNG must be <= 1 MiB"
    print("GATE PASS: 1024x1024 PNG, <= 1 MiB")


if __name__ == "__main__":
    build()
