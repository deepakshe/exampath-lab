import math
from reportlab.lib.colors import HexColor
from ebook.design_engine import (
    MARGIN_X, CONTENT_W, PAGE_W, PAGE_H,
    C_CARD, C_BORDER, C_INK, C_SLATE, C_MUTED,
    C_COBALT, C_COBALT_LIGHT, C_COBALT_BORDER,
    C_VIOLET, C_VIOLET_LIGHT, C_VIOLET_BRIGHT,
    C_ROSE, C_ROSE_LIGHT, C_ROSE_BORDER,
    C_EMERALD, C_EMERALD_LIGHT, C_EMERALD_BORDER,
    C_GOLD, C_GOLD_BRIGHT, C_DARK_BG, C_DARK_CARD, C_DARK_BORDER, C_IVORY,
    make_style, draw_para,
)


def draw_darvo_loop(b, y):
    """4-Node DARVO Attack Flowchart + Exit Point."""
    c = b.c
    h = 154
    c.setFillColor(C_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.9)
    c.roundRect(MARGIN_X, y - h, CONTENT_W, h, 10, fill=1, stroke=1)

    c.setFont("JBM-Bold", 7.5)
    c.setFillColor(C_ROSE)
    c.drawString(MARGIN_X + 16, y - 18, "FRAMEWORK  //  THE D.A.R.V.O. FLIP")
    c.setFont("PJS-Regular", 8.0)
    c.setFillColor(C_MUTED)
    c.drawRightString(PAGE_W - MARGIN_X - 16, y - 18, "How manipulators turn your valid complaint into YOUR apology")

    steps = [
        ("D — DENY", '"I literally never said that. You\'re imagining things."', C_COBALT),
        ("A — ATTACK", '"Why are you always starting drama for no reason?"', C_VIOLET),
        ("R.V. — REVERSE VICTIM", '"Honestly I\'m exhausted walking on eggshells around you."', C_ROSE),
        ("O — OFFENDER FLIP", "Suddenly YOU apologize for hurting THEIR feelings.", HexColor("#9F1239")),
    ]
    gap = 10
    bw = (CONTENT_W - 32 - 3 * gap) / 4
    bh = 82
    by = y - 32 - bh

    for i, (head, desc, col) in enumerate(steps):
        bx = MARGIN_X + 16 + i * (bw + gap)
        c.setFillColor(HexColor("#F9F9FC"))
        c.setStrokeColor(col)
        c.setLineWidth(1.1)
        c.roundRect(bx, by, bw, bh, 7, fill=1, stroke=1)
        c.setFillColor(col)
        c.roundRect(bx, by + bh - 20, bw, 20, 7, fill=1, stroke=0)
        c.rect(bx, by + bh - 20, bw, 7, fill=1, stroke=0)
        c.setFont("JBM-Bold", 7.1)
        c.setFillColor(C_IVORY)
        c.drawCentredString(bx + bw / 2, by + bh - 13.5, head)

        st = make_style(f"dv{i}", "PJS-Regular", 7.8, 11.2, C_INK, align=1)
        draw_para(c, desc, bx + 7, by + bh - 27, bw - 14, st)

        if i < 3:
            ax = bx + bw + 2
            ay = by + bh / 2
            c.setStrokeColor(C_INK)
            c.setLineWidth(1.2)
            c.line(ax, ay, ax + gap - 4, ay)
            c.line(ax + gap - 7, ay + 3, ax + gap - 4, ay)
            c.line(ax + gap - 7, ay - 3, ax + gap - 4, ay)

    # Bottom circuit-breaker strip
    c.setFillColor(C_EMERALD_LIGHT)
    c.setStrokeColor(C_EMERALD_BORDER)
    c.roundRect(MARGIN_X + 16, y - h + 10, CONTENT_W - 32, 22, 6, fill=1, stroke=1)
    c.setFont("PJS-Bold", 7.4)
    c.setFillColor(HexColor("#065F46"))
    c.drawCentredString(
        PAGE_W / 2,
        y - h + 18.2,
        'CIRCUIT BREAKER: Refuse the side-quest — "We can discuss your feelings at 6 PM. Right now we are finishing Topic A."',
    )
    return y - h - 10


def draw_dopamine_graph(b, y):
    """Vector Variable-Ratio Dopamine Conditioning Graph (Consistent vs Hot-and-Cold)."""
    c = b.c
    h = 172
    c.setFillColor(C_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.9)
    c.roundRect(MARGIN_X, y - h, CONTENT_W, h, 10, fill=1, stroke=1)

    c.setFont("JBM-Bold", 7.5)
    c.setFillColor(C_VIOLET)
    c.drawString(MARGIN_X + 16, y - 18, "NEUROSCIENCE  //  THE SITUATIONSHIP DOPAMINE HOOK")

    gx = MARGIN_X + 46
    gy = y - h + 28
    gw = CONTENT_W - 72
    gh = 104

    # Grid lines
    c.setStrokeColor(HexColor("#E8E6E1"))
    c.setLineWidth(0.6)
    for k in range(5):
        ly = gy + k * (gh / 4.0)
        c.line(gx, ly, gx + gw, ly)

    # Axes
    c.setStrokeColor(C_SLATE)
    c.setLineWidth(1.0)
    c.line(gx, gy, gx, gy + gh)
    c.line(gx, gy, gx + gw, gy)

    c.setFont("JBM-Medium", 6.8)
    c.setFillColor(C_MUTED)
    c.drawRightString(gx - 6, gy + gh - 5, "HIGH")
    c.drawRightString(gx - 6, gy + gh / 2 - 3, "BASE")
    c.drawRightString(gx - 6, gy + 2, "CRASH")
    c.drawCentredString(gx + gw / 2, gy - 14, "14-DAY TIMELINE  (LOVE-BOMB -> GHOST -> 2AM BREADCRUMB -> SILENCE -> HOOVER)")

    # Healthy steady curve (Emerald)
    c.setStrokeColor(C_EMERALD)
    c.setLineWidth(2.0)
    pts_h = []
    for i in range(25):
        t = i / 24.0
        px = gx + t * gw
        py = gy + gh * (0.54 + 0.05 * math.sin(t * 9.0))
        pts_h.append((px, py))
    for i in range(len(pts_h) - 1):
        c.line(pts_h[i][0], pts_h[i][1], pts_h[i + 1][0], pts_h[i + 1][1])

    # Toxic intermittent rollercoaster curve (Rose/Violet)
    raw = [0.88, 0.94, 0.72, 0.22, 0.14, 0.18, 0.91, 0.30, 0.12, 0.10, 0.86, 0.19, 0.09, 0.95, 0.20]
    pts_t = [(gx + (i / (len(raw) - 1)) * gw, gy + v * gh) for i, v in enumerate(raw)]
    c.setStrokeColor(C_ROSE)
    c.setLineWidth(2.2)
    for i in range(len(pts_t) - 1):
        c.line(pts_t[i][0], pts_t[i][1], pts_t[i + 1][0], pts_t[i + 1][1])
    for px, py in pts_t:
        c.setFillColor(C_ROSE)
        c.circle(px, py, 2.5, fill=1, stroke=0)

    # Legend pills top right
    c.setFillColor(C_EMERALD)
    c.circle(PAGE_W - MARGIN_X - 210, y - 16, 3.5, fill=1, stroke=0)
    c.setFont("PJS-SemiBold", 7.4)
    c.setFillColor(C_EMERALD)
    c.drawString(PAGE_W - MARGIN_X - 203, y - 18.5, "Secure Connection")

    c.setFillColor(C_ROSE)
    c.circle(PAGE_W - MARGIN_X - 115, y - 16, 3.5, fill=1, stroke=0)
    c.setFillColor(C_ROSE)
    c.drawString(PAGE_W - MARGIN_X - 108, y - 18.5, "Intermittent Dopamine Hook")

    return y - h - 10


def draw_circle_tiers(b, y):
    """Concentric 4-Tier Friend & Access Vault Architecture diagram."""
    c = b.c
    h = 188
    c.setFillColor(C_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.9)
    c.roundRect(MARGIN_X, y - h, CONTENT_W, h, 10, fill=1, stroke=1)

    c.setFont("JBM-Bold", 7.5)
    c.setFillColor(C_COBALT)
    c.drawString(MARGIN_X + 16, y - 18, "ACCESS ARCHITECTURE  //  THE 4-TIER INNER-CIRCLE VAULT")

    cx = MARGIN_X + 108
    cy = y - 104
    rings = [
        (74, HexColor("#F3F4F6"), HexColor("#9CA3AF"), "T4"),
        (56, C_VIOLET_LIGHT, C_VIOLET, "T3"),
        (38, C_COBALT_LIGHT, C_COBALT, "T2"),
        (20, HexColor("#13172B"), C_GOLD_BRIGHT, "T1"),
    ]
    for rad, fill, stroke, lbl in rings:
        c.setFillColor(fill)
        c.setStrokeColor(stroke)
        c.setLineWidth(1.2)
        c.circle(cx, cy, rad, fill=1, stroke=1)

    c.setFont("JBM-Bold", 7.5)
    c.setFillColor(C_GOLD_BRIGHT)
    c.drawCentredString(cx, cy - 2.5, "VAULT")

    # Right side legend descriptions
    lx = MARGIN_X + 205
    rw = CONTENT_W - 220
    tiers = [
        ("TIER 1 — THE VAULT (1–3 People Max)", "Tested over 12+ months. Keeps secrets, celebrates your wins when you're not in the room.", C_INK),
        ("TIER 2 — VIBE & ACTIVITY FRIENDS", "Great for gym, fests, study sessions, trips—zero access to family/financial/deep vulnerabilities.", C_COBALT),
        ("TIER 3 — NETWORK & CAMPUS PEERS", "Warm, polite, collaborative. Share goals after completion, never fragile plans in progress.", C_VIOLET),
        ("TIER 4 — RESTRICTED / YELLOW-ROCK", "Gossip brokers, drama magnets, energy vampires. Polite surface small-talk only.", C_ROSE),
    ]
    ty = y - 34
    for head, desc, col in tiers:
        c.setFillColor(col)
        c.circle(lx + 4, ty - 4, 3.2, fill=1, stroke=0)
        c.setFont("PJS-Bold", 8.3)
        c.setFillColor(col)
        c.drawString(lx + 13, ty - 7, head)
        c.setFont("PJS-Regular", 7.8)
        c.setFillColor(C_SLATE)
        c.drawString(lx + 13, ty - 18.5, desc[:95])
        ty -= 36

    return y - h - 10


def draw_charisma_quadrant(b, y):
    """2x2 Warmth x Boundary/Competence Quadrant Matrix."""
    c = b.c
    h = 186
    c.setFillColor(C_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.9)
    c.roundRect(MARGIN_X, y - h, CONTENT_W, h, 10, fill=1, stroke=1)

    c.setFont("JBM-Bold", 7.5)
    c.setFillColor(C_COBALT)
    c.drawString(MARGIN_X + 16, y - 18, "THE MAGNETIC PRESENCE MATRIX  //  WARMTH  x  BOUNDARY STRENGTH")

    qx = MARGIN_X + 44
    qy = y - h + 22
    qw = CONTENT_W - 64
    qh = 134
    hw = qw / 2 - 5
    hh = qh / 2 - 4

    quads = [
        # (x, y, bg, border, tag, title, desc)
        (qx, qy + hh + 8, C_ROSE_LIGHT, C_ROSE_BORDER, "HIGH WARMTH + WEAK BOUNDARIES", "THE PEOPLE-PLEASER (PLAYABLE)",
         "Over-gives, apologizes when stepped on, attracts narcissists & guilt-trippers like a magnet."),
        (qx + hw + 10, qy + hh + 8, C_EMERALD_LIGHT, C_EMERALD_BORDER, "HIGH WARMTH + IRON BOUNDARIES", "THE MAGNETIC SOVEREIGN (TARGET)",
         "Kind, attentive, generous—yet says 'No' with a calm smile and walks away at the first disrespect."),
        (qx, qy, HexColor("#F4F4F6"), C_BORDER, "LOW WARMTH + WEAK BOUNDARIES", "THE PASSIVE RESENTFUL",
         "Complies silently out of fear, then builds secret resentment, sarcasm, and social anxiety."),
        (qx + hw + 10, qy, C_VIOLET_LIGHT, C_COBALT_BORDER, "LOW WARMTH + HIGH BOUNDARIES", "THE COLD FORTRESS",
         "Unplayable, respected from afar, but misses deep alliances and effortless social magnetism."),
    ]
    st_d = make_style("qd", "PJS-Regular", 7.8, 11.2, C_SLATE)
    for bx, by, bg, brd, tag, tit, desc in quads:
        c.setFillColor(bg)
        c.setStrokeColor(brd)
        c.setLineWidth(0.9)
        c.roundRect(bx, by, hw, hh, 7, fill=1, stroke=1)
        c.setFont("JBM-Bold", 6.5)
        c.setFillColor(C_COBALT if "SOVEREIGN" not in tit else C_EMERALD)
        c.drawString(bx + 10, by + hh - 13, tag)
        c.setFont("SG-Bold", 9.4)
        c.setFillColor(C_INK)
        c.drawString(bx + 10, by + hh - 26, tit)
        draw_para(c, desc, bx + 10, by + hh - 31, hw - 20, st_d)

    # Axis labels
    c.saveState()
    c.translate(MARGIN_X + 22, qy + qh / 2)
    c.rotate(90)
    c.setFont("JBM-Bold", 7.0)
    c.setFillColor(C_MUTED)
    c.drawCentredString(0, 0, "WARMTH & EMPATHY  --->")
    c.restoreState()

    c.setFont("JBM-Bold", 7.0)
    c.setFillColor(C_MUTED)
    c.drawCentredString(qx + qw / 2, qy - 13, "BOUNDARY STRENGTH & SELF-RESPECT  --->")

    return y - h - 10


def draw_back_cover(b):
    """Full-bleed Retail-Ready Bestseller Back Cover."""
    b._next_page()
    c = b.c
    c.setFillColor(C_DARK_BG)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)

    # Top gradient accent bar
    c.setFillColor(C_COBALT)
    c.rect(0, PAGE_H - 6, PAGE_W * 0.5, 6, fill=1, stroke=0)
    c.setFillColor(C_VIOLET)
    c.rect(PAGE_W * 0.5, PAGE_H - 6, PAGE_W * 0.5, 6, fill=1, stroke=0)

    y = PAGE_H - 68
    c.setFont("JBM-Bold", 8.2)
    c.setFillColor(C_GOLD_BRIGHT)
    c.drawString(MARGIN_X, y, "PSYCHOLOGY  /  SOCIAL DYNAMICS  /  GEN-Z SELF-MASTERY")
    y -= 16

    st_hook = make_style("bc_h", "SG-Bold", 25.0, 30.0, C_IVORY)
    y = draw_para(
        c,
        'YOU DON\'T NEED TO BECOME TOXIC TO WIN.<br/><font color="#A78BFA">YOU JUST NEED TO BECOME UNPLAYABLE.</font>',
        MARGIN_X,
        y,
        CONTENT_W,
        st_hook,
    ) - 18

    st_blurb = make_style("bc_b", "PJS-Regular", 10.4, 16.4, HexColor("#D2D8F2"))
    y = draw_para(
        c,
        "Most people think dark psychology only happens in crime documentaries or corporate boardrooms. "
        "In reality, you walk through it every single day—in situationships that keep you hooked on 2 AM breadcrumbs, "
        "friend groups that disguise envy as 'banter,' workplaces that weaponize fake urgency, and algorithms engineered "
        "to hijack your dopamine and fracture your focus.",
        MARGIN_X,
        y,
        CONTENT_W,
        st_blurb,
    ) - 12

    y = draw_para(
        c,
        "<b>UNPLAYABLE</b> is the definitive 2026 tactical field manual built for modern minds. Zero academic fluff. "
        "Zero cringe 'alpha' theatrics. Just clean behavioral science, 60-second human reading, real DM forensics, "
        "and calm word-for-word scripts that protect your peace without ever raising your voice.",
        MARGIN_X,
        y,
        CONTENT_W,
        st_blurb,
    ) - 24

    # Inside This Edition Bento Box
    box_h = 236
    c.setFillColor(C_DARK_CARD)
    c.setStrokeColor(C_DARK_BORDER)
    c.setLineWidth(1.0)
    c.roundRect(MARGIN_X, y - box_h, CONTENT_W, box_h, 12, fill=1, stroke=1)

    c.setFont("JBM-Bold", 8.2)
    c.setFillColor(C_GOLD_BRIGHT)
    c.drawString(MARGIN_X + 20, y - 24, "INSIDE THIS ULTIMATE EDITION:")

    bullets = [
        ("THE DARK TETRAD DECODED", "Spot Grandiose & Covert ('Soft-Victim') Narcissists, Machiavellian strategists, and empathy traps before attaching."),
        ("60-SECOND BODY & VOCAL READS", "Decode foot vectors, micro-expressions of contempt, limbic pacifiers, and room hierarchy in 10 seconds."),
        ("50+ VERBAL AIKIDO SCRIPTS", "Shut down gaslighting, DARVO flips, guilt-trips, money leeches, and passive-aggressive roasts in one calm sentence."),
        ("DIGITAL & SITUATIONSHIP DEFENSE", "Break intermittent dopamine hooks, orbiting, breadcrumbing, and hoovering texts with real DM breakdowns."),
        ("THE 30-DAY ARMOR WORKBOOK", "Interactive red-flag scorecards, inner-circle tier maps, emergency SOS flowchart, and daily frame drills."),
    ]
    by = y - 40
    st_bul = make_style("bcb", "PJS-Regular", 9.0, 13.4, HexColor("#CFD6F4"))
    for head, desc in bullets:
        c.setFillColor(C_VIOLET_BRIGHT)
        c.circle(MARGIN_X + 24, by - 6, 3.0, fill=1, stroke=0)
        by = draw_para(c, f'<font color="#FAF8F4"><b>{head}:</b></font> {desc}', MARGIN_X + 35, by + 2, CONTENT_W - 54, st_bul) - 8

    # Retail Barcode + Imprint Block at Bottom
    c.setStrokeColor(C_DARK_BORDER)
    c.line(MARGIN_X, 124, PAGE_W - MARGIN_X, 124)

    c.setFont("SG-Bold", 15.0)
    c.setFillColor(C_IVORY)
    c.drawString(MARGIN_X, 94, "UNPLAYABLE")
    c.setFont("JBM-Medium", 7.8)
    c.setFillColor(C_VIOLET_BRIGHT)
    c.drawString(MARGIN_X, 78, b.author_label)
    c.setFont("PJS-Regular", 8.0)
    c.setFillColor(HexColor("#8E97BD"))
    c.drawString(MARGIN_X, 62, "Digital & Print-Ready Collector's Playbook  •  All Rights Reserved")

    # Crisp Retail ISBN-Style Barcode Box on Bottom Right
    bc_w, bc_h = 138, 66
    bx = PAGE_W - MARGIN_X - bc_w
    by = 46
    c.setFillColor(C_IVORY)
    c.roundRect(bx, by, bc_w, bc_h, 5, fill=1, stroke=0)
    c.setFont("JBM-Bold", 6.5)
    c.setFillColor(C_INK)
    c.drawCentredString(bx + bc_w / 2, by + bc_h - 11, "ISBN 978-1-962026-08-4")

    # Draw authentic-looking vertical barcode bars
    pattern = [2, 1, 3, 1, 1, 2, 4, 1, 2, 1, 3, 2, 1, 1, 2, 3, 1, 2, 1, 4, 1, 2, 1, 2, 3, 1, 1, 2]
    cur_x = bx + 14
    for idx, w_u in enumerate(pattern):
        w_pt = w_u * 1.35
        if idx % 2 == 0 and cur_x + w_pt < bx + bc_w - 12:
            c.setFillColor(C_INK)
            c.rect(cur_x, by + 15, w_pt, 35, fill=1, stroke=0)
        cur_x += w_pt + 1.1
    c.setFont("JBM-Medium", 6.3)
    c.setFillColor(C_INK)
    c.drawCentredString(bx + bc_w / 2, by + 5.5, "9  781962  026084    $24.99")
