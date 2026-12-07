#!/usr/bin/env python3
"""Render the LastSignal SOC 2 Type 1 walkthrough video.

Public-safe: no secrets, identifiers, emails, phone numbers, hostnames,
or street address. Rebuilds demo/lastsignal-soc2-demo.mp4.
"""

from __future__ import annotations

import math
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
DEMO = ROOT / "demo"
OUT_MP4 = DEMO / "lastsignal-soc2-demo.mp4"
FONT_DIR = Path("/usr/share/fonts/truetype/sand-box/google")
FIRA = FONT_DIR / "Fira Sans"
PLEX = FONT_DIR / "IBM Plex Mono"

W, H = 1280, 720
CAPTION_H = 118
TOP_H = 64

BG = (11, 16, 28)
PANEL = (18, 26, 43)
PANEL2 = (23, 33, 54)
BORDER = (46, 64, 96)
TEXT = (232, 237, 245)
MUTED = (154, 168, 188)
ACCENT = (45, 196, 168)
ACCENT_DIM = (22, 90, 80)
AMBER = (232, 176, 48)
AMBER_DIM = (74, 54, 16)
WHITE = (255, 255, 255)
ROW = (16, 23, 38)
CHIP_BG = (20, 40, 38)
TITLE_MUTED = (120, 136, 158)

PIPER = Path("/tmp/piper-tts/piper/piper")
PIPER_MODEL = Path("/tmp/piper-tts/voices/en_US-lessac-medium.onnx")


def font(path: Path, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(path), size=size)


def F(name: str, size: int) -> ImageFont.FreeTypeFont:
    mapping = {
        "regular": FIRA / "FiraSans-Regular.ttf",
        "medium": FIRA / "FiraSans-Medium.ttf",
        "semibold": FIRA / "FiraSans-SemiBold.ttf",
        "bold": FIRA / "FiraSans-Bold.ttf",
        "light": FIRA / "FiraSans-Light.ttf",
        "mono": PLEX / "IBMPlexMono-Regular.ttf",
        "mono-med": PLEX / "IBMPlexMono-Medium.ttf",
        "mono-bold": PLEX / "IBMPlexMono-Bold.ttf",
    }
    return font(mapping[name], size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, max_w: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for word in words:
        trial = word if not cur else f"{cur} {word}"
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines or [""]


def rounded(draw: ImageDraw.ImageDraw, xy, r, fill, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def text_size(draw, text, fnt):
    box = draw.textbbox((0, 0), text, font=fnt)
    return box[2] - box[0], box[3] - box[1]


def new_canvas() -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), BG)
    return img, ImageDraw.Draw(img)


def topbar(draw: ImageDraw.ImageDraw, section: str, step: str):
    draw.rectangle((0, 0, W, TOP_H), fill=(9, 13, 23))
    draw.rectangle((0, TOP_H, W, TOP_H + 1), fill=BORDER)
    draw.rectangle((0, 0, 8, TOP_H), fill=ACCENT)
    f_brand = F("semibold", 20)
    f_sec = F("regular", 16)
    draw.text((28, 20), "LastSignal", font=f_brand, fill=WHITE)
    brand_w = draw.textlength("LastSignal", font=f_brand)
    draw.text((28 + brand_w + 14, 22), "SOC 2 Type 1 Readiness", font=f_sec, fill=MUTED)
    sw, sh = text_size(draw, step, f_sec)
    draw.text((W - 28 - sw, 22), step, font=f_sec, fill=TITLE_MUTED)
    if section:
        mid = F("medium", 16)
        mw = draw.textlength(section, font=mid)
        draw.text(((W - mw) / 2, 22), section, font=mid, fill=ACCENT)


def caption_bar(draw: ImageDraw.ImageDraw, caption: str):
    y0 = H - CAPTION_H
    draw.rectangle((0, y0, W, H), fill=(8, 11, 20))
    draw.rectangle((0, y0, W, y0 + 2), fill=ACCENT)
    fnt = F("medium", 26)
    lines = wrap(draw, caption, fnt, W - 80)
    # Center the block vertically in the caption area
    line_h = 34
    block_h = len(lines) * line_h
    y = y0 + (CAPTION_H - block_h) // 2 + 2
    for line in lines:
        lw = draw.textlength(line, font=fnt)
        draw.text(((W - lw) / 2, y), line, font=fnt, fill=WHITE)
        y += line_h


def chip(draw, xy, text, fill, outline, fg):
    fnt = F("semibold", 14)
    tw, th = text_size(draw, text, fnt)
    x, y = xy
    pad_x, pad_y = 12, 7
    box = (x, y, x + tw + pad_x * 2, y + th + pad_y * 2)
    rounded(draw, box, 8, fill, outline, 1)
    draw.text((x + pad_x, y + pad_y - 1), text, font=fnt, fill=fg)
    return box[2]


def draw_title(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Overview", "01 / 12")
    # Hero
    kicker = F("medium", 16)
    d.text((80, 150), "PUBLIC GRC CASE STUDY", font=kicker, fill=ACCENT)
    title = F("bold", 58)
    d.text((80, 184), "SOC 2 Type 1", font=title, fill=WHITE)
    d.text((80, 254), "Readiness Program", font=title, fill=WHITE)
    sub = F("regular", 24)
    d.text((80, 340), "LastSignal  ·  the AI security review practice of Phnoni LLC", font=sub, fill=MUTED)

    x = 80
    x = chip(d, (x, 410), "READINESS IN PROGRESS", CHIP_BG, ACCENT, ACCENT) + 12
    x = chip(d, (x, 410), "NO AUDIT COMPLETED", AMBER_DIM, AMBER, AMBER) + 12
    chip(d, (x, 410), "NOT SOC 2 CERTIFIED", AMBER_DIM, AMBER, AMBER)
    caption_bar(d, caption)
    return img


def card(d, box, title, body_lines, accent=False):
    fill = PANEL2 if accent else PANEL
    outline = ACCENT if accent else BORDER
    rounded(d, box, 12, fill, outline, 1)
    x0, y0, x1, y1 = box
    d.rectangle((x0, y0, x0 + 6, y1), fill=ACCENT if accent else BORDER)
    ft = F("semibold", 20)
    fb = F("regular", 16)
    d.text((x0 + 24, y0 + 18), title, font=ft, fill=WHITE)
    y = y0 + 54
    for line in body_lines:
        d.text((x0 + 24, y), line, font=fb, fill=MUTED)
        y += 24


def draw_type1(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Scope", "02 / 12")
    head = F("semibold", 32)
    d.text((64, 92), "What a Type 1 report covers", font=head, fill=WHITE)
    card(
        d,
        (64, 150, 616, 430),
        "Type 1",
        [
            "Examines the design of controls",
            "as of a single point in time.",
            "",
            "It does not test operating",
            "effectiveness over a period.",
            "That would be a Type 2 exam.",
        ],
        accent=True,
    )
    card(
        d,
        (640, 150, 1216, 430),
        "Security criteria only",
        [
            "In scope: Security, common criteria",
            "CC1 through CC9.",
            "",
            "Out of scope for this first report:",
            "Availability, Confidentiality,",
            "Processing Integrity, and Privacy.",
        ],
    )
    foot = F("regular", 16)
    d.text((64, 452), "Official source: AICPA 2017 Trust Services Criteria, with 2022 points of focus.", font=foot, fill=TITLE_MUTED)
    caption_bar(d, caption)
    return img


def draw_repo(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Repository", "03 / 12")
    head = F("semibold", 28)
    d.text((64, 88), "Public repository structure", font=head, fill=WHITE)

    # Terminal window
    term = (64, 132, 760, 560)
    rounded(d, term, 12, (10, 14, 22), BORDER, 1)
    # title dots
    d.ellipse((84, 148, 98, 162), fill=(232, 96, 88))
    d.ellipse((106, 148, 120, 162), fill=(232, 176, 48))
    d.ellipse((128, 148, 142, 162), fill=(45, 196, 168))
    title_f = F("mono", 13)
    d.text((168, 146), "lastsignal-soc2", font=title_f, fill=MUTED)
    d.line((64, 176, 760, 176), fill=BORDER, width=1)

    tree = [
        ("lastsignal-soc2/", True, False),
        ("  README.md", False, False),
        ("  PROGRESS.md", False, False),
        ("  LICENSE", False, False),
        ("  .gitignore", False, False),
        ("  demo/", True, False),
        ("    demo-script.md", False, False),
        ("    lastsignal-soc2-demo.mp4", False, False),
        ("  docs/controls/", True, False),
        ("    access-control.md", False, True),
        ("    change-management.md", False, True),
        ("    vendor-management.md", False, True),
        ("    incident-response.md", False, True),
        ("    policies.md", False, False),
        ("    risk-assessment.md", False, False),
        ("    asset-inventory.md", False, False),
        ("    security-awareness.md", False, False),
        ("    backup-and-bcp.md", False, False),
        ("    logging.md", False, False),
    ]
    mono = F("mono", 15)
    y = 192
    for label, is_dir, is_core in tree:
        fill = ACCENT if is_dir else (ACCENT if is_core else TEXT)
        if is_core:
            fill = (186, 230, 216)
        d.text((92, y), label, font=mono, fill=fill)
        y += 18

    # Side note
    note = (788, 132, 1216, 560)
    rounded(d, note, 12, PANEL, BORDER, 1)
    nt = F("semibold", 20)
    nb = F("regular", 17)
    d.text((812, 156), "What is public", font=nt, fill=WHITE)
    bullets = [
        "README and progress log",
        "CC BY 4.0 license",
        "Control descriptions",
        "This demo and its script",
    ]
    y = 200
    for b in bullets:
        d.ellipse((816, y + 7, 826, y + 17), fill=ACCENT)
        d.text((838, y), b, font=nb, fill=TEXT)
        y += 34

    d.text((812, 350), "What stays private", font=nt, fill=WHITE)
    private = [
        "Raw evidence and screenshots",
        "Exports and credentials",
        "Folders evidence/ and private/",
        "are excluded by .gitignore",
    ]
    y = 394
    for b in private:
        d.ellipse((816, y + 7, 826, y + 17), fill=AMBER)
        d.text((838, y), b, font=nb, fill=TEXT)
        y += 34

    caption_bar(d, caption)
    return img


def draw_framework(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Control framework", "04 / 12")
    head = F("semibold", 28)
    d.text((64, 84), "Security criteria, mapped to the program", font=head, fill=WHITE)

    headers = ["Area", "TSC", "Key controls"]
    rows = [
        ("Access control", "CC6", "Unique IDs, least privilege, MFA, review", True),
        ("Change management", "CC8", "Protected branch, pull requests, deploy log", True),
        ("Vendor management", "CC9", "Inventory, risk tiers, annual review", True),
        ("Incident response", "CC7", "Plan, notification rules, log, tabletop", True),
        ("Policies and governance", "CC1, CC2, CC5", "Adopted policy pack, annual review", False),
        ("Risk assessment", "CC3, CC9", "Risk register with treatments", False),
        ("Asset inventory", "CC6, CC7", "In-scope systems and classification", False),
        ("Security awareness", "CC1, CC2", "Training and policy acknowledgment", False),
        ("Backup and continuity", "CC7, CC9", "Backups, restore test, short plan", False),
        ("Logging and monitoring", "CC7", "Logging, retention, review cadence", False),
    ]
    cols = [300, 160, 680]
    x0, y0 = 64, 132
    tw = sum(cols)
    row_h = 34
    # header
    d.rectangle((x0, y0, x0 + tw, y0 + row_h), fill=(16, 40, 36))
    hf = F("semibold", 14)
    rf = F("regular", 14)
    rfb = F("medium", 14)
    x = x0 + 12
    for i, hname in enumerate(headers):
        d.text((x, y0 + 8), hname, font=hf, fill=ACCENT)
        x += cols[i]
    y = y0 + row_h
    for i, (area, tsc, keys, core) in enumerate(rows):
        bg = (18, 38, 36) if core else (PANEL if i % 2 == 0 else ROW)
        d.rectangle((x0, y, x0 + tw, y + row_h), fill=bg)
        if core:
            d.rectangle((x0, y, x0 + 5, y + row_h), fill=ACCENT)
        x = x0 + 12
        d.text((x, y + 8), area, font=rfb if core else rf, fill=WHITE)
        x += cols[0]
        d.text((x, y + 8), tsc, font=F("mono", 13), fill=ACCENT if core else MUTED)
        x += cols[1]
        d.text((x, y + 8), keys, font=rf, fill=TEXT)
        y += row_h
    d.rectangle((x0, y0, x0 + tw, y), outline=BORDER)

    note = F("regular", 14)
    d.text((64, y + 12), "Teal rows are the four core areas. The remaining rows are the essentials.", font=note, fill=TITLE_MUTED)
    caption_bar(d, caption)
    return img


def draw_doc(caption: str, step: str, section: str, filename: str, tsc: str, purpose: str, bullets: list[str], files: list[str], active: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, section, step)

    # Left file rail
    rail = (48, 86, 360, 560)
    rounded(d, rail, 12, (10, 14, 22), BORDER, 1)
    rh = F("semibold", 13)
    d.text((68, 100), "docs/controls/", font=rh, fill=MUTED)
    d.line((48, 126, 360, 126), fill=BORDER, width=1)
    mf = F("mono", 13)
    y = 140
    for name in files:
        active_row = name == active
        if active_row:
            rounded(d, (60, y - 4, 348, y + 22), 6, ACCENT_DIM, ACCENT, 1)
        color = WHITE if active_row else MUTED
        d.text((76, y), name, font=mf, fill=color)
        y += 28

    # Document pane
    pane = (380, 86, 1232, 560)
    rounded(d, pane, 12, PANEL, BORDER, 1)
    name_f = F("mono-med", 14)
    d.text((404, 104), filename, font=name_f, fill=ACCENT)
    title_f = F("semibold", 30)
    d.text((404, 136), section, font=title_f, fill=WHITE)
    chip(d, (404, 186), tsc, CHIP_BG, ACCENT, ACCENT)

    pur = F("regular", 17)
    lines = wrap(d, purpose, pur, 800)
    y = 232
    for line in lines:
        d.text((404, y), line, font=pur, fill=MUTED)
        y += 24

    lab = F("semibold", 16)
    d.text((404, y + 12), "Key controls", font=lab, fill=WHITE)
    y += 44
    body = F("regular", 17)
    for b in bullets:
        d.ellipse((408, y + 7, 418, y + 17), fill=ACCENT)
        d.text((430, y), b, font=body, fill=TEXT)
        y += 30

    caption_bar(d, caption)
    return img


def draw_essentials(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Essentials", "09 / 12")
    head = F("semibold", 28)
    d.text((64, 86), "The essentials a one-person firm still needs", font=head, fill=WHITE)

    cards = [
        ("Policies", "CC1, CC2, CC5", "A compact, adopted policy pack, reviewed at least annually."),
        ("Risk assessment", "CC3, CC9", "A risk register with treatments, scored and dated."),
        ("Asset inventory", "CC6, CC7", "In-scope systems and data stores, with classification."),
        ("Security awareness", "CC1, CC2", "Annual training and a signed policy acknowledgment."),
        ("Backup and continuity", "CC7, CC9", "Backups, a restore test, and a short continuity plan."),
        ("Logging", "CC7", "Logging, a defined retention period, and a review cadence."),
    ]
    positions = [
        (64, 136), (432, 136), (800, 136),
        (64, 330), (432, 330), (800, 330),
    ]
    cw, ch = 352, 176
    for (title, tsc, body), (x, y) in zip(cards, positions):
        rounded(d, (x, y, x + cw, y + ch), 12, PANEL, BORDER, 1)
        d.rectangle((x, y, x + 6, y + ch), fill=ACCENT)
        d.text((x + 22, y + 16), title, font=F("semibold", 20), fill=WHITE)
        chip(d, (x + 22, y + 50), tsc, CHIP_BG, ACCENT, ACCENT)
        bf = F("regular", 15)
        lines = wrap(d, body, bf, cw - 44)
        yy = y + 92
        for line in lines:
            d.text((x + 22, yy), line, font=bf, fill=MUTED)
            yy += 20
    caption_bar(d, caption)
    return img


def draw_evidence(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Evidence approach", "10 / 12")
    head = F("semibold", 28)
    d.text((64, 88), "Evidence is collected privately", font=head, fill=WHITE)

    rules = [
        ("1", "Describe the system and freeze scope before collecting screenshots."),
        ("2", "Prefer system exports and configuration records over informal notes."),
        ("3", "Date every artifact so it can sit close to the Type 1 as-of date."),
        ("4", "Redact secrets, customer data, and identifiers before anything leaves the private store."),
    ]
    y = 140
    for num, text in rules:
        rounded(d, (64, y, 760, y + 70), 10, PANEL, BORDER, 1)
        d.ellipse((84, y + 20, 116, y + 52), fill=ACCENT_DIM, outline=ACCENT)
        nw, nh = text_size(d, num, F("semibold", 16))
        d.text((84 + (32 - nw) / 2, y + 26), num, font=F("semibold", 16), fill=ACCENT)
        bf = F("regular", 16)
        lines = wrap(d, text, bf, 600)
        ty = y + (70 - len(lines) * 22) // 2
        for line in lines:
            d.text((136, ty), line, font=bf, fill=TEXT)
            ty += 22
        y += 82

    # gitignore card
    rounded(d, (788, 140, 1216, 540), 12, (10, 14, 22), BORDER, 1)
    d.text((812, 158), ".gitignore (excerpt)", font=F("mono-med", 14), fill=MUTED)
    d.line((788, 186, 1216, 186), fill=BORDER, width=1)
    excerpt = [
        "# Local evidence and private",
        "# working files — never commit",
        "evidence/",
        "private/",
        "",
        "# Secrets and local environment",
        ".env",
        "*.pem",
        "*.key",
    ]
    mono = F("mono", 16)
    y = 206
    for line in excerpt:
        color = ACCENT if line in {"evidence/", "private/"} else TEXT
        if line.startswith("#"):
            color = TITLE_MUTED
        d.text((812, y), line, font=mono, fill=color)
        y += 28
    caption_bar(d, caption)
    return img


def draw_tools(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Tool choice", "11 / 12")
    head = F("semibold", 28)
    d.text((64, 90), "A platform is optional, and has not been purchased", font=head, fill=WHITE)

    rounded(d, (64, 150, 720, 540), 14, PANEL, ACCENT, 2)
    d.rectangle((64, 150, 70, 540), fill=ACCENT)
    d.text((96, 176), "Recommended, when approved", font=F("medium", 16), fill=ACCENT)
    d.text((96, 210), "Vanta Essentials", font=F("bold", 40), fill=WHITE)
    body = F("regular", 18)
    lines = [
        "Recommended for later purchase, not bought.",
        "Strong fit for this stack and for GRC hiring",
        "recognition. A short production trial is",
        "published by the vendor.",
        "",
        "Collect a written Drata quote before any",
        "contract is signed, in case a bundle is",
        "materially better.",
    ]
    y = 280
    for line in lines:
        d.text((96, y), line, font=body, fill=TEXT if line else MUTED)
        y += 26

    rounded(d, (748, 150, 1216, 330), 14, PANEL, BORDER, 1)
    d.text((776, 174), "Current status", font=F("semibold", 20), fill=WHITE)
    status = [
        "No platform purchased",
        "No trial started",
        "No vendor engaged from this repo",
        "No auditor engaged",
    ]
    y = 216
    for s in status:
        d.ellipse((780, y + 7, 790, y + 17), fill=AMBER)
        d.text((804, y), s, font=F("regular", 17), fill=TEXT)
        y += 26

    rounded(d, (748, 354, 1216, 540), 14, PANEL, BORDER, 1)
    d.text((776, 378), "Audit is separate", font=F("semibold", 20), fill=WHITE)
    d.text((776, 420), "A licensed CPA firm issues a", font=F("regular", 17), fill=TEXT)
    d.text((776, 446), "SOC 2 report. Software list prices", font=F("regular", 17), fill=TEXT)
    d.text((776, 472), "do not include that fee.", font=F("regular", 17), fill=TEXT)
    caption_bar(d, caption)
    return img


def draw_progress(caption: str) -> Image.Image:
    img, d = new_canvas()
    topbar(d, "Progress and close", "12 / 12")
    head = F("semibold", 28)
    d.text((64, 88), "Progress log", font=head, fill=WHITE)

    rounded(d, (64, 136, 760, 540), 12, (10, 14, 22), BORDER, 1)
    d.text((88, 154), "PROGRESS.md", font=F("mono-med", 14), fill=MUTED)
    d.line((64, 182, 760, 182), fill=BORDER, width=1)
    lines = [
        ("# Progress log", TITLE_MUTED, "mono"),
        ("", TEXT, "mono"),
        ("## 2026-12-06", ACCENT, "mono-med"),
        ("", TEXT, "mono"),
        ("Opened the program as a SOC 2 Type 1", TEXT, "regular"),
        ("readiness effort against the AICPA", TEXT, "regular"),
        ("Trust Services Criteria for Security.", TEXT, "regular"),
        ("", TEXT, "regular"),
        ("No audit has been started or completed.", AMBER, "regular"),
        ("LastSignal is not SOC 2 certified.", AMBER, "regular"),
        ("", TEXT, "regular"),
        ("No compliance platform was purchased.", TEXT, "regular"),
        ("No auditor has been engaged.", TEXT, "regular"),
    ]
    y = 200
    for text, fill, weight in lines:
        fnt = F(weight, 16 if weight.startswith("mono") else 17)
        d.text((88, y), text, font=fnt, fill=fill)
        y += 22 if text else 10

    rounded(d, (788, 136, 1216, 340), 12, PANEL, BORDER, 1)
    d.text((812, 156), "Next", font=F("semibold", 20), fill=WHITE)
    nxt = [
        "System description and scope",
        "Asset and vendor inventories",
        "Adopt the policy pack",
        "Complete the first risk assessment",
    ]
    y = 198
    for i, item in enumerate(nxt, 1):
        d.text((812, y), f"{i}.  {item}", font=F("regular", 16), fill=TEXT)
        y += 30

    rounded(d, (788, 360, 1216, 540), 12, (16, 40, 36), ACCENT, 1)
    d.text((812, 380), "Closing principle", font=F("semibold", 18), fill=ACCENT)
    close_f = F("medium", 18)
    close_lines = wrap(
        d,
        "LastSignal will not claim a SOC 2 report until a licensed CPA firm issues one.",
        close_f,
        380,
    )
    y = 420
    for line in close_lines:
        d.text((812, y), line, font=close_f, fill=WHITE)
        y += 26

    caption_bar(d, caption)
    return img


CONTROL_FILES = [
    "access-control.md",
    "change-management.md",
    "vendor-management.md",
    "incident-response.md",
    "policies.md",
    "risk-assessment.md",
    "asset-inventory.md",
    "security-awareness.md",
    "backup-and-bcp.md",
    "logging.md",
]

SCENES = [
    {
        "id": "01-title",
        "caption": "Type 1 readiness in progress. No audit completed. Not SOC 2 certified.",
        "narration": "This is LastSignal's SOC 2 Type 1 readiness program, the AI security review practice of Phnoni LLC. This is readiness work. No audit has been completed, and LastSignal is not SOC 2 certified.",
        "render": lambda c: draw_title(c),
    },
    {
        "id": "02-type1",
        "caption": "Type 1 examines control design at a point in time, against the Security criteria.",
        "narration": "A Type 1 report examines control design at a point in time, against the A I C P A Trust Services Criteria for Security. Other criteria are out of scope for this first report.",
        "render": lambda c: draw_type1(c),
    },
    {
        "id": "03-repo",
        "caption": "Public repo: README, progress log, license, and control descriptions. Evidence stays private.",
        "narration": "The public repository holds a README, a dated progress log, a license, and one control description for each area. Sensitive evidence is not stored here.",
        "render": lambda c: draw_repo(c),
    },
    {
        "id": "04-framework",
        "caption": "Four core areas, plus the essentials a one-person firm still needs.",
        "narration": "Four core areas lead the program: access control, change management, vendor management, and incident response, plus the essentials a one-person firm still needs.",
        "render": lambda c: draw_framework(c),
    },
    {
        "id": "05-access",
        "caption": "Access control: unique identities, least privilege, MFA, and periodic review.",
        "narration": "Access control: unique identities, least privilege, multi-factor authentication, protected endpoints, and a periodic access review.",
        "render": lambda c: draw_doc(
            c, "05 / 12", "Access control", "docs/controls/access-control.md",
            "CC6  Logical and Physical Access",
            "Limit access to LastSignal systems and data to the people and services that need it, and only for as long as they need it.",
            [
                "Unique identities — no shared admin logins",
                "Least privilege, reviewed on a defined cadence",
                "Multi-factor authentication on privileged access",
                "Protected endpoints and a break-glass path",
            ],
            CONTROL_FILES, "access-control.md",
        ),
    },
    {
        "id": "06-change",
        "caption": "Change management: protected branch, pull-request review, and a deploy log.",
        "narration": "Change management: a protected production branch, pull-request review, a deploy log, and a recorded path for emergency changes.",
        "render": lambda c: draw_doc(
            c, "06 / 12", "Change management", "docs/controls/change-management.md",
            "CC8  Change Management",
            "Make production changes reviewable, traceable, and reversible, even when a single person performs the work.",
            [
                "Protected production branch; no direct unlogged changes",
                "Pull-request review with a written checklist",
                "A dated deploy log, including the result",
                "Emergency changes allowed, then recorded",
            ],
            CONTROL_FILES, "change-management.md",
        ),
    },
    {
        "id": "07-vendor",
        "caption": "Vendor management: inventory, risk tiers, annual review, subservice disclosure.",
        "narration": "Vendor management: an inventory, risk tiers, at least an annual review of high-tier vendors, and disclosure of subservice organizations.",
        "render": lambda c: draw_doc(
            c, "07 / 12", "Vendor management", "docs/controls/vendor-management.md",
            "CC9  Risk Mitigation",
            "Know which third parties support the LastSignal service, understand their risk, and review them on a defined cadence.",
            [
                "A current vendor inventory with a risk tier",
                "Review of high-tier vendors at least annually",
                "Security terms reviewed at onboarding",
                "Subservice organizations disclosed in scope",
            ],
            CONTROL_FILES, "vendor-management.md",
        ),
    },
    {
        "id": "08-incident",
        "caption": "Incident response: written plan, notification rules, log, and a yearly tabletop.",
        "narration": "Incident response: a written plan, severity and notification rules, an incident log, and a yearly tabletop exercise.",
        "render": lambda c: draw_doc(
            c, "08 / 12", "Incident response", "docs/controls/incident-response.md",
            "CC7  System Operations",
            "Detect, contain, investigate, recover from, and learn from security incidents in a way a one-person firm can actually execute.",
            [
                "A written plan, reviewed at least annually",
                "Severity scale and notification decision tree",
                "An incident and near-miss log",
                "A yearly tabletop exercise, with minutes",
            ],
            CONTROL_FILES, "incident-response.md",
        ),
    },
    {
        "id": "09-essentials",
        "caption": "Essentials: policies, risk, inventory, awareness, backups, and logging.",
        "narration": "The essentials complete the Security criteria: adopted policies, a risk register, an asset inventory, awareness training, backups with a restore test, and logging with a review cadence.",
        "render": lambda c: draw_essentials(c),
    },
    {
        "id": "10-evidence",
        "caption": "Evidence is private. Screenshots, exports, and credentials are never committed.",
        "narration": "Evidence stays private. This repository ignores the evidence and private folders. Screenshots, exports, and credentials are never committed.",
        "render": lambda c: draw_evidence(c),
    },
    {
        "id": "11-tools",
        "caption": "Vanta Essentials is recommended, not purchased. No auditor has been engaged.",
        "narration": "When a platform is later approved, the recommended choice is Vanta Essentials, with a Drata quote collected first. No platform has been purchased, and no auditor has been engaged.",
        "render": lambda c: draw_tools(c),
    },
    {
        "id": "12-progress",
        "caption": "Opened December 6, 2026. No SOC 2 report until a licensed CPA firm issues one.",
        "narration": "Work opened on December sixth, twenty twenty-six. Next are the system description, inventories, policies, and the first risk assessment. LastSignal will not claim a SOC 2 report until a licensed CPA firm issues one.",
        "render": lambda c: draw_progress(c),
    },
]


def run(cmd, **kwargs):
    subprocess.run(cmd, check=True, **kwargs)


def probe_duration(path: Path) -> float:
    out = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        text=True,
    ).strip()
    return float(out)


def synthesize(narration: str, dest: Path, length_scale: float) -> None:
    if not (PIPER.exists() and PIPER_MODEL.exists()):
        raise FileNotFoundError("Piper voice is not available")
    env = os.environ.copy()
    # piper binary is next to its shared libraries
    libdir = str(PIPER.parent)
    env["LD_LIBRARY_PATH"] = libdir + ((":" + env["LD_LIBRARY_PATH"]) if env.get("LD_LIBRARY_PATH") else "")
    proc = subprocess.run(
        [
            str(PIPER),
            "--model",
            str(PIPER_MODEL),
            "--output_file",
            str(dest),
            "--length_scale",
            f"{length_scale:.3f}",
        ],
        input=narration + "\n",
        text=True,
        env=env,
        capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr)


def concat_audio(wavs: list[Path], dest: Path) -> None:
    # Pad 0.20s before first, 0.15s between, 0.40s after last; resample to 44.1k stereo
    n = len(wavs)
    parts = []
    filters = []
    # leading silence
    filters.append("anullsrc=r=22050:cl=mono:d=0.20[s0];")
    idx = 1
    inputs = ["-i", str(wavs[0])]
    for i, w in enumerate(wavs[1:], start=1):
        inputs += ["-i", str(w)]
    # chain: s0 + a0 + gap + a1 + ...
    # We'll label inputs [0:a].. and silences generated.
    # Easier: build a filter_complex with atrim silences.
    silence_pre = "anullsrc=r=22050:cl=mono:d=0.20,aformat=sample_fmts=s16:sample_rates=22050:channel_layouts=mono[pre];"
    silence_gap = []
    silence_post = "anullsrc=r=22050:cl=mono:d=0.40,aformat=sample_fmts=s16:sample_rates=22050:channel_layouts=mono[post];"
    for i in range(n - 1):
        silence_gap.append(
            f"anullsrc=r=22050:cl=mono:d=0.15,aformat=sample_fmts=s16:sample_rates=22050:channel_layouts=mono[g{i}];"
        )
    concat_labels = ["[pre]"]
    for i in range(n):
        concat_labels.append(f"[{i}:a]")
        if i < n - 1:
            concat_labels.append(f"[g{i}]")
    concat_labels.append("[post]")
    count = n + 1 + (n - 1) + 1  # clips + pre + gaps + post
    filt = silence_pre + "".join(silence_gap) + silence_post
    filt += "".join(concat_labels) + f"concat=n={count}:v=0:a=1[a0];"
    filt += "[a0]aresample=44100,aformat=sample_fmts=s16:sample_rates=44100:channel_layouts=stereo[a]"
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        *inputs,
        "-filter_complex", filt,
        "-map", "[a]",
        "-c:a", "pcm_s16le",
        str(dest),
    ]
    run(cmd)


def build_video(frames: list[tuple[Path, float]], audio: Path, dest: Path) -> None:
    # concat demuxer with durations
    lst = dest.parent / "concat.txt"
    lines = []
    for path, dur in frames:
        lines.append(f"file '{path}'")
        lines.append(f"duration {dur:.3f}")
    # concat demuxer needs the last file repeated
    lines.append(f"file '{frames[-1][0]}'")
    lst.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "concat", "-safe", "0", "-i", str(lst),
        "-i", str(audio),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-crf", "21", "-preset", "slow", "-r", "30",
        "-c:a", "aac", "-b:a", "96k", "-ac", "2", "-ar", "44100",
        "-movflags", "+faststart",
        "-shortest",
        str(dest),
    ]
    run(cmd)


def main() -> int:
    work = Path(tempfile.mkdtemp(prefix="soc2-demo-"))
    frames_dir = work / "frames"
    audio_dir = work / "audio"
    frames_dir.mkdir()
    audio_dir.mkdir()

    print("Rendering frames…")
    frame_paths = []
    for sc in SCENES:
        img = sc["render"](sc["caption"])
        path = frames_dir / f"{sc['id']}.png"
        img.save(path, "PNG")
        frame_paths.append(path)
        print(" ", path.name)

    has_tts = PIPER.exists() and PIPER_MODEL.exists()
    length_scale = 1.0
    audio_path = work / "narration.wav"
    durations: list[float] = []

    if has_tts:
        print("Synthesizing narration…")
        # First pass
        wavs = []
        for sc in SCENES:
            wav = audio_dir / f"{sc['id']}.wav"
            synthesize(sc["narration"], wav, length_scale)
            wavs.append(wav)
        concat_audio(wavs, audio_path)
        total = probe_duration(audio_path)
        print(f"  first-pass audio {total:.2f}s")
        # Fit into 1:45–2:15 (105–135s). Aim ~120s including pads already in concat.
        if total < 105 or total > 135:
            # scale inversely: new_scale = length_scale * (target / total)
            target = 120.0
            length_scale = max(0.85, min(1.20, length_scale * (target / total)))
            print(f"  adjusting length_scale to {length_scale:.3f}")
            wavs = []
            for sc in SCENES:
                wav = audio_dir / f"{sc['id']}.wav"
                synthesize(sc["narration"], wav, length_scale)
                wavs.append(wav)
            concat_audio(wavs, audio_path)
            total = probe_duration(audio_path)
            print(f"  second-pass audio {total:.2f}s")
        # Per-scene visual duration = wav duration + share of pads
        # pre 0.20, mid 0.15*(n-1), post 0.40
        n = len(SCENES)
        scene_durs = [probe_duration(w) for w in wavs]
        pads = [0.20] + [0.15] * (n - 1)
        # assign pre pad to first, each gap to the following scene start by splitting:
        # frame[i] = (pad before i if i==0 else gap/2 already in previous) + wav + (gap/2 or post)
        for i, sd in enumerate(scene_durs):
            before = 0.20 if i == 0 else 0.075
            after = 0.40 if i == n - 1 else 0.075
            durations.append(sd + before + after)
        # Normalize so sum(durations) == audio duration (floating error)
        drift = total - sum(durations)
        durations[-1] += drift
    else:
        print("Piper not found; building captions-only video with timed holds.")
        # ~2:00 across 12 scenes, weighted a bit longer on title, framework, close
        weights = [1.3, 1.15, 1.2, 1.25, 1.0, 1.0, 1.0, 1.0, 1.2, 1.15, 1.15, 1.4]
        s = sum(weights)
        durations = [w / s * 120.0 for w in weights]
        # silent audio track so the file still has an audio stream
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-f", "lavfi", "-i", f"anullsrc=r=44100:cl=stereo:d={sum(durations):.3f}",
            "-c:a", "pcm_s16le", str(audio_path),
        ])
        has_tts = False

    print("Encoding MP4…")
    tmp_mp4 = work / "out.mp4"
    build_video(list(zip(frame_paths, durations)), audio_path, tmp_mp4)

    # If still slightly outside the window (captions+audio mismatch), we already aimed at 120s.
    dur = probe_duration(tmp_mp4)
    size = tmp_mp4.stat().st_size
    print(f"  duration {dur:.2f}s, size {size / 1_000_000:.2f} MB")

    if size > 15_000_000:
        print("  re-encoding at a higher CRF to stay under 15 MB…")
        smaller = work / "out-small.mp4"
        run([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-i", str(tmp_mp4),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "26", "-preset", "slow",
            "-c:a", "aac", "-b:a", "80k",
            "-movflags", "+faststart",
            str(smaller),
        ])
        tmp_mp4 = smaller
        dur = probe_duration(tmp_mp4)
        size = tmp_mp4.stat().st_size
        print(f"  duration {dur:.2f}s, size {size / 1_000_000:.2f} MB")

    DEMO.mkdir(parents=True, exist_ok=True)
    shutil.copy2(tmp_mp4, OUT_MP4)
    print(f"Wrote {OUT_MP4}")
    print(f"NARRATION={'piper' if PIPER.exists() and PIPER_MODEL.exists() else 'captions-only'}")
    print(f"DURATION={dur:.3f}")
    print(f"BYTES={size}")
    # leave work dir for debugging? clean it
    shutil.rmtree(work, ignore_errors=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
