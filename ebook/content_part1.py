from reportlab.lib.colors import HexColor
from ebook.design_engine import (
    MARGIN_X, CONTENT_W, PAGE_W,
    C_CARD, C_CARD_ALT, C_BORDER, C_INK, C_SLATE, C_MUTED,
    C_COBALT, C_COBALT_LIGHT, C_COBALT_BORDER,
    C_VIOLET, C_VIOLET_BRIGHT, C_ROSE, C_EMERALD, C_GOLD, C_GOLD_BRIGHT, C_IVORY,
    make_style, draw_para,
)
from ebook.diagrams import draw_darvo_loop


def render_front_matter(b, toc_snapshot):
    # PAGE 1: FRONT COVER
    b.draw_front_cover()

    # PAGE 2: EDITORIAL MANIFESTO, VISUAL KEY & ETHICAL CODE
    y = b.start_light_page("FRONT MATTER", "HOW TO USE THIS PLAYBOOK")
    y = b.section_heading(
        y,
        "EDITION MANIFESTO  •  READ BEFORE CHAPTER 01",
        "Why Good People Get Played—And How That Ends Today",
        "Most people assume manipulation looks like a movie villain twirling a mustache. In real life, manipulation "
        "looks like your funniest friend subtly humiliating you whenever someone attractive walks up. It looks like a "
        "situationship texting 'you up?' at 1:42 AM right when you finally started moving on. It looks like a manager "
        "calling the team 'family' right before asking you to work Sunday unpaid.",
    )

    y = b.two_col_bento(
        y,
        [
            (
                "WHAT THIS BOOK IS NOT",
                "Zero Cringe 'Fake Alpha' Theatrics",
                "This manual will never tell you to become cold, cruel, or manipulative to get ahead. Manipulators "
                "actually live deeply anxious, fragile lives—constantly terrified of losing control or being exposed.",
                C_ROSE,
            ),
            (
                "WHAT THIS BOOK IS",
                "Psychological Night-Vision + Calm Armor",
                "Once you see the mechanics behind a magic trick, you can never be fooled by the illusion again. "
                "This book installs permanent pattern-recognition so you spot hidden agendas in 60 seconds flat.",
                C_EMERALD,
            ),
        ],
    )

    y = b.midnight_callout(
        y,
        "THE #1 GOLDEN RULE OF DARK PSYCHOLOGY",
        "Never Angrily Accuse a Manipulator of Manipulating You.",
        "The second you yell, send a 4-paragraph emotional text, or say 'Stop gaslighting me!', two bad things happen: "
        "first, you hand them emotional supply; second, you reveal your radar so they simply hide their tracks better. "
        "<b>High-frame players observe silently, log the pattern, and adjust access without a speech.</b>",
    )

    y = b.comparison_table(
        y,
        ["Visual Signal Badge", "What It Signals Inside This Book", "How To Use It In Real Life"],
        [
            ["RED FLAG SIGNAL", "Behavioral tell that someone is running a covert game", "Pause trust. Watch their next 3 actions over 14 days."],
            ["HIGH-AURA MOVE", "Calm counter-frame that neutralizes leverage instantly", "Execute with a slow voice, relaxed shoulders, zero anger."],
            ["EXACT SCRIPT", "Word-for-word verbal or text boundary response", "Say it once, then stop talking. Let the silence do the heavy lifting."],
            ["DM FORENSICS", "Annotated WhatsApp / IG / iMessage text breakdown", "Compare against your real chats before hitting send at midnight."],
        ],
        col_ratios=[0.24, 0.38, 0.38],
    )

    # Small imprint note at bottom
    st_imp = make_style("imp", "PJS-Regular", 8.1, 11.8, C_MUTED)
    draw_para(
        b.c,
        "<b>ETHICAL NOTICE:</b> All psychological frameworks in <i>UNPLAYABLE</i> are presented strictly for personal self-defense, "
        "emotional literacy, negotiation clarity, and healthy boundary enforcement. Published 2026.",
        MARGIN_X,
        y - 2,
        CONTENT_W,
        st_imp,
    )

    # PAGES 3 & 4: ARCHITECTURAL 2-PAGE TABLE OF CONTENTS
    default_toc = [
        (1, "Part I • Seeing the Game", "The Dark Triad & Tetrad: Meet the 4 Toxic Engines", 6),
        (2, "Part I • Seeing the Game", "10 Everyday Manipulation Tactics You Walk Past Daily", 12),
        (3, "Part II • Reading & Aura", "60-Second Human Reading: Body Language & Vocal Tells", 18),
        (4, "Part II • Reading & Aura", "Frame Control, Quiet Aura & Unshakeable Dominance", 24),
        (5, "Part II • Reading & Aura", "Verbal Aikido: 30+ Word-for-Word Defense Scripts", 30),
        (6, "Part III • Modern Arenas", "Digital & Situationship Warfare: IG, Snap & Dopamine", 37),
        (7, "Part III • Modern Arenas", "Campus, Friend-Group & Clout Politics: Spotting Snakes", 44),
        (8, "Part III • Modern Arenas", "Internships, Bosses & Early-Career Power Games", 50),
        (9, "Part III • Modern Arenas", "Algorithmic Dark Psychology: Brainrot, FOMO & Focus", 56),
        (10, "Part IV • Sovereignty", "Ethical Persuasion, Magnetic Charisma & Clean Influence", 62),
        (11, "Part V • Action Lab", "The 30-Day Unplayable Armor Workbook & Cheat Sheets", 68),
    ]
    entries = toc_snapshot if toc_snapshot else default_toc

    # TOC Page 1 (Modules 01 - 06)
    y = b.start_light_page("TABLE OF CONTENTS", "ARCHITECTURE • PART 1 OF 2")
    y = b.section_heading(
        y,
        "MASTER CURRICULUM  •  MODULES 01 TO 06",
        "Your Blueprint to Becoming Unplayable",
        "Designed for two reading modes: read front-to-back over one weekend for full psychological armor, or jump "
        "straight to any tactical module whenever someone tests your frame.",
    )
    sub_summaries_1 = [
        "Grandiose vs. Covert ('Soft-Victim') Narcissists • Machiavellian Chess • Everyday Sadism • Breaking Empathy Traps",
        "Micro-Gaslighting • The DARVO Argument Flip • Love-Bombing • Weaponized Incompetence • Triangulation • Fake Banter",
        "The 60-Second Baseline • Foot & Torso Leaks • Contempt Micro-Expressions • Limbic Pacifiers • 10-Sec Room Reads",
        "Law of Least Reactivity • The 3-Second Silence Hold • Grey Rock vs. Yellow Rock • Fogging • 8-Mile Shame Immunity",
        "Escaping the JADE Trap • Gaslight Shut-Downs • Saying 'No' Without Guilt • Spotlight-Flipping Questions • Group Roasts",
        "Slot-Machine Dopamine Science • Breadcrumbing & Orbiting • Hoovering Exes • Annotated 2 AM DM Forensics • 14-Day Rule",
    ]
    for (num, part, title, pg), desc in zip(entries[:6], sub_summaries_1):
        y = _draw_toc_card(b, y, num, part, title, desc, pg)

    # TOC Page 2 (Modules 07 - 11 + Quick Jump Index)
    y = b.start_light_page("TABLE OF CONTENTS", "ARCHITECTURE • PART 2 OF 2")
    y = b.section_heading(
        y,
        "MASTER CURRICULUM  •  MODULES 07 TO WORKBOOK",
        "Social Arenas, Influence & The 30-Day Lab",
        None,
    )
    sub_summaries_2 = [
        "Frenemy Micro-Tells • Gossip Brokers & Tea Traders • Clout-Leeching • The 4-Tier Inner-Circle Access Vault",
        "The 'We're Family' Trap • Slack/Email Paper-Trail Shields • Handling Scope Creep • Speaking With Executive Presence",
        "Skinner-Box Feeds & Rage-Bait • Fake Scarcity Funnels • Dopamine Baseline Recovery • 72-Hour Mental Clarity Reset",
        "Coercion vs. Magnetism • Tactical Empathy & Labeling • Accusation Audits • High-Warmth + Iron-Boundary Charisma",
        "24-Hour New-Person Scorecard • Circle Energy Audit • 30-Day Challenge Tracker • 1 AM SOS Card • Master Cheat Sheet",
    ]
    for (num, part, title, pg), desc in zip(entries[6:], sub_summaries_2):
        y = _draw_toc_card(b, y, num, part, title, desc, pg)

    y = b.midnight_callout(
        y - 4,
        "EMERGENCY FAST-JUMP INDEX",
        "Dealing With Something Right Now? Jump Straight Here:",
        "• Someone twisting an argument onto you?  <b>Page 13 (DARVO) &amp; Page 32 (Gaslight Scripts)</b><br/>"
        "• Stuck on 'Delivered' or hot-and-cold texts?  <b>Page 38 (Dopamine Graph) &amp; Page 41 (DM Forensics)</b><br/>"
        "• Fake friend throwing subtle digs in groups?  <b>Page 35 (Public Put-Downs) &amp; Page 45 (Frenemy Tells)</b><br/>"
        "• About to send an emotional text you'll regret?  <b>Page 72 (1 AM Emergency SOS Flowchart)</b>",
    )

    # PAGE 5: PRE-READ DIAGNOSTIC QUIZ
    y = b.start_light_page("DIAGNOSTIC LAB", "BASELINE VULNERABILITY AUDIT")
    y = b.section_heading(
        y,
        "SELF-ASSESSMENT  •  BE BRUTALLY HONEST",
        "Diagnostic: How 'Playable' Are You Right Now?",
        "Check every statement that has been true for you in the past 6 months. Manipulators don't pick random "
        "targets—they scan for specific behavioral openings.",
    )
    y = b.checklist_card(
        y,
        "The 10-Point Vulnerability Scan",
        "Score 1 point for every box that sounds like your default habit:",
        [
            "<b>1.</b> When I say 'No' to a plan or favor, I automatically attach 2–3 excuses so the other person won't be mad.",
            "<b>2.</b> If someone suddenly acts cold or dry over text, my brain replays everything I said to figure out what I did wrong.",
            "<b>3.</b> When someone hurts me, I instinctively invent excuses for them ('They're just stressed / had a rough past').",
            "<b>4.</b> I feel guilty setting boundaries with friends who have helped me once in the past.",
            "<b>5.</b> Intense early compliments and fast 'we have such a crazy connection' talk make me trust someone within days.",
            "<b>6.</b> In arguments, I try to explain my good intentions harder and harder—assuming logic will make them fair.",
            "<b>7.</b> I have stayed in a situationship or one-sided friendship hoping they'd return to how sweet they were in Week 1.",
            "<b>8.</b> When someone makes a mean 'joke' at my expense in a group, I laugh along awkwardly to keep the peace.",
            "<b>9.</b> Artificial time pressure ('Tell me right now or forget it') makes me say 'Yes' before checking my gut.",
            "<b>10.</b> I share personal goals, insecurities, or relationship drama with people I've known for less than 90 days.",
        ],
    )
    y = b.comparison_table(
        y,
        ["Your Score", "Current Psychological Profile", "Priority Focus In This Manual"],
        [
            ["0 – 2 Pts", "UNPLAYABLE OBSERVER — Strong natural boundaries", "Master Chapters 03, 08 & 10 to sharpen room-reading & charisma."],
            ["3 – 5 Pts", "SITUATIONAL EMPATH — Solid until feelings or guilt kick in", "Focus on Chapter 04 (Frame) & Chapter 06 (Intermittent Dopamine)."],
            ["6 – 8 Pts", "HIGH-EMPATHY TARGET — Over-explaining leaks your power", "Drill Chapter 02 (DARVO) & Chapter 05 (Never JADE) immediately."],
            ["9 – 10 Pts", "OPEN RADAR — People-pleasing is costing your peace daily", "Read every module sequentially + complete the 30-Day Reset Tracker."],
        ],
        col_ratios=[0.17, 0.41, 0.42],
    )


def _draw_toc_card(b, y, num, part, title, desc, pg):
    c = b.c
    h = 74
    c.setFillColor(C_CARD)
    c.setStrokeColor(C_BORDER)
    c.setLineWidth(0.85)
    c.roundRect(MARGIN_X, y - h, CONTENT_W, h, 9, fill=1, stroke=1)

    # Number badge block on left
    c.setFillColor(HexColor("#13172B"))
    c.roundRect(MARGIN_X + 12, y - 50, 36, 36, 8, fill=1, stroke=0)
    c.setFont("SG-Bold", 13.5)
    c.setFillColor(C_IVORY)
    c.drawCentredString(MARGIN_X + 30, y - 37, f"{num:02d}")

    c.setFont("JBM-Bold", 6.9)
    c.setFillColor(C_VIOLET)
    c.drawString(MARGIN_X + 58, y - 18, part.upper())

    c.setFont("SG-Bold", 10.7)
    c.setFillColor(C_INK)
    c.drawString(MARGIN_X + 58, y - 33, title)

    st_d = make_style(f"tocd{num}", "PJS-Regular", 8.1, 11.6, C_SLATE)
    draw_para(c, desc, MARGIN_X + 58, y - 39, CONTENT_W - 112, st_d)

    # Page pill right
    c.setFillColor(C_COBALT_LIGHT)
    c.setStrokeColor(C_COBALT_BORDER)
    c.roundRect(PAGE_W - MARGIN_X - 44, y - 45, 32, 22, 6, fill=1, stroke=1)
    c.setFont("JBM-Bold", 8.6)
    c.setFillColor(C_COBALT)
    c.drawCentredString(PAGE_W - MARGIN_X - 28, y - 37.5, f"{pg:02d}")

    return y - h - 9


def render_chapters_1_to_5(b):
    # ==================== CHAPTER 01 ====================
    b.draw_chapter_opener(
        1,
        "Part I • Seeing the Invisible Game",
        "The Dark Triad & Tetrad: Meet the Four Toxic Engines",
        "Every chronic manipulator operates from one—or a cocktail—of four scientifically mapped personality engines: "
        "Narcissism, Machiavellianism, Sub-Clinical Psychopathy, and Everyday Sadism. Understand their fuel source and you starve them.",
        "ch01_dark_triad.jpg",
        [
            ("ENGINE 01", "Grandiose vs. Covert Ego", "Spot both loud status-flexers and quiet 'forever-victim' narcissists."),
            ("ENGINE 02", "Machiavellian Chess", "How social strategists collect secrets and trade favors for future leverage."),
            ("ENGINE 03–04", "Zero Guilt & Rage-Bait", "Why high-empathy brains misread cold charm and how to exit fast."),
        ],
    )

    # Ch1 Page 2: Grandiose vs Covert Narcissism
    y = b.start_light_page("CHAPTER 01  •  THE DARK TETRAD", "NARCISSISM DECODED")
    y = b.section_heading(
        y,
        "ENGINE 01  •  THE EGO VAMPIRE",
        "Narcissism: Why the 'Quiet Victim' Type Fools Gen-Z Harder",
        "Pop culture taught you that narcissists are loud flexers staring in mirrors. Psychologists actually divide "
        "narcissism into two distinct masks—and the quieter one wrecks far more friendships and relationships.",
    )
    y = b.concept_card(
        y,
        "1A",
        "Grandiose Narcissism (The Status Showman)",
        "Driven by overt superiority, clout hunger, and constant admiration. They dominate group conversations, name-drop "
        "relentlessly, interrupt others, and subtly downgrade your achievements ('Oh nice, didn't everyone get into that program?').",
        red_flag="Every story you share is hijacked within 20 seconds back to their bigger win or bigger struggle.",
        counter_move="Polite indifference. Give neutral 2-word replies ('Nice, congrats') and shift attention elsewhere.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "1B",
        "Covert / Vulnerable Narcissism (The 'Soft-Victim' Trap)",
        "This is the #1 blind spot for empathetic Gen-Z minds. Covert narcissists act shy, misunderstood, anxious, or "
        "'too pure for this cruel world.' Yet beneath the soft aesthetic lives the exact same entitlement: your feelings "
        "never matter because their perpetual crisis always takes center stage.",
        red_flag="Whenever you bring up how they hurt you, they cry, spiral, or say 'I guess I'm just a terrible person' so YOU end up comforting THEM.",
        counter_move="Refuse rescue duty: 'I see you're overwhelmed. Let's pause and revisit my point tomorrow when you're steady.'",
        accent=C_VIOLET,
    )
    y = b.midnight_callout(
        y,
        "CORE MECHANISM  •  NARCISSISTIC SUPPLY",
        "Praise and Rage Feed the Exact Same Engine.",
        "To a narcissist, your adoration is Grade-A fuel—but your angry tears, jealousy, and 3 AM paragraphs are STILL Grade-B "
        "fuel because they prove they control your nervous system. <b>The only thing their ego cannot survive is irrelevance.</b>",
    )

    # Ch1 Page 3: Machiavellianism
    y = b.start_light_page("CHAPTER 01  •  THE DARK TETRAD", "MACHIAVELLIAN STRATEGY")
    y = b.section_heading(
        y,
        "ENGINE 02  •  THE PUPPETEER",
        "Machiavellianism: People Who Treat Friendships Like Chess",
        "Unlike narcissists—who often blow up their own plans because they need instant applause—Machiavellians have "
        "ice-cold impulse control. They play 6-month timelines, flatter strategically, and never show their real hand.",
    )
    y = b.concept_card(
        y,
        "02",
        "How the Machiavellian Operates in Campus, Creative & Work Circles",
        "They rarely start loud fights. Instead, they position themselves as the 'trusted confidant' in the middle of a "
        "social circle. They ask deep questions early so you confess insecurities, messy ex stories, or complaints about "
        "a mutual friend—while sharing curated, harmless fake-vulnerability in return.",
        red_flag="They know everyone's private dirt, do unsolicited favors with invisible strings attached, and plant whispers ('I'm only telling you because I care...').",
        counter_move="Radical sunlight + information diet. Keep conversations positive, never bitch about third parties to them, and put agreements in group chats.",
        accent=C_COBALT,
    )
    y = b.two_col_bento(
        y,
        [
            (
                "THE TROJAN FAVOR",
                "Unsolicited Help = Future Invoice",
                "Manipulative strategists love doing a small early favor you didn't ask for—because human reciprocity wiring "
                "later makes you feel guilty saying 'No' to a massive, unreasonable request.",
                C_GOLD,
            ),
            (
                "THE SUNLIGHT DEFENSE",
                "Eliminate Back-Channel Whispers",
                "Machiavellians rely on Person A and Person B never comparing notes directly. Calmly verifying facts directly "
                "with the source collapses 90% of triangulation overnight.",
                C_EMERALD,
            ),
        ],
    )
    y = b.dm_forensics_card(
        y,
        "IG DM FORENSICS  •  COVERT SECRET-FISHING",
        "@campus_insider",
        [
            ("them", "bro be honest, everyone's saying Aarav totally carried the pitch deck and you barely showed up?? i defended u obv, just curious what actually happened between u guys 👀", "TRAP: Fake alliance + manufactured rumor to make you vent anger in writing"),
            ("you", "Haha appreciate it! Aarav and I split our sections cleanly and the client loved it. All good on our end—how's your elective going?", "HIGH-AURA COUNTER: Zero defensiveness, zero screenshot-able gossip, clean pivot"),
        ],
        "Never vent in text to someone bringing you 'concerned rumors.' Anything angry you type becomes a screenshot forwarded within 10 minutes.",
    )

    # Ch1 Page 4: Psychopathy & Everyday Sadism + Threat Meter
    y = b.start_light_page("CHAPTER 01  •  THE DARK TETRAD", "PSYCHOPATHY & SADISM")
    y = b.section_heading(
        y,
        "ENGINES 03 & 04  •  COLD EMPATHY & CRUELTY",
        "Sub-Clinical Psychopathy & The Rise of Everyday Sadism",
        "Modern psychology expanded the Dark Triad into the <b>Dark Tetrad</b> after discovering a fourth distinct trait "
        "supercharged by internet culture: <i>Everyday Sadism</i>—people who experience genuine micro-hits of pleasure from watching others squirm.",
    )
    y = b.concept_card(
        y,
        "03",
        "Sub-Clinical Psychopathy (High Charm, Zero Remorse)",
        "Roughly 1–2% of people walk through normal schools, startups, and dating apps with severely blunted fear and guilt "
        "circuits. They possess high <i>cognitive empathy</i> (they know exactly what words will melt your heart) paired "
        "with near-zero <i>emotional empathy</i> (hurting you feels no heavier than deleting an email).",
        red_flag="Uncanny calm during chaos, pathological lying even about small things, history of burned bridges where every ex/ex-friend was 'crazy.'",
        counter_move="Zero rehabilitation fantasies. You cannot teach remorse to someone whose hardware doesn't run it. Exit cleanly.",
        accent=C_ROSE,
    )
    y = b.concept_card(
        y,
        "04",
        "Everyday Sadism (The Humiliation & Rage-Bait Engine)",
        "Unlike Machiavellians (who hurt people only when profitable), everyday sadists poke insecurities purely for "
        "entertainment—roasting friends at their lowest moment, baiting panic, or cyber-dogpiling.",
        red_flag="Watch their micro-expression right when someone in the room gets embarrassed: a tiny flash of amusement instead of sympathy.",
        counter_move="Boredom starvation. React to their sharpest dig as if they just read out the weather forecast.",
        accent=C_VIOLET,
    )
    y = b.meter_bars_card(
        y,
        "Dark Tetrad Behavioral Threat Signature",
        "Comparative intensity across the four toxic personality engines:",
        [
            ("Narcissist — Ego Fragility", "Explodes or sulks when ignored or outshined", 95, C_COBALT),
            ("Machiavellian — Long-Term Calculation", "Waits weeks/months before cashing in leverage", 92, C_VIOLET),
            ("Psychopath — Fearless Charm Mask", "Mimics soulmate chemistry with zero pulse spike", 96, C_ROSE),
            ("Everyday Sadist — Cruelty For Sport", "Feeds on visible embarrassment or panic", 89, C_GOLD),
        ],
    )

    # Ch1 Page 5: The Empathy Trap & Projection Fallacy
    y = b.start_light_page("CHAPTER 01  •  THE DARK TETRAD", "THE EMPATHY TRAP")
    y = b.section_heading(
        y,
        "SELF-DEFENSE PSYCHOLOGY  •  YOUR #1 BLIND SPOT",
        "The Empathy Trap: Why Kind Brains Misread Predatory Minds",
        "If you are conscientious and loyal, your brain suffers from a built-in optical illusion called the "
        "<b>Projection Fallacy</b>: you subconsciously assume everyone else experiences guilt the way you do.",
    )
    y = b.two_col_bento(
        y,
        [
            (
                "ILLUSION 01 • POTENTIAL ADDICTION",
                "Falling in Love With Week-1 Mask",
                "Manipulators study what you crave—safety, ambition, humor—and mirror it at 100% intensity for 2–4 weeks. "
                "When the real personality emerges in Month 2, empaths think 'How do I help them get back to who they were?' "
                "Truth: Month 2 IS who they are. Week 1 was the audition.",
                C_ROSE,
            ),
            (
                "ILLUSION 02 • THE TRAUMA EXCUSE",
                "Pain Explains Behavior—Never Excuses Abuse",
                "Plenty of people survive rough childhoods, heartbreak, and anxiety without lying, triangulating, or "
                "humiliating their partner. Empathy without boundaries isn't kindness—it is self-abandonment.",
                C_COBALT,
            ),
        ],
    )
    y = b.concept_card(
        y,
        "RULE",
        "Switch From 'Why Did They Do That?' to 'What Does This Pattern Cost Me?'",
        "Trying to psychoanalyze a toxic person's childhood keeps you emotionally invested in their storyline for months. "
        "High-clarity minds stop asking <i>why</i> someone swings a hammer at their peace and simply step out of hammer range.",
        red_flag="You spend more time decoding their mixed signals in group chats with your friends than actually enjoying their company.",
        counter_move="Judge strictly by the 3-Strike Pattern Rule: Once is an accident, twice is a coincidence, three times is a character trait.",
        accent=C_EMERALD,
    )
    y = b.midnight_callout(
        y,
        "CHAPTER 01 MENTAL UPGRADE",
        "Believe Patterns, Never Apologies.",
        "Words cost zero calories. Anyone can send a poetic 1 AM apology paragraph when they sense you pulling away. "
        "Real remorse looks like consistent, unprompted behavioral change sustained quietly across 30+ days.",
    )

    # Ch1 Page 6: Master Comparison Matrix & Field Case Study
    y = b.start_light_page("CHAPTER 01  •  SUMMARY LAB", "DARK TETRAD FIELD MATRIX")
    y = b.section_heading(
        y,
        "QUICK-DECODE MATRIX  •  MEMORIZE THIS SPREAD",
        "Spotting & Neutralizing All Four Types in the Wild",
        None,
    )
    y = b.comparison_table(
        y,
        ["Engine", "Core Craving", "Signature Red Flag", "Kryptonite (Best Defense)"],
        [
            ["Grandiose Narcissist", "Status, applause, superiority", "One-ups every story; rage or sulking when corrected", "Polite boredom; zero competition; starve attention"],
            ["Covert Narcissist", "Pity, rescue, moral superiority", "Flips every boundary talk into their victimhood", "Warm detachment; refuse guilt-rescue duty"],
            ["Machiavellian", "Leverage, secrets, control", "Collects everyone's tea while revealing nothing real", "Information diet; verify rumors directly in public"],
            ["Sub-Clinical Psychopath", "Thrill, dominance, wins", "Fast intense charm + zero remorse + trail of 'crazy' exes", "Immediate no-contact exit; zero second chances"],
            ["Everyday Sadist", "Amusement from discomfort", "Smirks at embarrassment; disguises cruelty as 'jokes'", "Deadpan stare: 'Weird thing to say out loud.'"],
        ],
        col_ratios=[0.21, 0.21, 0.30, 0.28],
    )
    y = b.concept_card(
        y,
        "CASE",
        "Field Study: 'The Supportive Bestie Who Secretly Sabotages'",
        "Riya notices her close college friend Kabir hypes her up deeply in private—yet every time Riya gets shortlisted "
        "for an internship or talks to someone new at a party, Kabir drops an 'accidental' embarrassing story about her "
        "or warns her 'Honestly that company destroys people's mental health, don't even bother applying.'<br/><br/>"
        "<b>Diagnosis:</b> Covert Narcissism + Machiavellian containment. Kabir wants Riya close—but always one rung below him.<br/>"
        "<b>Riya's Unplayable Move:</b> Zero dramatic confrontation. She moves Kabir to <i>Tier-3 Access</i>—announcing wins "
        "only after contracts are signed and responding to subtle digs with a calm smile: <i>'Good thing I handle pressure well.'</i>",
        accent=C_VIOLET,
    )

    # ==================== CHAPTER 02 ====================
    b.draw_chapter_opener(
        2,
        "Part I • Seeing the Invisible Game",
        "10 Everyday Manipulation Tactics You Walk Past Daily",
        "You don't need a psychology degree to spot mind games—you just need the names of the plays. Once you can label "
        "a tactic mid-conversation, its emotional spell over your nervous system drops by 80% on the spot.",
        "ch02_everyday_tactics.jpg",
        [
            ("PLAYS 01–03", "Reality Distortion", "Micro-gaslighting, DARVO argument flips, and love-bombing hooks."),
            ("PLAYS 04–07", "Guilt & Control Loops", "Weaponized incompetence, silent punishment, and moving goalposts."),
            ("PLAYS 08–10", "Pressure & Group Plays", "Manufactured urgency, triangulation, and Schrödinger's 'joke.'"),
        ],
    )

    # Ch2 Page 2: Gaslighting & DARVO
    y = b.start_light_page("CHAPTER 02  •  10 EVERYDAY TACTICS", "REALITY DISTORTION")
    y = b.section_heading(
        y,
        "TACTICS 01 & 02  •  REWRITING YOUR MEMORY",
        "Gaslighting & The D.A.R.V.O. Argument Flip",
        "The highest-leverage move a manipulator can pull is making you distrust your own eyes, memory, and emotional radar.",
    )
    y = b.concept_card(
        y,
        "01",
        "Micro-Gaslighting (Death by a Thousand Denials)",
        "Real-world gaslighting rarely starts with huge lies. It starts small: denying a snide tone you clearly heard, "
        "claiming 'You never told me that,' or framing your calm reaction as 'You're literally so sensitive lately.' Over "
        "months, you start screenshotting chats and asking friends 'Am I crazy?' just to verify basic reality.",
        red_flag="You walk into a conversation with one clear point and walk out apologizing while feeling foggy and confused.",
        counter_move="Keep written receipts (notes app) and anchor to reality: 'We remember that differently, and I trust my memory.'",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "02",
        "D.A.R.V.O. (Deny, Attack, Reverse Victim & Offender)",
        "Coined by psychologist Dr. Jennifer Freyd, DARVO is the #1 toxic defense play in modern dating and friendships. "
        "Whenever you calmly hold someone accountable, they flip the chessboard in 30 seconds so THEIR hurt feelings about "
        "being called out replace the original thing they did.",
        accent=C_ROSE,
    )
    y = draw_darvo_loop(b, y)

    # Ch2 Page 3: Love Bombing, Guilt Tripping & Weaponized Incompetence
    y = b.start_light_page("CHAPTER 02  •  10 EVERYDAY TACTICS", "ATTACHMENT & GUILT HOOKS")
    y = b.section_heading(
        y,
        "TACTICS 03 TO 05  •  FAST TRUST & INVISIBLE DEBT",
        "Love-Bombing, Guilt-Tripping & Weaponized Incompetence",
        None,
    )
    y = b.concept_card(
        y,
        "03",
        "Love-Bombing & Future-Faking",
        "Flooding you in Week 1–2 with nonstop texting, 'I've never clicked with anyone like this,' playlist drops, and "
        "plans for trips 6 months away (<i>future-faking</i>). True intimacy requires knowing someone across seasons; "
        "love-bombing manufactures premature emotional investment so they can withdraw warmth later and make you chase.",
        red_flag="Intensity without data—they claim you're their soulmate before actually knowing your character or boundaries.",
        counter_move="Pace the tempo yourself. Healthy people respect slow pacing; love-bombers get irritated when they can't rush you.",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y,
        "04",
        "Guilt-Tripping (Weaponizing Your Conscience)",
        "Turning every healthy personal boundary into proof of your selfishness: <i>'After everything I've done for you, "
        "you can't even do this one small thing?'</i> or <i>'No worries, go enjoy your night, I'll just sit here alone.'</i>",
        red_flag="Healthy people ask for favors and accept 'No' gracefully. Manipulators treat 'No' as a moral betrayal.",
        counter_move="Acknowledge + hold firm: 'I hear that you're disappointed, and I still can't make it tonight.'",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "05",
        "Weaponized Incompetence ('You're Just So Much Better At It!')",
        "Deliberately doing a shared task poorly, missing obvious details, or acting helpless on group projects, roommate "
        "chores, or relationship planning so you sigh and take over 100% of the labor forever.",
        red_flag="Someone sharp enough to master complex games, Fantasy leagues, or career tasks suddenly 'can't figure out' basic effort.",
        counter_move="Never snatch the task back. Hand them a clear checklist and let them own their half of the outcome.",
        accent=C_GOLD,
    )

    # Ch2 Page 4: Silent Treatment, Moving Goalposts, False Urgency
    y = b.start_light_page("CHAPTER 02  •  10 EVERYDAY TACTICS", "CONTROL & PRESSURE PLAYS")
    y = b.section_heading(
        y,
        "TACTICS 06 TO 08  •  ANXIETY LEVERAGE",
        "Silent Punishment, Moving Goalposts & False Urgency",
        None,
    )
    y = b.concept_card(
        y,
        "06",
        "The Punitive Silent Treatment (Stonewalling)",
        "Healthy space sounds like: <i>'I'm heated right now—give me 2 hours to cool off so we talk constructively.'</i> "
        "Manipulative silent treatment has no return time: they vanish, leave you on Delivered, and post happy stories "
        "purely to trigger abandonment panic until you beg forgiveness—even when THEY messed up.",
        red_flag="Silence is deployed whenever you assert a boundary, training your nervous system to fear speaking up.",
        counter_move="Never chase punitive silence. Treat their silence as free peaceful time to hit the gym and lock into your own life.",
        accent=C_ROSE,
    )
    y = b.concept_card(
        y,
        "07",
        "Moving the Goalposts",
        "You work hard to meet their exact complaint ('Text me more during the day')—and the instant you do, the metric "
        "mutates ('Well you only texted because I asked, so it doesn't count'). The point was never resolution; the point "
        "is keeping you permanently auditioning for approval.",
        red_flag="Your effort rises every month while their satisfaction stays flat at zero.",
        counter_move="Pin concrete agreements once: 'Before I commit, confirm clearly what finished/fair looks like to you.'",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "08",
        "Manufactured Urgency ('Decide Right Now')",
        "Scammers, pushy dates, and manipulative peers love artificial countdowns because time pressure shuts down your "
        "prefrontal cortex (logic) and activates amygdala fear of missing out.",
        red_flag="'Tell me in the next 5 minutes or forget I asked' / 'Everyone else already paid, send your share right now.'",
        counter_move="Automatic rule: 'If you need an answer right this second, my answer has to be no. Give me till tomorrow if you want a real look.'",
        accent=C_EMERALD,
    )

    # Ch2 Page 5: Triangulation & Schrödinger's Joke + DM Breakdown
    y = b.start_light_page("CHAPTER 02  •  10 EVERYDAY TACTICS", "STATUS & BANTER GAMES")
    y = b.section_heading(
        y,
        "TACTICS 09 & 10  •  INDIRECT ATTACKS",
        "Triangulation & 'Schrödinger's Joke'",
        None,
    )
    y = b.concept_card(
        y,
        "09",
        "Triangulation (Manufacturing Competition & Doubt)",
        "Pulling a real or invented third party into a two-person dynamic to make you feel replaceable or outnumbered: "
        "<i>'My ex never made a big deal out of this'</i> or <i>'Honestly everyone in the group thinks you've changed lately.'</i>",
        red_flag="Vague phantom crowds ('everyone says', 'people noticed') used as authority so they don't own their own opinion.",
        counter_move="Call the phantom bluff calmly: 'Who specifically said that? Let's message them right now and clear it up.'",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y,
        "10",
        "Schrödinger's Joke (Passive-Aggressive 'Banter')",
        "Dropping an actual insult—about your looks, background, ambition, or relationship—and waiting to see the room's "
        "face before deciding whether they meant it seriously or hiding behind <i>'Chill bro, can't you take a joke?'</i>",
        red_flag="The 'jokes' always punch in one direction and target genuine sensitivities.",
        counter_move="Deadpan curiosity: 'Wait, I didn't catch the punchline—explain what you meant?' (Explaining a mean joke kills it in public.)",
        accent=C_COBALT,
    )
    y = b.dm_forensics_card(
        y,
        "WHATSAPP FORENSICS  •  TRIANGULATION + GUILT FLIP",
        "Rohan • Group Trip",
        [
            ("them", "tbh literally everyone in the group thinks ur acting weird & bougie for not splitting the villa upgrade. even Meera said ur killing the vibe 🤷‍♂️", "TRAP: Phantom crowd ('everyone') + named triangulation + status shaming"),
            ("you", "All good! My budget for the trip is ₹6k like we agreed Monday, so stick me on the standard room. Excited to see everyone Friday.", "COUNTER: Zero defense of character, ignores the 'Meera' bait completely, restates hard number"),
        ],
        "Notice how ignoring the triangulation hook starves the drama. If Meera actually has an issue, she has to say it with her own chest.",
    )

    # Ch2 Page 6: The Manipulation Emotional Radar
    y = b.start_light_page("CHAPTER 02  •  DIAGNOSTIC RADAR", "BODY-FIRST DETECTION")
    y = b.section_heading(
        y,
        "SOMATIC INTELLIGENCE  •  YOUR GUT KNOWS FIRST",
        "The Manipulation Radar: Decode Tactics by How You Feel",
        "Even when a manipulator's words sound polite and logical, your nervous system registers the hidden power play "
        "within seconds. Use your post-conversation emotional state as a forensic detector:",
    )
    y = b.comparison_table(
        y,
        ["What You Feel Afterward", "Most Likely Tactic Used", "Immediate 60-Second Reset Action"],
        [
            ["Foggy, doubting your own memory", "Gaslighting / Reality Rewrite", "Write down exact facts + timestamps immediately in private notes."],
            ["Apologizing when YOU brought up an issue", "DARVO Flip", "Stop defending. Say: 'Let's return to the original topic.'"],
            ["Weirdly indebted or 'owing' them fast", "Love-Bombing / Trojan Favor", "Slow down texting pace by 50%; decline next unsolicited gift."],
            ["Selfish for having basic personal needs", "Guilt-Tripping / Martyr Play", "Remind yourself: Disappointing someone is not harming them."],
            ["Panicked that you must decide in 5 mins", "Manufactured Urgency", "Enforce mandatory 24-hour cooling window on all big yeses."],
            ["Jealous, replaceable, or ganged-up on", "Triangulation", "Refuse comparison games; ask 'Who specifically?' if crowd-shamed."],
            ["Stung, yet told 'you can't take banter'", "Schrödinger's Joke", "Ask calmly: 'What did you mean by that?' with steady eye contact."],
        ],
        col_ratios=[0.30, 0.30, 0.40],
    )
    y = b.midnight_callout(
        y,
        "THE 3-EMOTION SIGNATURE",
        "Confusion + Guilt + Urgency = Manipulation.",
        "Healthy relationships—even during tough disagreements—leave you feeling <b>clear, respected, and unhurried</b>. "
        "Whenever an interaction leaves you simultaneously confused, guilty, and rushed, pause everything: someone is steering you.",
    )

    # ==================== CHAPTER 03 ====================
    b.draw_chapter_opener(
        3,
        "Part II • Reading Humans & Holding Frame",
        "60-Second Human Reading: Body Language & Micro-Expressions",
        "People spend 20 years rehearsing their words and facial expressions—yet forget that their limbic brain controls "
        "their feet, blink rate, vocal cords, and hands automatically. Learn to read the nervous system directly.",
        "ch03_body_language.jpg",
        [
            ("CALIBRATION", "The Baseline + 3-Cluster Rule", "Why amateur readers misread crossed arms—and how pros calibrate."),
            ("MICRO-LEAKS", "Feet, Eyes & Contempt", "Spot fake Duchenne smiles, exit-pointing feet, and hidden disrespect."),
            ("ROOM SCAN", "10-Second Hierarchy Read", "Walk into any party, meeting, or cafe and map power dynamics fast."),
        ],
    )

    # Ch3 Page 2: Baseline & The 3-Cluster Law
    y = b.start_light_page("CHAPTER 03  •  HUMAN READING", "FBI CALIBRATION PROTOCOL")
    y = b.section_heading(
        y,
        "FOUNDATION  •  HOW BEHAVIORAL ANALYSTS ACTUALLY WORK",
        "Stop Guessing Single Gestures: Baseline + Clusters",
        "TikTok body-language myths claim 'crossed arms = lying' or 'looking left = inventing.' Real behavioral analysts "
        "(like former FBI counterintelligence pros) know a single gesture can just mean cold AC. Truth lives in <b>shifts from baseline</b>.",
    )
    y = b.concept_card(
        y,
        "STEP 1",
        "Establish a 60-Second Neutral Baseline First",
        "Spend the first minute asking harmless, zero-threat small talk ('How was traffic?', 'Have you tried the iced matcha here?'). "
        "Observe their natural blink speed, hand movement, posture, and vocal rhythm when they have zero reason to lie.",
        red_flag="Only flag a behavior when you ask a sensitive question ('Did you talk to Maya after the party?') and their body suddenly freezes or spikes away from baseline.",
        counter_move="Ask one unexpected follow-up question and watch the first 0.5 seconds before their conscious mask catches up.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "STEP 2",
        "The Rule of 3 (Behavioral Clusters + Context)",
        "Never convict someone in your head over one itch on their nose. Look for a <b>cluster of 3+ stress signals within "
        "5 seconds</b>: e.g., sudden foot pull-back + collar touch + overly formal phrasing.",
        red_flag="Sudden stillness (limbic freeze) is actually a bigger deception/stress tell than excessive fidgeting.",
        counter_move="Never announce what you spotted ('Your neck touch means you're nervous!'). Keep your read completely silent.",
        accent=C_VIOLET,
    )
    y = b.two_col_bento(
        y,
        [
            (
                "HONESTY GRAVITY",
                "Timing Synchronization",
                "Genuine emotion fires <i>before or exact millisecond with</i> words (slamming table right as saying 'I'm mad'). "
                "Faked emotion arrives 0.5s <i>after</i> the words ('I'm so happy for you!' ... delayed stiff smile).",
                C_EMERALD,
            ),
            (
                "LIMBIC HONESTY HIERARCHY",
                "Further From Brain = More Honest",
                "Faces lie easiest. Hands lie less. Torso and feet almost never lie—because evolution wired legs to orient "
                "toward desires and away from threats automatically.",
                C_GOLD,
            ),
        ],
    )

    # Ch3 Page 3: Feet, Torso & Space Tells
    y = b.start_light_page("CHAPTER 03  •  HUMAN READING", "LOWER-BODY & TORSO LEAKS")
    y = b.section_heading(
        y,
        "SOMATIC VECTORS  •  WHERE ATTENTION TRULY POINTS",
        "Decoding Feet, Torso Shielding & Hand Confidence",
        None,
    )
    y = b.concept_card(
        y,
        "01",
        "The Foot-Direction Vector (The Exit Tell)",
        "When two people talk in a hallway or party, look casually down for half a second. If their face is smiling at you "
        "but one foot is pivoted toward the door or elevator, they mentally left the conversation two minutes ago. If both "
        "feet and belt-buckle square directly toward you, you hold their genuine engagement.",
        red_flag="In a 3-person circle, if the other two angle their feet toward each other forming a closed V that excludes your shoes, they want a private chat.",
        counter_move="Wrap up cleanly on a high note ('Great catching up, I'm grabbing water!') before overstaying—instant high social IQ.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "02",
        "Ventral Fronting vs. Ventral Shielding",
        "Our chest and stomach (the <i>ventral side</i>) house our vital organs. When people feel comfortable and trust you, "
        "they lean openly forward. The exact second you mention a topic or person they dislike, watch them subtly cross a "
        "laptop, iced coffee cup, tote bag, or folded arm across their chest as a subconscious barrier.",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y,
        "03",
        "Thumbs, Hands & 'Turtle-Necking'",
        "<b>Visible Thumbs / Steepled Fingers:</b> High certainty and comfort.<br/>"
        "<b>Hands Vanishing Under Table / Thumbs Tucked Inside Fists:</b> Sudden drop in confidence or withholding information.<br/>"
        "<b>Shoulder-Shrug 'Turtle Effect':</b> Shoulders creeping slightly toward ears while saying 'Yeah totally, no problem'—classic sign they feel trapped or unconvinced.",
        accent=C_EMERALD,
    )

    # Ch3 Page 4: Micro-Expressions & Eye Cues
    y = b.start_light_page("CHAPTER 03  •  HUMAN READING", "MICRO-EXPRESSIONS & EYES")
    y = b.section_heading(
        y,
        "FACIAL FORENSICS  •  0.2-SECOND EMOTIONAL FLASHES",
        "Micro-Expressions: Spotting Contempt & Fake Warmth",
        "Pioneered by psychologist Dr. Paul Ekman, <b>micro-expressions</b> are involuntary facial flashes lasting 1/5th of "
        "a second when someone tries to conceal a strong emotion. Two matter above all others for self-defense:",
    )
    y = b.concept_card(
        y,
        "ALERT",
        "Contempt: The Single Most Dangerous Facial Signal",
        "Fear, anger, and sadness are symmetrical on both sides of the face. <b>Contempt is the ONLY asymmetrical universal "
        "micro-expression</b>: one corner of the lip pulls tight and slightly upward (a half-smirk/sneer). Relationship "
        "researchers found contempt is the #1 predictor of relationship destruction and secret hostility.",
        red_flag="You share good news or an earnest opinion, and for 0.3 seconds one side of a friend's or partner's mouth twitches into a smirk before turning polite.",
        counter_move="Log it permanently. Someone who feels contempt does not respect you as an equal—never hand them vulnerability.",
        accent=C_ROSE,
    )
    y = b.concept_card(
        y,
        "SMILE",
        "The Duchenne Smile Test (Mouth vs. Orbitularis Muscle)",
        "Anyone can pull their mouth corners wide on command (zygomatic major muscle). Only genuine warmth involuntarily "
        "contracts the outer eye ring, lifting the cheeks and crinkling the outer corners of the eyes.",
        red_flag="'Flashbulb smile'—mouth snaps wide instantly for photos or greetings while upper cheeks and eyes stay icy flat, then drops abruptly.",
        counter_move="Treat performative warmth politely, never confuse social polish with loyalty.",
        accent=C_COBALT,
    )
    y = b.comparison_table(
        y,
        ["Eye / Gaze Pattern", "Psychological Meaning", "How To Respond"],
        [
            ["Unblinking Predator Stare", "Dominance test or rehearsal-monitoring (watching if you buy their lie)", "Hold calm soft eye contact at bridge of their nose; don't flinch down."],
            ["Blink-Rate Spike (2–3x normal)", "Sudden limbic stress—topic hit a nerve or hidden anxiety", "Slow down and gently probe that exact topic further."],
            ["Eye-Blocking (Extended lid close / rub)", "Brain subconsciously blocking out something it dislikes hearing", "Pause and ask: 'Looks like you have reservations about that part?'"],
            ["Breaking Gaze Downward vs. Sideways", "Down = shame/emotional weight; crisp sideways = normal thought recall", "Notice emotional drop when discussing specific promises."],
        ],
        col_ratios=[0.28, 0.38, 0.34],
    )

    # Ch3 Page 5: Pacifiers, Vocal Pitch & Verbal Leaks
    y = b.start_light_page("CHAPTER 03  •  HUMAN READING", "VOCAL & VERBAL LEAKS")
    y = b.section_heading(
        y,
        "AUDITORY FORENSICS  •  EVEN OVER PHONE CALLS",
        "Self-Soothing Pacifiers, Pitch Tightening & Word Leaks",
        "When someone lies or conceals guilt, cognitive load skyrockets and the vagus nerve craves physical soothing.",
    )
    y = b.concept_card(
        y,
        "04",
        "Limbic Self-Soothing ('Pacifier' Touches)",
        "Watch what hands do right after a direct question: touching the suprasternal notch (hollow at the base of the "
        "throat), rubbing the back of the neck, ventilating a shirt collar, twisting rings/watches, or pressing lips completely "
        "invisible into a thin line (<i>lip compression</i> = literally holding words back).",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y,
        "05",
        "Vocal Cord Tightening & Tempo Shifts",
        "Stress constricts vocal membranes, nudging pitch 10–15% higher, triggering sudden throat-clearing right before "
        "answering, or rushing rapidly past the dishonest clause to reach safe truth faster.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "06",
        "Three Classic Linguistic Deception Tells",
        "<b>1. Non-Answer Answers:</b> 'Why would I ever do that to you? You know how loyal I am!' (Notice: never actually said 'No, I didn't do it.')<br/>"
        "<b>2. Pronoun Distancing:</b> Dropping 'I' when guilty—'Mistakes happened with the budget' instead of 'I miscalculated.'<br/>"
        "<b>3. Overly Specific Unasked Alibis:</b> Giving 12 chronological details about traffic and chargers when you simply asked 'Hey, everything good?'",
        red_flag="Answering a simple Yes/No question with moral indignation ('Wow, nice to know you don't trust me').",
        counter_move="Calmly repeat: 'I'm not attacking you—just asking a simple yes or no.'",
        accent=C_ROSE,
    )

    # Ch3 Page 6: Reading Any Room in 10 Seconds
    y = b.start_light_page("CHAPTER 03  •  PRACTICE LAB", "10-SECOND ROOM MASTERY")
    y = b.section_heading(
        y,
        "SOCIAL RADAR  •  WALK IN LIKE AN INSIDER",
        "How to Read Any Room or Group in 10 Seconds Flat",
        "Next time you enter a house party, college club meeting, startup office, or dinner table, run this silent 4-step scan:",
    )
    y = b.two_col_bento(
        y,
        [
            (
                "SCAN 01 • THE LAUGH-GAZE TEST",
                "Spot the Real Group Leader Instantly",
                "Whenever someone cracks a joke and the group laughs, people instinctively glance first at the person whose "
                "approval they value—or fear—most. And in a duo, whoever the group looks at starts holding the real social gravity.",
                C_COBALT,
            ),
            (
                "SCAN 02 • TERRITORIAL EXPANSION",
                "Who Owns Physical Space Calmly?",
                "Insecure loudmouths move fast and jerky. True high-status individuals move ~20% slower, rest arms comfortably "
                "without shrinking inward, and leave space between their elbows and torso.",
                C_VIOLET,
            ),
        ],
    )
    y = b.two_col_bento(
        y,
        [
            (
                "SCAN 03 • MIRRORING RAPPORT",
                "Who Is Synced With Whom?",
                "Allies unconsciously mirror posture, drink-sip timing, and vocal cadence within 90 seconds. If you shift "
                "posture slightly and someone mirrors within 10 seconds, they are locked into your frame.",
                C_EMERALD,
            ),
            (
                "SCAN 04 • ENERGY DRAINS AT EDGES",
                "Spot Tension Before Sitting Down",
                "Look for parallel shoulders with zero eye contact between two seated neighbors—silent post-argument frost. "
                "Never sit directly between unresolved crossfire.",
                C_GOLD,
            ),
        ],
    )
    y = b.checklist_card(
        y,
        "24-Hour Field Lab: Mute-Mode Observation Drill",
        "Practice these 3 micro-reps tomorrow without telling anyone:",
        [
            "<b>Rep 1 (Coffee / Canteen):</b> Check the shoe directions of 3 pairs of people talking. Guess who wants to leave first—then watch if they exit within 2 minutes.",
            "<b>Rep 2 (Group Setting):</b> Tell a light story or watch a joke land; note whose eyes the loudest talker checks for validation.",
            "<b>Rep 3 (Self-Check):</b> Catch yourself whenever your shoulders creep up or you nod rapidly like a bobblehead while listening—drop your shoulders and nod once slowly instead.",
        ],
    )

    # ==================== CHAPTER 04 ====================
    b.draw_chapter_opener(
        4,
        "Part II • Reading Humans & Holding Frame",
        "Frame Control, Quiet Aura & Unshakeable Dominance",
        "Every human interaction has an invisible 'frame'—the unspoken agreement of whose reality, emotional tempo, and "
        "standards govern the moment. Whoever stays calmer and needs less external validation owns the room.",
        "ch04_frame_control.jpg",
        [
            ("THE LAW", "Least Emotional Reactivity", "Why losing your cool hands the steering wheel straight to your opponent."),
            ("AURA HABITS", "The 3-Second Silence Hold", "Micro-shifts in voice speed, inflection, and eye stillness that command respect."),
            ("ARMOR MODES", "Grey Rock, Yellow Rock & Fogging", "Impenetrable psychological shields for toxic people you can't avoid."),
        ],
    )

    # Ch4 Page 2: Physics of Social Frame
    y = b.start_light_page("CHAPTER 04  •  FRAME & AURA", "PHYSICS OF SOCIAL POWER")
    y = b.section_heading(
        y,
        "CORE DOCTRINE  •  WHY QUIET CONFIDENCE WINS",
        "The Law of Frame: Reactivity Is Surrender",
        "Gen-Z calls it <b>aura</b>; behavioral psychologists call it <b>frame control</b>. When two nervous systems meet, "
        "mirror neurons automatically synchronize toward whichever brain displays deeper certainty and lower threat reactivity.",
    )
    y = b.concept_card(
        y,
        "LAW 1",
        "Whoever Gets Triggered First Enters the Other Person's Frame",
        "Imagine someone throws a petty bait comment at you. If you snap back, justify your entire life story, or visibly "
        "fluster, they just proved they possess a remote control wired directly to your cortisol levels. If you pause, "
        "look at them with mild amusement, and stay completely unbothered, their bait falls flat on the floor.",
        red_flag="Thinking 'loudest voice = dominant.' Barking, interrupting, and chest-puffing are actually signs of low internal security.",
        counter_move="Lower your heart rate via one slow exhale through the nose before speaking a single syllable.",
        accent=C_COBALT,
    )
    y = b.two_col_bento(
        y,
        [
            (
                "REACTIVE FRAME (LOW AURA)",
                "Seeking Permission & Validation",
                "• Speaks 30% faster when challenged<br/>• Fills every awkward silence nervously<br/>• Over-explains simple decisions<br/>• Matches toxic energy with toxic energy",
                C_ROSE,
            ),
            (
                "SOVEREIGN FRAME (HIGH AURA)",
                "Self-Validated & Unhurried",
                "• Speaks 20% slower when tension rises<br/>• Lets awkward silences sit on the sender<br/>• States boundaries in one clean sentence<br/>• Willing to walk away calmly anytime",
                C_EMERALD,
            ),
        ],
    )
    y = b.midnight_callout(
        y,
        "REAL AURA DEFINITION",
        "Aura Isn't Arrogance. Aura Is Zero Neediness.",
        "Arrogant people desperately need everyone in the room to look up to them—which makes them shockingly easy to bait. "
        "True high-frame individuals treat respect as a calm baseline: warm to everyone, impressed by character, needy toward none.",
    )

    # Ch4 Page 3: High-Aura Micro-Behaviors
    y = b.start_light_page("CHAPTER 04  •  FRAME & AURA", "MICRO-BEHAVIORS OF GRAVITY")
    y = b.section_heading(
        y,
        "TACTICAL PRESENCE  •  3 INSTANT UPGRADES",
        "Three Micro-Habits That Multiply Respect Overnight",
        None,
    )
    y = b.concept_card(
        y,
        "01",
        "The 3-Second Silence Hold",
        "When someone drops an invasive question, a lowball offer, or a disrespectful comment, resist the urge to reply in "
        "0.2 seconds. Hold calm, neutral eye contact for <b>three full seconds</b> (count <i>one-thousand-one, one-thousand-two, "
        "one-thousand-three</i>). Human brains are terrified of social vacuum—half the time, the aggressor panics and walks "
        "back their own comment ('I mean, obviously up to you haha') before you even speak!",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y,
        "02",
        "Kill 'Upspeak' (Drop Your Final Pitch Downward)",
        "Under social pressure, people unconsciously raise their vocal pitch at the end of statements—turning boundaries "
        "into timid questions: <i>'I think my rate is ₹15k...?'</i> vs. dropping the last word downward like a period: "
        "<i>'My rate for the project is ₹15k.'</i> Downward inflection signals finality to the subconscious ear.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "03",
        "The 20% Deceleration Rule",
        "Watch footage of top negotiators, surgeons, or film characters with undeniable gravitas: when everyone else speeds "
        "up, they slow their hand gestures, head turns, and word cadence down by 20%. Rushing signals 'I'm afraid you'll "
        "stop listening before I finish.' Slowness signals 'My time and words carry weight.'",
        red_flag="Rapid-fire filler words ('like, basically, I just feel like maybe sort of...') dilute strong ideas by 50%.",
        counter_move="Replace every 'um / like' with a clean 1-second silent pause. Silence sounds 10x smarter than filler.",
        accent=C_EMERALD,
    )

    # Ch4 Page 4: Grey Rock vs Yellow Rock
    y = b.start_light_page("CHAPTER 04  •  FRAME & AURA", "GREY ROCK & YELLOW ROCK")
    y = b.section_heading(
        y,
        "DEFENSIVE CLOAKING  •  STARVING DRAMA VAMPIRES",
        "Grey Rock vs. Yellow Rock: Which Shield to Deploy",
        "What do you do when you CANNOT go full No-Contact—like a toxic roommate on a lease, a difficult relative, a "
        "project partner, or a narcissistic boss? You starve their reward circuit without starting a war.",
    )
    y = b.concept_card(
        y,
        "GREY",
        "The Classic Grey Rock Protocol (Zero-Emotion Camouflage)",
        "Become as dull, unmemorable, and unreactive as a grey pebble on a driveway. Share zero personal wins, zero romantic "
        "updates, zero complaints. Answer bait with flat, non-combative monosyllables: <i>'Oh, okay.' 'I see.' 'Makes sense.' 'Busy week, same old.'</i>",
        red_flag="Expect a brief 'extinction burst' in Week 1—manipulators poke slightly harder when their usual button stops working, right before getting bored and moving on.",
        counter_move="Never smirk proudly while Grey Rocking; genuine sleepy boredom is what makes them lose interest.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "YELW",
        "The Yellow Rock Upgrade (For Workplaces, Campus & Family)",
        "Pure Grey Rock can look 'cold or hostile' to HR, professors, or family elders if a covert manipulator cries that "
        "you're freezing them out. <b>Yellow Rock</b> adds a thin layer of sunny, customer-service warmth on top of zero "
        "personal substance: <i>'Hey! Good morning—yep, sent the slides at 10 AM! Hope your week goes great!'</i>",
        red_flag="Looking grumpy lets a manipulator paint YOU as the toxic one to outsiders.",
        counter_move="Pleasant smile + polite tone + iron wall around private info = completely unassailable in public.",
        accent=C_GOLD,
    )
    y = b.comparison_table(
        y,
        ["Context", "Wrong Move (Feeds Drama)", "Right Shield"],
        [
            ["Toxic ex texting 'How's life?'", "Typing 3 paragraphs about how much you've healed", "No-Contact (or ultra-brief Grey Rock if logistics exist)"],
            ["Drama-hunting college teammate", "Cold glaring silence they complain about to profs", "Yellow Rock: upbeat, brief, strictly task-focused"],
            ["Nosy relative fishing at weddings", "Getting visibly defensive about career/dating", "Yellow Rock: 'Keeping busy and enjoying it! Try the paneer?'"],
        ],
        col_ratios=[0.28, 0.36, 0.36],
    )

    # Ch4 Page 5: Broken Record & Psychological Fogging
    y = b.start_light_page("CHAPTER 04  •  FRAME & AURA", "BROKEN RECORD & FOGGING")
    y = b.section_heading(
        y,
        "BOUNDARY MECHANICS  •  HOW TO NEVER GET WORN DOWN",
        "The Broken Record & Psychological Fogging",
        "Pushy people win because most humans run out of new excuses by push #3 and cave in. Stop inventing new reasons.",
    )
    y = b.concept_card(
        y,
        "TECH 1",
        "The Calm Broken Record",
        "Pick one short, clean boundary sentence and repeat its core line gently—without escalating anger and without "
        "inventing new justifications—no matter how many angles they try. Giving three excuses hands a manipulator three "
        "locks to pick ('Well I can pick you up! Well stay just an hour!'). Repeating 'Tonight doesn't work for me' gives zero.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y,
        "TECH 2",
        "Psychological Fogging (Absorbing Attacks Like Mist)",
        "Developed in assertive psychology, <b>fogging</b> means calmly agreeing with any tiny kernel of truth—or their right "
        "to see it that way—while keeping your decision 100% unchanged. Think of punching fog: there is zero solid surface "
        "for their insult to push against!<br/><br/>"
        "• <i>Attack:</i> 'Ever since you started training/studying seriously, you've become boring and strict!'<br/>"
        "• <i>Fogging Counter:</i> 'Haha fair, I definitely keep a pretty strict schedule on weeknights—and I'm still heading home at 10.'",
        accent=C_VIOLET,
    )
    y = b.dm_forensics_card(
        y,
        "LIVE DIALOGUE BREAKDOWN  •  BROKEN RECORD IN ACTION",
        "Pushy Money-Borrower",
        [
            ("them", "Bro come on, just Spot me ₹5,000 till Friday, you literally just got your stipend! Don't you trust me??", "PUSH 1 + 2: Financial pocket-watching + loyalty guilt test"),
            ("you", "I hear you man, I just have a personal rule that I don't lend money to friends. Hope you get it sorted quick!", "COUNTER: Warm tone + impersonal personal policy ('I don't lend money') + zero argument about trust"),
        ],
        "Framing a boundary as a standing personal policy ('I don't lend money' / 'I don't share passwords') makes it non-personal and impossible to debate.",
    )

    # Ch4 Page 6: 8-Mile Shame Immunity
    y = b.start_light_page("CHAPTER 04  •  FRAME & AURA", "SHAME IMMUNITY")
    y = b.section_heading(
        y,
        "ULTIMATE LEVERAGE KILLER  •  OWNING IMPERFECTION",
        "Shame Immunity: Why Nobody Can Embarrass Someone Who Owns It",
        "Blackmail, roasting, and public shaming all depend on one hidden ingredient: your desperate effort to hide a flaw or mistake.",
    )
    y = b.concept_card(
        y,
        "RULE",
        "Instant Ownership Vaporizes Leverage (The 8-Mile Principle)",
        "If you show up 8 minutes late, spill iced coffee, mispronounce a word, or miss a detail—manipulative peers smell "
        "blood ONLY if you stammer excuses or get prickly. Own it in 4 relaxed words before anyone else finishes pointing:<br/>"
        "<b>'Yep, totally my bad—fixing it now.'</b> or <b>'Haha butchered that pronunciation—anyway, back to the point.'</b>",
        red_flag="Perfectionism makes you brittle; manipulators love brittle egos because one poke makes you dance.",
        counter_move="Treat minor embarrassment with a 2-second chuckle at yourself and move straight forward.",
        accent=C_EMERALD,
    )
    y = b.checklist_card(
        y,
        "Chapter 04 Aura Calibration Checklist",
        "Run these 5 checks before walking into any high-stakes room, date, or negotiation:",
        [
            "<b>Jaw & Shoulders Unclenched:</b> Drop shoulders 1 inch away from ears; let tongue rest softly on roof of mouth.",
            "<b>Outcome Independence:</b> Silently remind yourself: 'I prefer a great outcome here, and I am 100% fine walking away.'",
            "<b>3-Second Buffer Armed:</b> Commit to pausing 2–3 seconds before answering any provocative question.",
            "<b>Zero Unasked Justification:</b> State preferences cleanly without apologizing for having preferences.",
            "<b>Warm Eyes + Iron Spine:</b> Be the calmest, most courteous—and least pushable—person at the table.",
        ],
    )

    # ==================== CHAPTER 05 ====================
    b.draw_chapter_opener(
        5,
        "Part II • Reading Humans & Holding Frame",
        "Verbal Aikido: 30+ Word-for-Word Defense Scripts",
        "Knowing psychology in theory isn't enough when someone corners you in front of six people and your mind goes blank. "
        "Memorize a small arsenal of pre-loaded, surgical one-liners so composure fires on autopilot.",
        "ch05_defense_scripts.jpg",
        [
            ("NEVER J.A.D.E.", "Stop Explaining Yourself", "Why Justifying, Arguing, Defending, and Explaining hands away power."),
            ("SPOTLIGHT FLIPS", "Make Aggressors Sweat", "Short calibrated questions that put social awkwardness back on the bully."),
            ("PLUG & PLAY", "Exact Scripts For Every Arena", "Gaslighting, favors, interruptions, nosy questions & group roasts."),
        ],
    )

    # Ch5 Page 2: The JADE Trap
    y = b.start_light_page("CHAPTER 05  •  VERBAL AIKIDO", "THE J.A.D.E. TRAP")
    y = b.section_heading(
        y,
        "THE GOLDEN VERBAL RULE  •  MEMORIZE THIS ACRONYM",
        "Never J.A.D.E. With Bad-Faith People",
        "In healthy relationships, explaining your feelings builds closeness. With manipulative people, explaining your "
        "reasons hands them raw ammunition to twist, nitpick, and debate for two hours.",
    )
    y = b.comparison_table(
        y,
        ["Letter", "The Trap Move", "How Manipulators Exploit It", "Unplayable Replacement"],
        [
            ["J — Justify", "'I can't come because I have an exam & I'm tired...'", "Judges whether your reason is 'good enough' ('Exam isn't till Tuesday!')", "'Tonight doesn't work for me—have fun!'"],
            ["A — Argue", "Debating their twisted version of last week for 45 mins", "Drags you into mud where facts never mattered anyway", "'We clearly see that differently. Moving on.'"],
            ["D — Defend", "'I am NOT selfish! Remember when I drove you in May?!'", "Puts you on trial in THEIR courtroom proving your goodness", "'You're free to see it that way.'"],
            ["E — Explain", "Sending 3 voice notes unpacking your childhood triggers", "Maps your exact emotional buttons for future arguments", "'That's not something I'm up for.'"],
        ],
        col_ratios=[0.17, 0.27, 0.30, 0.26],
    )
    y = b.midnight_callout(
        y,
        "TATTOO THIS ON YOUR BRAIN",
        '"No" Is a Complete Sentence. "That Doesn\'t Work for Me" Is Its Polished Twin.',
        "Whenever you feel the urge to type a 6-line paragraph defending a totally reasonable boundary, delete 85% of it. "
        "Short, polite certainty leaves zero handles for anyone to grab.",
    )
    y = b.two_col_bento(
        y,
        [
            (
                "TONE DELIVERY KEY",
                "Zero Snark, Zero Tremble",
                "Even a brilliant script fails if delivered with an eye-roll or shaky anger. Deliver every script below "
                "like a calm airline pilot announcing mild turbulence.",
                C_COBALT,
            ),
            (
                "POST-SCRIPT SILENCE",
                "Stop Talking After the Period",
                "Say your one-line script, then close your mouth gently. Do NOT add nervous softeners ('...if that makes sense? sorry!!').",
                C_VIOLET,
            ),
        ],
    )

    # Ch5 Page 3: Scripts Set A — Gaslighting & Reality Twisting
    y = b.start_light_page("CHAPTER 05  •  VERBAL AIKIDO", "SCRIPTS • REALITY & GASLIGHTING")
    y = b.section_heading(
        y,
        "SCRIPT VAULT A  •  HOLDING YOUR REALITY",
        "Word-for-Word Counters to Gaslighting & Blame-Flips",
        None,
    )
    y = b.script_pair_card(
        y,
        "1. Classic Memory Denial ('I never said that / You're crazy')",
        "Yes you DID! Tuesday outside the library right after class, how can you lie to my face?!",
        "We remember that differently, and I'm confident in what happened. Let's focus on what we're doing next.",
        "Refuses a 40-minute courtroom debate over reality while signaling 100% unshakeable trust in your own memory.",
    )
    y = b.script_pair_card(
        y,
        "2. Sensitivity Shaming ('God, you're overreacting / too sensitive')",
        "I'm NOT overreacting, anyone would be mad if you did that!!",
        "I'm actually pretty calm—I'm just letting you know that doesn't fly with me.",
        "Delivered slowly, your calm demeanor visually disproves 'overreacting' while cementing the boundary.",
    )
    y = b.script_pair_card(
        y,
        "3. Non-Apology Blame Shift ('I'm sorry YOU felt hurt by it')",
        "Ugh fine whatever, let's just drop it.",
        "I'm good on apologies about my feelings—just let me know if I can count on the behavior changing.",
        "Slices straight past fake corporate-style apologies and pins accountability onto future action.",
    )

    # Ch5 Page 4: Scripts Set B — Guilt, Leeches & Urgency
    y = b.start_light_page("CHAPTER 05  •  VERBAL AIKIDO", "SCRIPTS • GUILT & PRESSURE")
    y = b.section_heading(
        y,
        "SCRIPT VAULT B  •  SAYING 'NO' WITH HIGH AURA",
        "Shutting Down Guilt-Trips, Favor Leeches & Urgency",
        None,
    )
    y = b.script_pair_card(
        y,
        "4. Scorekeeper Guilt-Trip ('After everything I've done for you...')",
        "That's unfair! I helped you move apartments last semester!",
        "I genuinely appreciate what you've done in the past, and I still can't take this on.",
        "Uses 'AND' instead of 'BUT'—validating gratitude without letting past favors purchase permanent obedience.",
    )
    y = b.script_pair_card(
        y,
        "5. Artificial Countdown Pressure ('Tell me right now or forget it')",
        "Wait okay hold on, let me cancel things—yeah fine count me in I guess...",
        "If you need an answer right this minute, it has to be a no. If tomorrow at noon works, I'll check my schedule.",
        "Instantly flips time-pressure back onto the person rushing you. Real opportunities survive 18 hours.",
    )
    y = b.script_pair_card(
        y,
        "6. Chronic 'Can I Copy Your Work / Free Labor' Leech",
        "Uh sorry my laptop is acting weird maybe later tonight...",
        "Can't share my file directly, happy to point you to the two sources I used so you can build yours fast.",
        "Protects your integrity and hours of effort with warm helpfulness—zero fake laptop excuses needed.",
    )

    # Ch5 Page 5: Scripts Set C — Interruptions, Nosiness & Condescension
    y = b.start_light_page("CHAPTER 05  •  VERBAL AIKIDO", "SCRIPTS • RESPECT & SPOTLIGHT FLIPS")
    y = b.section_heading(
        y,
        "SCRIPT VAULT C  •  HOLDING CONVERSATIONAL GROUND",
        "Interruptions, Secret-Fishing & Condescension",
        None,
    )
    y = b.script_pair_card(
        y,
        "7. Serial Interrupter Talking Over You in a Group",
        "(Trails off silently and stares at shoes while they hijack the point)",
        "Hold that thought for ten seconds, Kabir—let me finish my point, then I want to hear yours.",
        "Using their first name + 'then I want to hear yours' commands the floor firmly while looking gracious to everyone watching.",
    )
    y = b.script_pair_card(
        y,
        "8. Intrusive Secret-Fishing (Salary, Exes, Grades, Private Drama)",
        "Oh um well it's complicated, basically what happened was...",
        "(Slight smile) Curious—what makes you ask?",
        "The Spotlight Flip: forces nosey people to audition a legitimate reason for prying. If they push: 'Keeping that one private for now.'",
    )
    y = b.script_pair_card(
        y,
        "9. Patronizing / Mansplaining / Condescending Tone",
        "I literally already know that, I'm not stupid!",
        "Got the basics covered—let's skip ahead to the actual decision point.",
        "Signals competence effortlessly without sounding prickly or insecure.",
    )

    # Ch5 Page 6: Scripts Set D — Public Put-Downs & Roasts + Master Formula
    y = b.start_light_page("CHAPTER 05  •  VERBAL AIKIDO", "SCRIPTS • PUBLIC ROASTS & FORMULAS")
    y = b.section_heading(
        y,
        "SCRIPT VAULT D  •  SOCIAL GROUP IMMUNITY",
        "Neutralizing Backhanded Compliments & Group Digs",
        None,
    )
    y = b.script_pair_card(
        y,
        "10. Mean 'Joke' Dropped to Get a Laugh at Your Expense",
        "(Awkward fake laugh while dying inside or snapping an uglier insult back)",
        "(3-second calm look) 'Did you mean for that to sound helpful, or were you going for a dig?'",
        "Total silence falls on them. Either they mumble 'just joking' looking small, or admit malice.",
    )
    y = b.script_pair_card(
        y,
        "11. Backhanded Compliment ('You actually look good when you try!')",
        "Wait what's wrong with how I normally look?!",
        "(Warm amused smile) 'I'll take the second half of that sentence—thank you.'",
        "Shows razor-sharp awareness that you caught the barb while staying 10 levels too unbothered to bleed.",
    )
    y = b.midnight_callout(
        y,
        "POCKET CHEAT FORMULA  •  THE 4 UNIVERSAL SENTENCE STARTERS",
        "Forget Every Script? Any Situation Bows to These Four Lines:",
        "1. <b>The Clean Boundary:</b> <i>'That doesn't work for me, so I'm going to pass.'</i><br/>"
        "2. <b>The Spotlight Flip:</b> <i>'Help me understand—what did you mean by that?'</i><br/>"
        "3. <b>The Fogging Shield:</b> <i>'You might be right about that—and my decision stays the same.'</i><br/>"
        "4. <b>The Time Circuit-Breaker:</b> <i>'Let me sit with that and get back to you tomorrow.'</i>",
    )
