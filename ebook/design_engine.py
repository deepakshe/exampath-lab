import os
import math
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle

PAGE_W, PAGE_H = A4  # 595.28 x 841.89 pt
MARGIN_X = 44
CONTENT_W = PAGE_W - 2 * MARGIN_X  # 507.28 pt
TOP_Y = PAGE_H - 62
BOTTOM_LIMIT = 52

# Color System — Modern Light Editorial + Dark Chapters
C_PAPER = HexColor("#FAF8F4")
C_CARD = HexColor("#FFFFFF")
C_CARD_ALT = HexColor("#F3F0EA")
C_BORDER = HexColor("#E3DFD7")
C_INK = HexColor("#11131C")
C_SLATE = HexColor("#464E62")
C_MUTED = HexColor("#7A8296")

C_DARK_BG = HexColor("#0A0C18")
C_DARK_CARD = HexColor("#13172B")
C_DARK_BORDER = HexColor("#252B4A")
C_IVORY = HexColor("#FAF8F4")
C_DARK_SUB = HexColor("#B2B9D4")

C_COBALT = HexColor("#4338CA")
C_COBALT_LIGHT = HexColor("#EEF2FF")
C_COBALT_BORDER = HexColor("#C7D2FE")

C_VIOLET = HexColor("#7C3AED")
C_VIOLET_LIGHT = HexColor("#F5F3FF")
C_VIOLET_BRIGHT = HexColor("#A78BFA")

C_ROSE = HexColor("#E11D48")
C_ROSE_LIGHT = HexColor("#FFF1F2")
C_ROSE_BORDER = HexColor("#FECDD3")

C_EMERALD = HexColor("#059669")
C_EMERALD_LIGHT = HexColor("#ECFDF5")
C_EMERALD_BORDER = HexColor("#A7F3D0")

C_GOLD = HexColor("#D97706")
C_GOLD_BRIGHT = HexColor("#FBBF24")
C_GOLD_LIGHT = HexColor("#FFFBEB")
C_GOLD_BORDER = HexColor("#FDE68A")


def register_fonts(font_dir="/home/user/exampath-lab/ebook/fonts"):
    mapping = {
        "SG-Medium": "SpaceGrotesk-Medium.ttf",
        "SG-Bold": "SpaceGrotesk-Bold.ttf",
        "PJS-Regular": "PlusJakartaSans-Regular.ttf",
        "PJS-Medium": "PlusJakartaSans-Medium.ttf",
        "PJS-SemiBold": "PlusJakartaSans-SemiBold.ttf",
        "PJS-Bold": "PlusJakartaSans-Bold.ttf",
        "PJS-ExtraBold": "PlusJakartaSans-ExtraBold.ttf",
        "PJS-Italic": "PlusJakartaSans-Italic.ttf",
        "PJS-SemiBoldItalic": "PlusJakartaSans-SemiBoldItalic.ttf",
        "JBM-Medium": "JetBrainsMono-Medium.ttf",
        "JBM-Bold": "JetBrainsMono-Bold.ttf",
        "PD-Bold": "PlayfairDisplay-Bold.ttf",
        "PD-BoldItalic": "PlayfairDisplay-BoldItalic.ttf",
    }
    for name, fn in mapping.items():
        pdfmetrics.registerFont(TTFont(name, os.path.join(font_dir, fn)))


def make_style(name, font="PJS-Regular", size=10.0, leading=14.8, color=C_INK, space_after=0, align=0):
    return ParagraphStyle(
        name=name,
        fontName=font,
        fontSize=size,
        leading=leading,
        textColor=color,
        spaceAfter=space_after,
        alignment=align,
    )


def draw_para(c, text, x, y_top, width, style):
    """Draws rich HTML-lite Paragraph from top y_top downward and returns new y_top."""
    p = Paragraph(text, style)
    _, h = p.wrap(width, 1200)
    p.drawOn(c, x, y_top - h)
    return y_top - h


def measure_para(text, width, style):
    p = Paragraph(text, style)
    _, h = p.wrap(width, 1200)
    return h


class BookBuilder:
    def __init__(self, out_path, author_label="2026 GEN-Z ULTIMATE EDITION", img_dir="/tmp/ebook-build/jpg"):
        register_fonts()
        self.out_path = out_path
        self.author_label = author_label
        self.img_dir = img_dir
        self.c = canvas.Canvas(out_path, pagesize=A4)
        self.c.setTitle("UNPLAYABLE: The Dark Psychology & Aura Playbook (2026 Ultimate Gen-Z Edition)")
        self.c.setAuthor(author_label)
        self.c.setSubject("Dark Psychology, Manipulation Defense, Body Language, Frame Control & Digital Boundaries")
        self.page_num = 0
        self.toc_entries = []

        # Reusable styles
        self.s_body = make_style("body", "PJS-Regular", 9.7, 14.6, C_SLATE)
        self.s_body_dark = make_style("body_dark", "PJS-Regular", 10.0, 15.2, C_DARK_SUB)
        self.s_lead = make_style("lead", "PJS-Medium", 10.7, 16.0, C_INK)
        self.s_h2 = make_style("h2", "SG-Bold", 18.5, 22.5, C_INK)
        self.s_h3 = make_style("h3", "SG-Bold", 12.2, 16.0, C_INK)
        self.s_small = make_style("small", "PJS-Regular", 8.6, 12.6, C_SLATE)
        self.s_small_ink = make_style("small_ink", "PJS-Medium", 8.8, 12.8, C_INK)
        self.s_card_dark = make_style("card_dark", "PJS-Regular", 9.1, 13.6, HexColor("#D5DCFA"))

    def img(self, filename):
        return os.path.join(self.img_dir, filename)

    def _next_page(self):
        if self.page_num > 0:
            self.c.showPage()
        self.page_num += 1

    # ---------------- PAGE CHROME ----------------
    def start_light_page(self, chapter_tag, section_tag):
        self._next_page()
        c = self.c
        c.setFillColor(C_PAPER)
        c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

        # Subtle left accent spine bar
        c.setFillColor(C_COBALT)
        c.rect(0, PAGE_H - 4, PAGE_W * 0.62, 4, fill=1, stroke=0)
        c.setFillColor(C_VIOLET)
        c.rect(PAGE_W * 0.62, PAGE_H - 4, PAGE_W * 0.38, 4, fill=1, stroke=0)

        # Running Header
        c.setFont("JBM-Bold", 7.3)
        c.setFillColor(C_COBALT)
        c.drawString(MARGIN_X, PAGE_H - 34, chapter_tag.upper())

        c.setFont("PJS-Medium", 7.5)
        c.setFillColor(C_MUTED)
        c.drawRightString(PAGE_W - MARGIN_X, PAGE_H - 34, section_tag.upper())

        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.75)
        c.line(MARGIN_X, PAGE_H - 43, PAGE_W - MARGIN_X, PAGE_H - 43)

        # Running Footer
        c.setStrokeColor(C_BORDER)
        c.line(MARGIN_X, 38, PAGE_W - MARGIN_X, 38)

        c.setFont("PJS-Medium", 7.3)
        c.setFillColor(C_MUTED)
        c.drawString(MARGIN_X, 23, f"UNPLAYABLE  •  {self.author_label}")

        # Page number pill
        pg_str = f"{self.page_num:02d}"
        c.setFillColor(C_INK)
        c.roundRect(PAGE_W - MARGIN_X - 26, 18, 26, 14, 7, fill=1, stroke=0)
        c.setFont("JBM-Bold", 7.5)
        c.setFillColor(C_PAPER)
        c.drawCentredString(PAGE_W - MARGIN_X - 13, 22.3, pg_str)

        return PAGE_H - 62

    def start_dark_page(self, footer_tag="UNPLAYABLE  •  PSYCHOLOGICAL SOVEREIGNTY"):
        self._next_page()
        c = self.c
        c.setFillColor(C_DARK_BG)
        c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

        # Top neon dual bar
        c.setFillColor(C_VIOLET)
        c.rect(0, PAGE_H - 4, PAGE_W * 0.5, 4, fill=1, stroke=0)
        c.setFillColor(C_COBALT)
        c.rect(PAGE_W * 0.5, PAGE_H - 4, PAGE_W * 0.5, 4, fill=1, stroke=0)

        # Subtle footer
        c.setStrokeColor(C_DARK_BORDER)
        c.setLineWidth(0.7)
        c.line(MARGIN_X, 38, PAGE_W - MARGIN_X, 38)
        c.setFont("JBM-Medium", 7.2)
        c.setFillColor(HexColor("#69739B"))
        c.drawString(MARGIN_X, 23, footer_tag)

        pg_str = f"{self.page_num:02d}"
        c.setFillColor(C_VIOLET)
        c.roundRect(PAGE_W - MARGIN_X - 26, 18, 26, 14, 7, fill=1, stroke=0)
        c.setFont("JBM-Bold", 7.5)
        c.setFillColor(C_IVORY)
        c.drawCentredString(PAGE_W - MARGIN_X - 13, 22.3, pg_str)

        return PAGE_H - 58

    # ---------------- COVER PAGE ----------------
    def draw_front_cover(self):
        self._next_page()
        c = self.c
        c.drawImage(self.img("cover_ready.jpg"), 0, 0, width=PAGE_W, height=PAGE_H, preserveAspectRatio=False)

        # Top Kicker Pill
        pill_w = 340
        pill_x = (PAGE_W - pill_w) / 2
        c.setFillColor(HexColor("#171A33"))
        c.setStrokeColor(C_VIOLET_BRIGHT)
        c.setLineWidth(0.9)
        c.roundRect(pill_x, PAGE_H - 46, pill_w, 22, 11, fill=1, stroke=1)
        c.setFont("JBM-Bold", 7.6)
        c.setFillColor(C_GOLD_BRIGHT)
        c.drawCentredString(PAGE_W / 2, PAGE_H - 37.8, "2026 ULTIMATE GEN-Z EDITION  •  10-MODULE PLAYBOOK")

        # Hero Title Stack at Top
        c.setFont("SG-Bold", 54)
        c.setFillColor(C_IVORY)
        c.drawCentredString(PAGE_W / 2, PAGE_H - 102, "UNPLAYABLE")

        # Subtitle Ribbon
        c.setFont("SG-Bold", 14.8)
        c.setFillColor(C_VIOLET_BRIGHT)
        c.drawCentredString(PAGE_W / 2, PAGE_H - 125, "DARK PSYCHOLOGY, AURA & MANIPULATION DEFENSE")

        # Gold thin divider
        c.setStrokeColor(C_GOLD_BRIGHT)
        c.setLineWidth(1.4)
        c.line(PAGE_W / 2 - 48, PAGE_H - 137, PAGE_W / 2 + 48, PAGE_H - 137)

        # Gold Bestseller Circular Seal on Right
        sx, sy = PAGE_W - 86, PAGE_H - 228
        c.setFillColor(HexColor("#12152A"))
        c.setStrokeColor(C_GOLD_BRIGHT)
        c.setLineWidth(1.5)
        c.circle(sx, sy, 37, fill=1, stroke=1)
        c.setLineWidth(0.6)
        c.circle(sx, sy, 32, fill=0, stroke=1)
        c.setFont("JBM-Bold", 6.5)
        c.setFillColor(C_GOLD_BRIGHT)
        c.drawCentredString(sx, sy + 12, "GEN-Z")
        c.setFont("SG-Bold", 9.0)
        c.setFillColor(C_IVORY)
        c.drawCentredString(sx, sy + 0.5, "FIELD")
        c.drawCentredString(sx, sy - 9.5, "MANUAL")
        c.setFont("JBM-Bold", 6.0)
        c.setFillColor(C_VIOLET_BRIGHT)
        c.drawCentredString(sx, sy - 20, "VERIFIED")

        # Bottom Typography Block over dark vignette
        hook_style = make_style("cov_hook", "PJS-Medium", 11.2, 16.8, HexColor("#E2E6F8"), align=1)
        draw_para(
            c,
            "How to Read Anyone in 60 Seconds, Decode Toxic Situationships &amp; Clout Games, "
            "Hold Unshakeable Frame &amp; <b>Never Get Played Again.</b>",
            MARGIN_X + 20,
            154,
            CONTENT_W - 40,
            hook_style,
        )

        # 4 Feature Pills Row
        pills = ["60-SEC BODY READS", "50+ EXACT SCRIPTS", "REAL DM FORENSICS", "30-DAY WORKBOOK"]
        gap = 8
        pw = (CONTENT_W - 3 * gap) / 4
        for i, label in enumerate(pills):
            px = MARGIN_X + i * (pw + gap)
            c.setFillColor(HexColor("#141830"))
            c.setStrokeColor(HexColor("#333C6B"))
            c.setLineWidth(0.8)
            c.roundRect(px, 68, pw, 22, 6, fill=1, stroke=1)
            c.setFont("JBM-Bold", 6.9)
            c.setFillColor(C_IVORY)
            c.drawCentredString(px + pw / 2, 76.5, label)

        # Bottom Author / Edition Credit Bar
        c.setStrokeColor(HexColor("#262D52"))
        c.setLineWidth(0.7)
        c.line(MARGIN_X, 50, PAGE_W - MARGIN_X, 50)
        c.setFont("JBM-Bold", 7.8)
        c.setFillColor(C_GOLD_BRIGHT)
        c.drawString(MARGIN_X, 32, self.author_label)
        c.setFillColor(HexColor("#9BA4C9"))
        c.drawRightString(PAGE_W - MARGIN_X, 32, "PSYCHOLOGY  •  SELF-MASTERY  •  SOCIAL DYNAMICS")

    # ---------------- CHAPTER OPENER (DARK SPREAD) ----------------
    def draw_chapter_opener(self, ch_num, part_label, title, subtitle, art_file, takeaways):
        y = self.start_dark_page(f"CHAPTER {ch_num:02d}  •  {part_label.upper()}")
        self.toc_entries.append((ch_num, part_label, title, self.page_num))
        c = self.c

        # Kicker badge
        badge_txt = f"CHAPTER {ch_num:02d}   //   {part_label.upper()}"
        c.setFillColor(HexColor("#191D38"))
        c.setStrokeColor(C_VIOLET)
        c.setLineWidth(0.9)
        bw = max(195, len(badge_txt) * 5.2 + 24)
        c.roundRect(MARGIN_X, y - 20, bw, 22, 11, fill=1, stroke=1)
        c.setFont("JBM-Bold", 7.6)
        c.setFillColor(C_VIOLET_BRIGHT)
        c.drawString(MARGIN_X + 12, y - 11.8, badge_txt)
        y -= 34

        # Chapter Display Title
        st_title = make_style("ch_title", "SG-Bold", 27.5, 32.0, C_IVORY)
        y = draw_para(c, title, MARGIN_X, y, CONTENT_W, st_title) - 10

        # Subtitle / Core Thesis
        st_sub = make_style("ch_sub", "PJS-Regular", 10.8, 16.2, C_DARK_SUB)
        y = draw_para(c, subtitle, MARGIN_X, y, CONTENT_W, st_sub) - 18

        # Framed Wide Custom Artwork
        art_h = 262
        c.saveState()
        p = c.beginPath()
        p.roundRect(MARGIN_X, y - art_h, CONTENT_W, art_h, 12)
        c.clipPath(p, stroke=0)
        c.drawImage(self.img(art_file), MARGIN_X, y - art_h, width=CONTENT_W, height=art_h, preserveAspectRatio=False)
        c.restoreState()

        c.setStrokeColor(HexColor("#313A68"))
        c.setLineWidth(1.1)
        c.roundRect(MARGIN_X, y - art_h, CONTENT_W, art_h, 12, fill=0, stroke=1)
        y -= art_h + 22

        # "IN THIS MODULE YOU WILL UNLOCK" Header
        c.setFont("JBM-Bold", 8.0)
        c.setFillColor(C_GOLD_BRIGHT)
        c.drawString(MARGIN_X, y, "WHAT YOU WILL MASTER IN THIS CHAPTER")
        y -= 12

        # 3 Bento Cards at Bottom
        gap = 10
        cw = (CONTENT_W - 2 * gap) / 3
        card_h = max(128, y - 56)
        card_h = min(card_h, 152)
        for i, (kicker, head, desc) in enumerate(takeaways):
            cx = MARGIN_X + i * (cw + gap)
            c.setFillColor(C_DARK_CARD)
            c.setStrokeColor(C_DARK_BORDER)
            c.setLineWidth(0.9)
            c.roundRect(cx, y - card_h, cw, card_h, 9, fill=1, stroke=1)

            # Top accent bar inside card
            acc = [C_COBALT, C_VIOLET, C_GOLD_BRIGHT][i % 3]
            c.setFillColor(acc)
            c.roundRect(cx + 12, y - 16, 26, 3.5, 1.7, fill=1, stroke=0)

            c.setFont("JBM-Bold", 7.2)
            c.setFillColor(acc if i == 2 else C_VIOLET_BRIGHT)
            c.drawString(cx + 12, y - 30, kicker.upper())

            sh = make_style(f"tkh{i}", "SG-Bold", 10.4, 13.5, C_IVORY)
            cy = draw_para(c, head, cx + 12, y - 36, cw - 24, sh) - 5
            sd = make_style(f"tkd{i}", "PJS-Regular", 8.4, 12.2, C_DARK_SUB)
            draw_para(c, desc, cx + 12, cy, cw - 24, sd)

    # ---------------- REUSABLE EDITORIAL BLOCKS ----------------
    def section_heading(self, y, kicker, title, intro=None):
        c = self.c
        c.setFont("JBM-Bold", 7.8)
        c.setFillColor(C_COBALT)
        c.drawString(MARGIN_X, y, kicker.upper())
        y -= 6
        y = draw_para(c, title, MARGIN_X, y, CONTENT_W, self.s_h2) - 6
        if intro:
            y = draw_para(c, intro, MARGIN_X, y, CONTENT_W, self.s_lead) - 10
        return y

    def concept_card(self, y, num_badge, title, body, red_flag=None, counter_move=None, accent=C_COBALT):
        """Draws a clean white editorial card with optional Red-Flag & Counter-Move footer pills."""
        c = self.c
        inner_w = CONTENT_W - 32
        s_t = make_style("cct", "SG-Bold", 11.6, 15.0, C_INK)
        s_b = make_style("ccb", "PJS-Regular", 9.3, 13.8, C_SLATE)
        s_sub = make_style("ccs", "PJS-Medium", 8.5, 12.4, C_INK)

        h_t = measure_para(title, inner_w - 34, s_t)
        h_b = measure_para(body, inner_w, s_b)
        extra_h = 0
        if red_flag and counter_move:
            col_w = (inner_w - 10) / 2 - 16
            h_rf = measure_para(f"<b>RED FLAG:</b> {red_flag}", col_w, s_sub)
            h_cm = measure_para(f"<b>COUNTER-PLAY:</b> {counter_move}", col_w, s_sub)
            box_h = max(h_rf, h_cm) + 14
            extra_h = box_h + 10
        elif red_flag:
            h_rf = measure_para(f"<b>RED FLAG:</b> {red_flag}", inner_w - 20, s_sub)
            box_h = h_rf + 14
            extra_h = box_h + 10

        total_h = 14 + max(20, h_t) + 6 + h_b + extra_h + 13

        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.85)
        c.roundRect(MARGIN_X, y - total_h, CONTENT_W, total_h, 9, fill=1, stroke=1)

        # Left vertical accent strip
        c.setFillColor(accent)
        c.roundRect(MARGIN_X, y - total_h, 4.5, total_h, 2.2, fill=1, stroke=0)

        # Number badge
        c.setFillColor(accent)
        c.roundRect(MARGIN_X + 14, y - 30, 24, 18, 5, fill=1, stroke=0)
        c.setFont("JBM-Bold", 8.2)
        c.setFillColor(C_IVORY)
        c.drawCentredString(MARGIN_X + 26, y - 24, num_badge)

        cy = draw_para(c, title, MARGIN_X + 45, y - 13, inner_w - 34, s_t)
        cy = min(cy, y - 31) - 5
        cy = draw_para(c, body, MARGIN_X + 16, cy, inner_w, s_b) - 8

        if red_flag and counter_move:
            col_w_box = (inner_w - 10) / 2
            # Red flag mini-box
            c.setFillColor(C_ROSE_LIGHT)
            c.setStrokeColor(C_ROSE_BORDER)
            c.setLineWidth(0.7)
            c.roundRect(MARGIN_X + 16, cy - box_h, col_w_box, box_h, 6, fill=1, stroke=1)
            s_rf = make_style("srf", "PJS-Regular", 8.3, 12.0, HexColor("#881337"))
            draw_para(c, f"<b>RED FLAG:</b> {red_flag}", MARGIN_X + 24, cy - 7, col_w_box - 16, s_rf)

            # Counter-move mini-box
            rx = MARGIN_X + 16 + col_w_box + 10
            c.setFillColor(C_EMERALD_LIGHT)
            c.setStrokeColor(C_EMERALD_BORDER)
            c.roundRect(rx, cy - box_h, col_w_box, box_h, 6, fill=1, stroke=1)
            s_cm = make_style("scm", "PJS-Regular", 8.3, 12.0, HexColor("#064E3B"))
            draw_para(c, f"<b>HIGH-AURA MOVE:</b> {counter_move}", rx + 8, cy - 7, col_w_box - 16, s_cm)
        elif red_flag:
            c.setFillColor(C_ROSE_LIGHT)
            c.setStrokeColor(C_ROSE_BORDER)
            c.roundRect(MARGIN_X + 16, cy - box_h, inner_w, box_h, 6, fill=1, stroke=1)
            s_rf = make_style("srf1", "PJS-Regular", 8.4, 12.2, HexColor("#881337"))
            draw_para(c, f"<b>SIGNAL TO WATCH:</b> {red_flag}", MARGIN_X + 24, cy - 7, inner_w - 16, s_rf)

        return y - total_h - 10

    def midnight_callout(self, y, kicker, title, body, accent=C_VIOLET_BRIGHT):
        """High-contrast Midnight Obsidian callout box on light cream editorial page."""
        c = self.c
        inner_w = CONTENT_W - 36
        st_t = make_style("mct", "SG-Bold", 11.4, 15.0, C_IVORY)
        st_b = make_style("mcb", "PJS-Regular", 9.1, 13.8, HexColor("#D7DDF8"))
        ht = measure_para(title, inner_w, st_t)
        hb = measure_para(body, inner_w, st_b)
        box_h = 26 + ht + 5 + hb + 13

        c.setFillColor(C_DARK_CARD)
        c.setStrokeColor(C_DARK_BORDER)
        c.setLineWidth(1.0)
        c.roundRect(MARGIN_X, y - box_h, CONTENT_W, box_h, 10, fill=1, stroke=1)

        c.setFillColor(C_VIOLET)
        c.roundRect(MARGIN_X, y - box_h, 5, box_h, 2.5, fill=1, stroke=0)

        c.setFont("JBM-Bold", 7.4)
        c.setFillColor(accent)
        c.drawString(MARGIN_X + 18, y - 17, kicker.upper())

        cy = draw_para(c, title, MARGIN_X + 18, y - 23, inner_w, st_t) - 4
        draw_para(c, body, MARGIN_X + 18, cy, inner_w, st_b)
        return y - box_h - 11

    def dm_forensics_card(self, y, header_label, handle_name, messages, forensic_note):
        """
        Draws a modern Gen-Z IG/WhatsApp DM thread card!
        messages: list of tuples (sender_type, bubble_text, meta_tag)
          sender_type: 'them' (left dark-slate/rose-tinted bubble) or 'you' (right cobalt high-aura bubble)
        """
        c = self.c
        bubble_max_w = CONTENT_W * 0.66
        s_them = make_style("dm_t", "PJS-Regular", 8.9, 13.0, C_INK)
        s_you = make_style("dm_y", "PJS-Medium", 8.9, 13.0, C_IVORY)
        s_note = make_style("dm_n", "PJS-Regular", 8.5, 12.6, HexColor("#312E81"))

        # Measure bubbles
        b_heights = []
        for who, txt, meta in messages:
            st = s_them if who == "them" else s_you
            bh = measure_para(txt, bubble_max_w - 22, st) + 14
            b_heights.append(bh + (12 if meta else 4))

        note_h = measure_para(f"<b>WHY THIS WINS:</b> {forensic_note}", CONTENT_W - 44, s_note) + 14
        total_h = 32 + sum(b_heights) + 8 + note_h + 12

        # Outer phone-card container
        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(1.0)
        c.roundRect(MARGIN_X, y - total_h, CONTENT_W, total_h, 11, fill=1, stroke=1)

        # Top DM Header bar
        c.setFillColor(HexColor("#13172B"))
        c.roundRect(MARGIN_X, y - 26, CONTENT_W, 26, 11, fill=1, stroke=0)
        c.rect(MARGIN_X, y - 26, CONTENT_W, 12, fill=1, stroke=0)

        # Traffic dots + Handle
        c.setFillColor(C_ROSE)
        c.circle(MARGIN_X + 16, y - 13, 3.2, fill=1, stroke=0)
        c.setFillColor(C_GOLD_BRIGHT)
        c.circle(MARGIN_X + 26, y - 13, 3.2, fill=1, stroke=0)
        c.setFillColor(C_EMERALD)
        c.circle(MARGIN_X + 36, y - 13, 3.2, fill=1, stroke=0)

        c.setFont("JBM-Bold", 7.5)
        c.setFillColor(C_VIOLET_BRIGHT)
        c.drawString(MARGIN_X + 50, y - 15.8, header_label.upper())
        c.setFont("PJS-Medium", 7.5)
        c.setFillColor(HexColor("#9CA6CC"))
        c.drawRightString(PAGE_W - MARGIN_X - 14, y - 15.8, handle_name)

        cy = y - 35
        for (who, txt, meta), bh_slot in zip(messages, b_heights):
            st = s_them if who == "them" else s_you
            txt_h = measure_para(txt, bubble_max_w - 22, st)
            box_h = txt_h + 13
            if who == "them":
                bx = MARGIN_X + 16
                c.setFillColor(HexColor("#F3F4F8"))
                c.setStrokeColor(HexColor("#D8DCE8"))
                c.setLineWidth(0.7)
                c.roundRect(bx, cy - box_h, bubble_max_w, box_h, 8, fill=1, stroke=1)
                draw_para(c, txt, bx + 11, cy - 6.5, bubble_max_w - 22, st)
                if meta:
                    c.setFont("JBM-Medium", 6.8)
                    c.setFillColor(C_ROSE)
                    c.drawString(bx + 4, cy - box_h - 9.5, meta)
            else:
                bx = PAGE_W - MARGIN_X - 16 - bubble_max_w
                c.setFillColor(C_COBALT)
                c.roundRect(bx, cy - box_h, bubble_max_w, box_h, 8, fill=1, stroke=0)
                draw_para(c, txt, bx + 11, cy - 6.5, bubble_max_w - 22, st)
                if meta:
                    c.setFont("JBM-Medium", 6.8)
                    c.setFillColor(C_EMERALD)
                    c.drawRightString(PAGE_W - MARGIN_X - 18, cy - box_h - 9.5, meta)
            cy -= bh_slot

        # Forensic footer strip
        c.setFillColor(C_COBALT_LIGHT)
        c.setStrokeColor(C_COBALT_BORDER)
        c.setLineWidth(0.75)
        c.roundRect(MARGIN_X + 14, cy - note_h - 2, CONTENT_W - 28, note_h, 7, fill=1, stroke=1)
        draw_para(c, f"<b>PSYCHOLOGICAL BREAKDOWN:</b> {forensic_note}", MARGIN_X + 22, cy - 8, CONTENT_W - 44, s_note)

        return y - total_h - 11

    def comparison_table(self, y, headers, rows, col_ratios=None):
        """Modern clean editorial matrix table with dark header & zebra rows."""
        c = self.c
        ncols = len(headers)
        if not col_ratios:
            col_ratios = [1.0 / ncols] * ncols
        col_ws = [CONTENT_W * r for r in col_ratios]

        s_th = make_style("th", "JBM-Bold", 7.8, 11.0, C_IVORY)
        s_td0 = make_style("td0", "PJS-Bold", 8.7, 12.8, C_INK)
        s_td = make_style("td", "PJS-Regular", 8.6, 12.8, C_SLATE)

        hdr_h = 24
        c.setFillColor(HexColor("#13172B"))
        c.roundRect(MARGIN_X, y - hdr_h, CONTENT_W, hdr_h, 7, fill=1, stroke=0)
        c.rect(MARGIN_X, y - hdr_h, CONTENT_W, 8, fill=1, stroke=0)

        cx = MARGIN_X
        for i, htxt in enumerate(headers):
            draw_para(c, htxt.upper(), cx + 10, y - 6.5, col_ws[i] - 16, s_th)
            cx += col_ws[i]

        cy = y - hdr_h
        for r_idx, row in enumerate(rows):
            cell_hs = []
            for i, cell in enumerate(row):
                st = s_td0 if i == 0 else s_td
                cell_hs.append(measure_para(cell, col_ws[i] - 18, st))
            rh = max(cell_hs) + 13
            bg = C_CARD if r_idx % 2 == 0 else C_CARD_ALT
            c.setFillColor(bg)
            c.setStrokeColor(C_BORDER)
            c.setLineWidth(0.6)
            c.rect(MARGIN_X, cy - rh, CONTENT_W, rh, fill=1, stroke=1)

            cx = MARGIN_X
            for i, cell in enumerate(row):
                st = s_td0 if i == 0 else s_td
                draw_para(c, cell, cx + 10, cy - 6.5, col_ws[i] - 18, st)
                if i > 0:
                    c.setStrokeColor(C_BORDER)
                    c.line(cx, cy, cx, cy - rh)
                cx += col_ws[i]
            cy -= rh

        return cy - 11

    def script_pair_card(self, y, situation, trap_reply, power_script, why_works):
        """Side-by-side Low-Frame Trap vs Word-for-Word High-Aura Script card."""
        c = self.c
        col_w = (CONTENT_W - 34) / 2
        s_trap = make_style("spt", "PJS-Italic", 8.7, 12.8, HexColor("#881337"))
        s_pow = make_style("spp", "PJS-SemiBold", 9.0, 13.2, HexColor("#064E3B"))
        s_why = make_style("spw", "PJS-Regular", 8.3, 12.2, C_SLATE)

        ht = measure_para(f'"{trap_reply}"', col_w - 16, s_trap) + 22
        hp = measure_para(f'"{power_script}"', col_w - 16, s_pow) + 22
        mid_h = max(ht, hp)
        hw = measure_para(f"<b>Mechanism:</b> {why_works}", CONTENT_W - 28, s_why)
        total_h = 26 + mid_h + 7 + hw + 11

        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.85)
        c.roundRect(MARGIN_X, y - total_h, CONTENT_W, total_h, 9, fill=1, stroke=1)

        c.setFont("JBM-Bold", 7.8)
        c.setFillColor(C_COBALT)
        c.drawString(MARGIN_X + 14, y - 17, f"SCENARIO  //  {situation.upper()}")

        top_boxes = y - 24
        # Left: Low-Frame Trap
        lx = MARGIN_X + 12
        c.setFillColor(C_ROSE_LIGHT)
        c.setStrokeColor(C_ROSE_BORDER)
        c.setLineWidth(0.7)
        c.roundRect(lx, top_boxes - mid_h, col_w, mid_h, 6, fill=1, stroke=1)
        c.setFont("JBM-Bold", 6.9)
        c.setFillColor(C_ROSE)
        c.drawString(lx + 8, top_boxes - 12, "LOW-AURA TRAP (DON'T SAY)")
        draw_para(c, f'"{trap_reply}"', lx + 8, top_boxes - 18, col_w - 16, s_trap)

        # Right: High-Aura Script
        rx = lx + col_w + 10
        c.setFillColor(C_EMERALD_LIGHT)
        c.setStrokeColor(C_EMERALD_BORDER)
        c.roundRect(rx, top_boxes - mid_h, col_w, mid_h, 6, fill=1, stroke=1)
        c.setFont("JBM-Bold", 6.9)
        c.setFillColor(C_EMERALD)
        c.drawString(rx + 8, top_boxes - 12, "EXACT HIGH-FRAME SCRIPT")
        draw_para(c, f'"{power_script}"', rx + 8, top_boxes - 18, col_w - 16, s_pow)

        draw_para(c, f"<b>Mechanism:</b> {why_works}", MARGIN_X + 14, top_boxes - mid_h - 6, CONTENT_W - 28, s_why)
        return y - total_h - 9

    def two_col_bento(self, y, cards):
        """Draws 2 side-by-side Bento cards from [(kicker, title, body, accent_color), ...]."""
        c = self.c
        cw = (CONTENT_W - 12) / 2
        s_t = make_style("bt2t", "SG-Bold", 10.8, 14.0, C_INK)
        s_b = make_style("bt2b", "PJS-Regular", 8.8, 13.2, C_SLATE)

        hs = []
        for kicker, title, body, acc in cards:
            h = 26 + measure_para(title, cw - 24, s_t) + 5 + measure_para(body, cw - 24, s_b) + 12
            hs.append(h)
        bh = max(hs)

        for i, (kicker, title, body, acc) in enumerate(cards):
            bx = MARGIN_X + i * (cw + 12)
            c.setFillColor(C_CARD)
            c.setStrokeColor(C_BORDER)
            c.setLineWidth(0.85)
            c.roundRect(bx, y - bh, cw, bh, 9, fill=1, stroke=1)
            c.setFillColor(acc)
            c.rect(bx + 12, y - 5, 36, 3.5, fill=1, stroke=0)
            c.setFont("JBM-Bold", 7.2)
            c.setFillColor(acc)
            c.drawString(bx + 12, y - 19, kicker.upper())
            cy = draw_para(c, title, bx + 12, y - 25, cw - 24, s_t) - 4
            draw_para(c, body, bx + 12, cy, cw - 24, s_b)

        return y - bh - 10

    def checklist_card(self, y, title, subtitle, items, accent=C_COBALT):
        """Interactive printable/digital self-audit checklist card."""
        c = self.c
        s_it = make_style("chk", "PJS-Regular", 9.0, 13.4, C_INK)
        item_hs = [measure_para(it, CONTENT_W - 54, s_it) + 7 for it in items]
        sub_h = measure_para(subtitle, CONTENT_W - 32, self.s_small) + 8 if subtitle else 0
        total_h = 30 + sub_h + sum(item_hs) + 10

        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.9)
        c.roundRect(MARGIN_X, y - total_h, CONTENT_W, total_h, 10, fill=1, stroke=1)

        c.setFont("SG-Bold", 12.0)
        c.setFillColor(C_INK)
        c.drawString(MARGIN_X + 16, y - 21, title)

        cy = y - 28
        if subtitle:
            cy = draw_para(c, subtitle, MARGIN_X + 16, cy, CONTENT_W - 32, self.s_small) - 8

        for it, ih in zip(items, item_hs):
            # Checkbox square
            c.setStrokeColor(accent)
            c.setFillColor(C_COBALT_LIGHT)
            c.setLineWidth(1.0)
            c.roundRect(MARGIN_X + 16, cy - 12, 11, 11, 2.5, fill=1, stroke=1)
            draw_para(c, it, MARGIN_X + 35, cy - 0.5, CONTENT_W - 54, s_it)
            cy -= ih

        return y - total_h - 10

    def meter_bars_card(self, y, title, subtitle, metrics):
        """
        Vector horizontal psychological profile bars!
        metrics: list of (label, note, pct_0_to_100, bar_color)
        """
        c = self.c
        row_h = 28
        total_h = 44 + len(metrics) * row_h + 8
        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.9)
        c.roundRect(MARGIN_X, y - total_h, CONTENT_W, total_h, 10, fill=1, stroke=1)

        c.setFont("SG-Bold", 11.4)
        c.setFillColor(C_INK)
        c.drawString(MARGIN_X + 16, y - 19, title)
        c.setFont("PJS-Regular", 8.3)
        c.setFillColor(C_MUTED)
        c.drawString(MARGIN_X + 16, y - 32, subtitle)

        cy = y - 46
        bar_x = MARGIN_X + 185
        bar_w = CONTENT_W - 235
        for label, note, pct, col in metrics:
            c.setFont("PJS-Bold", 8.6)
            c.setFillColor(C_INK)
            c.drawString(MARGIN_X + 16, cy - 5, label)
            c.setFont("PJS-Regular", 7.5)
            c.setFillColor(C_MUTED)
            c.drawString(MARGIN_X + 16, cy - 15.5, note)

            # Track
            c.setFillColor(HexColor("#ECEAF4"))
            c.roundRect(bar_x, cy - 11, bar_w, 8, 4, fill=1, stroke=0)
            # Fill
            c.setFillColor(col)
            c.roundRect(bar_x, cy - 11, max(10, bar_w * (pct / 100.0)), 8, 4, fill=1, stroke=0)

            c.setFont("JBM-Bold", 8.0)
            c.setFillColor(col)
            c.drawRightString(PAGE_W - MARGIN_X - 14, cy - 10, f"{pct}%")
            cy -= row_h

        return y - total_h - 10

    def save(self):
        self.c.save()
