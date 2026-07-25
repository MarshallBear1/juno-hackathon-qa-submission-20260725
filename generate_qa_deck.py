#!/usr/bin/env python3
"""Generate the harmless Care Quest QA deck used for submission testing."""

from pathlib import Path

from reportlab.lib.colors import Color, HexColor, white
from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas


OUT = Path(__file__).with_name("care-quest-qa-deck.pdf")
PAGE = landscape(A4)
WIDTH, HEIGHT = PAGE

INK = HexColor("#13243E")
NAVY = HexColor("#173C68")
SEA = HexColor("#4FA7D8")
PALE = HexColor("#EEF7F6")
CREAM = HexColor("#FFF9E9")
CORAL = HexColor("#E65F5C")
GOLD = HexColor("#F3C852")
MINT = HexColor("#95D7BF")
SHADOW = Color(0.03, 0.08, 0.14, alpha=0.16)


def pixel_wave(pdf: canvas.Canvas, y: float) -> None:
    pdf.setFillColor(SEA)
    pdf.rect(0, 0, WIDTH, y, stroke=0, fill=1)
    pdf.setStrokeColor(white)
    pdf.setLineWidth(4)
    step = 54
    for x in range(-step, int(WIDTH) + step, step):
        pdf.line(x, y - 24, x + 18, y - 24)
        pdf.line(x + 18, y - 24, x + 26, y - 16)
        pdf.line(x + 26, y - 16, x + 46, y - 16)


def top_label(pdf: canvas.Canvas, text: str, page_number: int) -> None:
    pdf.setFillColor(NAVY)
    pdf.rect(0, HEIGHT - 48, WIDTH, 48, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 12)
    pdf.drawString(34, HEIGHT - 31, text)
    pdf.setFont("Helvetica", 10)
    pdf.drawRightString(WIDTH - 34, HEIGHT - 31, f"QA DECK  /  {page_number} OF 3")


def card(pdf: canvas.Canvas, x: float, y: float, w: float, h: float, title: str, lines: list[str], accent) -> None:
    pdf.setFillColor(SHADOW)
    pdf.roundRect(x + 5, y - 5, w, h, 10, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setStrokeColor(INK)
    pdf.setLineWidth(2)
    pdf.roundRect(x, y, w, h, 10, stroke=1, fill=1)
    pdf.setFillColor(accent)
    pdf.roundRect(x, y + h - 46, w, 46, 10, stroke=0, fill=1)
    pdf.rect(x, y + h - 46, w, 14, stroke=0, fill=1)
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(x + 18, y + h - 30, title)
    pdf.setFont("Helvetica", 12)
    cursor = y + h - 72
    for line in lines:
        pdf.drawString(x + 20, cursor, f"-  {line}")
        cursor -= 24


def draw_companion(pdf: canvas.Canvas, cx: float, cy: float) -> None:
    """Original simple pixel companion; no third-party character art."""
    unit = 12
    pixels = [
        (-2, 2, MINT), (-1, 3, MINT), (0, 3, MINT), (1, 2, MINT),
        (-3, 1, MINT), (-2, 1, MINT), (-1, 1, PALE), (0, 1, PALE), (1, 1, MINT), (2, 1, MINT),
        (-3, 0, MINT), (-2, 0, white), (-1, 0, INK), (0, 0, white), (1, 0, INK), (2, 0, MINT),
        (-2, -1, MINT), (-1, -1, MINT), (0, -1, MINT), (1, -1, MINT),
        (-1, -2, CORAL), (0, -2, CORAL),
    ]
    for px, py, color in pixels:
        pdf.setFillColor(color)
        pdf.rect(cx + px * unit, cy + py * unit, unit, unit, stroke=0, fill=1)


def page_one(pdf: canvas.Canvas) -> None:
    pdf.setFillColor(CREAM)
    pdf.rect(0, 0, WIDTH, HEIGHT, stroke=0, fill=1)
    top_label(pdf, "JUNO HEALTH HACKATHON", 1)
    pixel_wave(pdf, 148)
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica-Bold", 50)
    pdf.drawString(54, HEIGHT - 142, "CARE QUEST")
    pdf.setFillColor(CORAL)
    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(57, HEIGHT - 176, "TEMPORARY END-TO-END QA SUBMISSION")
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica", 16)
    pdf.drawString(58, HEIGHT - 225, "A calm check-in companion for people managing ongoing care.")
    pdf.setFont("Helvetica", 12)
    pdf.drawString(58, HEIGHT - 252, "Original test artwork  -  no attendee data  -  exclude from results")
    draw_companion(pdf, WIDTH - 158, HEIGHT - 205)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(55, 78, "TEST THE PATH, NOT THE PRIZE.")


def page_two(pdf: canvas.Canvas) -> None:
    pdf.setFillColor(PALE)
    pdf.rect(0, 0, WIDTH, HEIGHT, stroke=0, fill=1)
    top_label(pdf, "PROBLEM / MOMENT / OUTCOME", 2)
    gap = 20
    w = (WIDTH - 80 - gap * 2) / 3
    y = 120
    h = 330
    card(pdf, 30, y, w, h, "1  PROBLEM", [
        "Care routines are easy to lose",
        "Long forms add friction",
        "Context gets scattered",
    ], GOLD)
    card(pdf, 30 + w + gap, y, w, h, "2  MOMENT", [
        "A 20-second daily check-in",
        "One clear next step",
        "A calm, legible interface",
    ], MINT)
    card(pdf, 30 + (w + gap) * 2, y, w, h, "3  OUTCOME", [
        "Useful history for the user",
        "Better prepared conversations",
        "No fabricated health claims",
    ], SEA)
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawCentredString(WIDTH / 2, 72, "This content is illustrative QA copy, not a clinical product claim.")


def page_three(pdf: canvas.Canvas) -> None:
    pdf.setFillColor(CREAM)
    pdf.rect(0, 0, WIDTH, HEIGHT, stroke=0, fill=1)
    top_label(pdf, "JUDGE-SIDE VERIFICATION", 3)
    card(pdf, 42, 180, WIDTH - 84, 280, "WHAT THIS FIXTURE PROVES", [
        "GitHub repository validation reaches a real public repository",
        "Video and deck links render as honest external evidence",
        "Only authorized judges can read and persist a score",
        "Refresh keeps server truth; cleanup removes every temporary row",
        "No sponsor credential or attendee secret appears in the client",
    ], GOLD)
    pdf.setFillColor(CORAL)
    pdf.roundRect(42, 92, WIDTH - 84, 54, 8, stroke=0, fill=1)
    pdf.setFillColor(white)
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawCentredString(WIDTH / 2, 113, "QA ONLY - DO NOT INCLUDE IN EVENT RESULTS")
    pdf.setFillColor(INK)
    pdf.setFont("Helvetica", 10)
    pdf.drawCentredString(WIDTH / 2, 56, "Generated deterministically from generate_qa_deck.py")


def main() -> None:
    pdf = canvas.Canvas(str(OUT), pagesize=PAGE, pageCompression=1)
    pdf.setTitle("Care Quest - temporary Juno Hackathon QA deck")
    pdf.setAuthor("Juno Hackathon QA")
    for draw_page in (page_one, page_two, page_three):
        draw_page(pdf)
        pdf.showPage()
    pdf.save()
    print(OUT)


if __name__ == "__main__":
    main()
