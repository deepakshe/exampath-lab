from ebook.design_engine import (
    MARGIN_X, CONTENT_W,
    C_CARD, C_BORDER, C_INK, C_SLATE,
    C_COBALT, C_COBALT_LIGHT, C_COBALT_BORDER,
    C_VIOLET, C_ROSE, C_EMERALD, C_GOLD,
    make_style, draw_para,
)
from ebook.diagrams import (
    draw_dopamine_graph,
    draw_circle_tiers,
    draw_charisma_quadrant,
    draw_back_cover,
)


def render_chapters_6_to_workbook(b):
    # ==================== CHAPTER 06 (7 PAGES) ====================
    b.draw_chapter_opener(
        6,
        "Part III • Modern Gen-Z Arenas",
        "Digital & Situationship Warfare: IG, Snap & Dopamine",
        "80% of modern psychological manipulation never happens face-to-face—it happens through 'Delivered 6h ago,' "
        "curated Close Friends stories, 1:45 AM breadcrumbs, and variable-ratio dopamine conditioning.",
        "ch06_digital_dating.jpg",
        [
            ("NEUROSCIENCE", "The Slot-Machine Brain", "Why hot-and-cold texting hooks harder than steady affection."),
            ("7 MIND GAMES", "Breadcrumbing & Orbiting", "Decode soft-ghosting, story-baiting, benching & hoovering."),
            ("REAL CHATS", "2 AM DM Forensics", "Exact high-self-respect moves that protect your peace."),
        ],
    )

    # Ch6 P2
    y = b.start_light_page("CHAPTER 06  •  DIGITAL & DATING", "DOPAMINE CONDITIONING")
    y = b.section_heading(
        y,
        "BEHAVIORAL NEUROSCIENCE  •  VARIABLE-RATIO REWARDS",
        "Why Hot-and-Cold Situationships Feel Like Withdrawal",
        "In the 1950s, psychologist B.F. Skinner proved that brains press a lever 3x more obsessively when rewards drop "
        "<b>unpredictably</b> than when rewards arrive every single time. Casinos run on this—and so do toxic situationships.",
    )
    y = draw_dopamine_graph(b, y)
    y = b.concept_card(
        y,
        "TRAP",
        "Mistaking Anxiety Spikes for 'Insane Chemistry'",
        "When someone texts nonstop Monday, vanishes Wednesday, watches your IG Story in 4 minutes without replying, then "
        "drops a sweet voice note Saturday night—that rush in your chest isn't soulmate magic. It is <b>cortisol relief + dopamine</b>.",
        red_flag="Peaceful, consistent partners feel 'too calm' at first because your nervous system got calibrated to chaos.",
        counter_move="Rename 'butterflies' accurately: calm warmth = safety; stomach knots checking 'Active Now' = threat alarm.",
        accent=C_VIOLET,
    )

    # Ch6 P3
    y = b.start_light_page("CHAPTER 06  •  DIGITAL & DATING", "6 MODERN DIGITAL GAMES")
    y = b.section_heading(y, "PATTERN TAXONOMY  •  IG, WHATSAPP & SNAPCHAT", "Decoding the 6 Signature Gen-Z Digital Mind Games", None)
    y = b.two_col_bento(y, [
        ("01 • BREADCRUMBING", "Minimum Effort to Keep You Parked", "Sending random reels, 'hey stranger', or fire emojis every 9 days with zero date plans—just checking you're still on their backup bench.", C_ROSE),
        ("02 • ORBITING", "Ghosting Texts, Haunting Stories", "Leaving your actual message unanswered for days while watching every Instagram Story within 5 minutes so you can't forget them.", C_VIOLET),
    ])
    y = b.two_col_bento(y, [
        ("03 • CLOSE-FRIENDS BAITING", "Engineered Jealousy Traps", "Posting a cryptic song lyric, two drinks at dinner, or an inside joke on Green-Circle Close Friends aimed at making ONE person swipe up.", C_GOLD),
        ("04 • 2 AM TRAUMA DUMPING", "Midnight Glue, Daytime Ghost", "Confessing deep insecurities at 1:30 AM to manufacture fast intimacy—then acting distant and 'bad at texting' at 2 PM next day.", C_COBALT),
    ])
    y = b.two_col_bento(y, [
        ("05 • SOFT-GHOSTING", "Heart-Reacting as an Exit", "Tapping 'Liked a message' repeatedly on real effort so technically they 'replied' while starving real connection.", C_ROSE),
        ("06 • NO-CONTACT HOOVERING", "Testing Unlocked Doors", "'Had a crazy dream about u' or liking a 2024 post right when your nervous system finally detached and moved forward.", C_EMERALD),
    ])

    # Ch6 P4
    y = b.start_light_page("CHAPTER 06  •  DIGITAL & DATING", "REAL DM FORENSICS")
    y = b.section_heading(y, "TEXT SCREENSHOT LAB  •  DON'T TAKE THE BAIT", "Annotated DM Breakdowns: Breadcrumb & Flake Plays", None)
    y = b.dm_forensics_card(
        y,
        "CASE A  •  THE 12:48 AM LOW-EFFORT BREADCRUMB",
        "12:48 AM • Delivered",
        [
            ("them", "heyyy stranger 👀 miss talking to u, wyd rn??", "12:48 AM AFTER 11 DAYS OF SILENCE — Checking ego supply with zero plan"),
            ("you", "(Read at 9:30 AM next morning) Hey! Doing great, slammed with projects this week. Hope you're well!", "HIGH-SELF-RESPECT REPLY: Warm, zero bitterness, zero midnight availability, closes loop"),
        ],
        "Never reply at 1 AM to someone who ignored you in daylight—and never send an angry paragraph ('Oh NOW you remember me?!') proving you waited.",
    )
    y = b.dm_forensics_card(
        y,
        "CASE B  •  LAST-MINUTE FLAKE + FUTURE-FAKING",
        "Friday • 6:15 PM",
        [
            ("them", "ughh today got crazy hectic im dead 😭 raincheck tn?? promise i'll make it up to u next week!!", "FLAKE WITH ZERO CONCRETE REPLACEMENT DAY OR TIME"),
            ("you", "No stress, get some rest! Let me know once your schedule settles next week.", "COUNTER: Polite + puts 100% of rescheduling ball in their court—then go enjoy your night"),
        ],
        "When someone cancels without offering a concrete swap ('Can we do Tuesday at 7 instead?'), stop initiating completely.",
    )

    # Ch6 P5
    y = b.start_light_page("CHAPTER 06  •  DIGITAL & DATING", "HOOVERING & NO-CONTACT")
    y = b.section_heading(
        y,
        "BREAKING TRAUMA BONDS  •  WHY EXES TEXT WHEN YOU HEAL",
        "Surviving the Hoover Wave & Holding Clean No-Contact",
        "Named after the vacuum brand, <b>hoovering</b> is the predictable pull-back play toxic exes or flings run the moment "
        "they sense their emotional lease inside your head expiring.",
    )
    y = b.script_pair_card(
        y,
        "1. The Nostalgia Bait ('Just passed our old coffee spot, hope ur good')",
        "Omg stop I literally thought about that place yesterday too!! How have you been??",
        "(Either zero reply—or if closure needed): 'Hope you're doing well too! Take care.'",
        "'Take care' is polite, dignified, and unmistakably final—zero open question mark to restart the cycle.",
    )
    y = b.script_pair_card(
        y,
        "2. The Crisis / Guilt Hoover ('Going through the worst week, only u understand me')",
        "Wait what happened?! Call me right now I'm here for you!!",
        "Really sorry to hear things are heavy right now. Hope family and close friends around you can support—wishing you the best.",
        "Compassion without re-enlisting as their unpaid 2 AM emotional therapist.",
    )
    y = b.midnight_callout(
        y,
        "NEURAL WITHDRAWAL REALITY",
        "Days 4 to 11 of No-Contact Peak Hardest—Then Drop Fast.",
        "Brain-scan studies show romantic withdrawal lights up the exact same craving centers as nicotine withdrawal. "
        "Do NOT mistake Day-7 craving for 'a sign we're meant to be.' Ride past Day 14 and clarity floods back.",
    )

    # Ch6 P6
    y = b.start_light_page("CHAPTER 06  •  DIGITAL & DATING", "THE 14-DAY VETTING RULE")
    y = b.section_heading(
        y,
        "DATING IMMUNITY  •  VET WITHOUT BECOMING CYNICAL",
        "The 14-Day Action Audit & Digital Peace Protocol",
        "Put an imaginary mute button on sweet compliments for two weeks and track purely observable actions:",
    )
    y = b.comparison_table(
        y,
        ["Green Flag (Secure High-Value)", "Manipulation / Situationship Flag", "Your Optimal Move"],
        [
            ["Plans dates 2–4 days ahead and shows up on time", "'Let's hang sometime!' + last-minute 10 PM 'wyd' texts", "Keep prime evenings reserved strictly for confirmed plans."],
            ["Consistent warm pace whether busy or free", "6 hours of nonstop texting -> 3 days of weird vanishing", "Match consistency; never chase dips with double-texts."],
            ["Respects your sleep, exams, work & boundaries", "Sulks if you don't reply within 20 mins during work", "State rhythm early: 'Phones off during deep study blocks.'"],
            ["Speaks fairly even about past relationships", "'Every single one of my exes was psycho/obsessed'", "Exit—that is how they will describe you in 6 months."],
            ["Clarity on exclusivity & intentions when asked", "'Why put labels on a vibe? Let's just go with the flow'", "Walk if you want real commitment; 'flow' benefits only them."],
        ],
        col_ratios=[0.33, 0.36, 0.31],
    )
    y = b.two_col_bento(y, [
        ("MUTE > BLOCK", "Silent Nervous-System Hygiene", "Muting Stories, Notes, and Posts removes someone from your eyes with zero notification drama they can screenshot.", C_COBALT),
        ("THE ZERO DOUBLE-TEXT RULE", "Treat Silence as an Answer", "If a clear invite sits on Delivered for 48 hours while they post Stories, you already received your answer. Keep your dignity.", C_EMERALD),
    ])

    # ==================== CHAPTER 07 (6 PAGES) ====================
    b.draw_chapter_opener(
        7,
        "Part III • Modern Gen-Z Arenas",
        "Campus, Friend-Group & Clout Politics: Spotting Snakes",
        "The sharpest stings rarely come from strangers—they come from the 'friend' clapping half a beat too late when you "
        "win, quietly trading your private vulnerabilities for social currency at the next table.",
        "ch07_friend_group_clout.jpg",
        [
            ("FRENEMIES", "Secret Envy Signals", "5 micro-tells of a friend who roots for you—as long as you don't pass them."),
            ("GROUP CHATS", "Dogpiling & Scapegoats", "How cliques enforce hierarchy through 'banter' and how to flip it."),
            ("ACCESS VAULT", "The 4-Tier Circle System", "Stop handing Tier-1 secrets to Tier-3 party acquaintances."),
        ],
    )

    # Ch7 P2
    y = b.start_light_page("CHAPTER 07  •  FRIEND-GROUP POLITICS", "FRENEMY FORENSICS")
    y = b.section_heading(y, "COVERT COMPETITION  •  HIDDEN ENVY IN CLOSE CIRCLES", "Three Signs a 'Friend' Secretly Competes With You", None)
    y = b.concept_card(
        y, "01", "The Good-News Test ('Freudenfreude' Deficit)",
        "Almost anyone can sit with you when you're heartbroken—because your struggle never threatens an insecure ego. "
        "The real loyalty X-ray is sharing a big win (internship, fitness transformation, new partner) and watching their "
        "<b>first 2 seconds</b>: genuine warmth vs. instant subject change or subtle minimizing.",
        red_flag="'Oh nice! Though honestly they hire anyone for that role / Just wait till the workload ruins your sleep.'",
        counter_move="Stop bringing fresh, fragile wins to people who subtly tax your joy.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y, "02", "The Gossip Broker Law: 'Who Spills TO You Spills ABOUT You'",
        "When someone whispers <i>'Swear you won't tell a soul...'</i> before exposing another friend's private struggle, "
        "never flatter yourself that you're the one exception. You are watching their exact operating system in HD.",
        red_flag="They bond fastest over mutual hating and dissect whoever left the cafe table 45 seconds ago.",
        counter_move="Neutralize cleanly: 'Damn, hope things work out for them' + immediate topic pivot.",
        accent=C_ROSE,
    )
    y = b.concept_card(
        y, "03", "Status Chameleons Around 'Higher-Clout' Crowds",
        "Watch friends who act sweet one-on-one, yet suddenly mock your outfit, major, or stories the instant someone "
        "popular, wealthy, or attractive pulls up a chair—using you as a stepping stool.",
        red_flag="Chronic one-directional teasing that only activates in front of an audience.",
        counter_move="Calm spotlight: 'Crazy how your jokes always flip when new people sit down, bro.' (Say it with an easy grin.)",
        accent=C_VIOLET,
    )

    # Ch7 P3
    y = b.start_light_page("CHAPTER 07  •  FRIEND-GROUP POLITICS", "GROUP DYNAMICS & CLOUT")
    y = b.section_heading(y, "CLIQUE MECHANICS  •  SCAPEGOATING & EXCLUSION", "Handling Group-Chat Roasts, Clout Leeches & Roommates", None)
    y = b.dm_forensics_card(
        y,
        "GROUP CHAT FORENSICS  •  SHUTTING DOWN PUBLIC PILE-ONS",
        "Saturday Plans (8 Members)",
        [
            ("them", "lmaooo don't invite @You to the pitch mixer, bro's gonna bore the founders to death talking about spreadsheets 💀😂", "GROUP STATUS TEST: Framing disrespect as comedy expecting you to laugh timidly"),
            ("you", "Haha wild take coming from the guy who asked me to fix his resume last Tuesday. Have fun tonight boys, catching up tomorrow!", "UNPLAYABLE FLIP: Light playful receipt + zero emotional hurt + effortless exit"),
        ],
        "Notice the magic ratio: 0% anger, 100% playful truth. The room laughs WITH you, and the instigator thinks twice next time.",
    )
    y = b.two_col_bento(y, [
        ("ROOMMATE / DORM BOUNDARIES", "Set Rules in Week 1, Not Month 4", "Resentment festers when you act 'super chill' early then explode in November. Agree upfront on headphones after 11 PM, borrowed items, and split expenses on Day 2.", C_COBALT),
        ("CLOUT & NETWORK LEECHES", "Watch Who Shows Up Off-Season", "Users text purely when you host parties, hold club passes, or know recruiters. Track who grabs normal Tuesday coffee when you have nothing to hand out.", C_EMERALD),
    ])
    y = b.midnight_callout(
        y, "SOCIAL GRAVITY RULE", "Never Beg for a Seat at a Table Built on Excluding People.",
        "If a friend group runs on subtle exclusion, secret sub-group chats, and rotating scapegoats—winning their approval "
        "just means waiting your turn in the hot seat. Build independent friendships across 3 separate circles (gym, career, hobby).",
    )

    # Ch7 P4
    y = b.start_light_page("CHAPTER 07  •  FRIEND-GROUP POLITICS", "THE 4-TIER ACCESS VAULT")
    y = b.section_heading(
        y, "SOCIAL ARCHITECTURE  •  ZERO FUTURE BETRAYALS",
        "The 4-Tier Inner-Circle Vault & The 'Slow Fade' Exit",
        "Protect your peace by matching trust levels strictly to observed time-tested character—never to 'vibes':",
    )
    y = draw_circle_tiers(b, y)
    y = b.concept_card(
        y, "EXIT", "How to Outgrow a Toxic Circle Without Starting a Smear Campaign",
        "Never deliver a fiery 'You guys are fake!' speech when leaving a manipulative friend group—they will screenshot it "
        "and bond over villainizing you for six months. Run the <b>Gradual Slow Fade</b>: stay pleasant in hallways, decline "
        "3 of 4 chaotic hangouts ('swamped with deadlines!'), stop sharing personal updates, and quietly upgrade your environment.",
        accent=C_EMERALD,
    )

    # Ch7 P5: Campus & Social Circle Scripts + Case Study
    y = b.start_light_page("CHAPTER 07  •  FRIEND-GROUP POLITICS", "SOCIAL SCRIPTS & CASE LAB")
    y = b.section_heading(y, "APPLIED SOCIAL DEFENSE  •  EXACT RESPONSES", "Campus & Friend-Group Scripts + Real Case Breakdown", None)
    y = b.script_pair_card(
        y,
        "1. Friend Constantly Dumping 2-Hour Toxic Ex Drama Without Asking About You",
        "Ugh I can't listen to you complain about him for the 19th time, block him already!!",
        "Love you bro, and I want to be honest—I don't have the mental bandwidth to unpack X today. Down to grab food and talk about literally anything else though!",
        "Warm affection + hard boundary on emotional dumping protects your energy without blowing up the friendship.",
    )
    y = b.script_pair_card(
        y,
        "2. Chronic Bill-Splitter / Moocher 'Forgetting' Wallet or Ordering Expensive Extras",
        "(Quietly paying ₹900 extra every weekend while seething inside)",
        "(To waiter, smiling before menus close): 'Could we do separate checks for my items today? Makes tracking super easy.'",
        "Clean pre-emptive structural boundary before food arrives—zero awkward Venmo/UPI chasing for three weeks.",
    )
    y = b.concept_card(
        y, "CASE", "Field Study: 'The Secret Sub-Group Chat'",
        "Dev realizes three guys in his 6-person hostel squad started a separate chat and subtly drop inside jokes to make "
        "everyone else feel left out. Instead of asking hurt questions ('Why wasn't I invited?'), Dev shows zero reaction, "
        "starts hitting evening boxing + hackathons with sharper peers, and posts nothing performative. Within 3 weeks, two "
        "members of the clique start texting Dev trying to join <i>his</i> new plans. <b>Lesson: Scarcity + zero neediness flips gravity.</b>",
        accent=C_VIOLET,
    )

    # ==================== CHAPTER 08 (6 PAGES) ====================
    b.draw_chapter_opener(
        8,
        "Part III • Modern Gen-Z Arenas",
        "Internships, Bosses & Early-Career Power Games",
        "Early in your career, manipulative managers and competitive peers bet heavily on your fear of seeming 'difficult.' "
        "Master clean professional armor so you build massive reputation without ever getting exploited.",
        "ch08_workplace_authority.jpg",
        [
            ("CORPORATE TRAPS", "'We're Like a Family Here'", "Spot unpaid-overtime guilt, dangling promotions & blame-shifting."),
            ("PAPER TRAILS", "Professional Receipts", "Polite Slack & email recaps that stop credit-theft cold."),
            ("EXECUTIVE AURA", "Speak Like Leadership", "Retire submissive phrases and negotiate rates without flinching."),
        ],
    )

    # Ch8 P2
    y = b.start_light_page("CHAPTER 08  •  CAREER POWER DYNAMICS", "WORKPLACE MANIPULATION")
    y = b.section_heading(y, "EARLY-CAREER ARMOR  •  THREE CLASSIC TRAPS", "Spotting Exploitative Dynamics in Startups & Offices", None)
    y = b.concept_card(
        y, "01", "The 'We're a Family' Guilt Funnel & Scope Creep",
        "High-trust companies call themselves a <i>high-performing team</i>—families don't do Q4 layoffs. Manipulative leads "
        "pair warm family talk + cheap praise ('You're the only one I trust with this!') to offload unpaid weekend labor.",
        red_flag="Chronic Friday 5:45 PM 'emergencies' caused by someone else's poor planning.",
        counter_move="Priority Trade-Off Script: 'Happy to jump on X! Between Deliverable A and B due Monday, which would you like me to push back to fit X in?'",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y, "02", "Credit Poaching ('Send Me Your Deck Before the Call')",
        "A senior asks for your raw research privately, deletes your name from slide 1, and presents your breakthrough to "
        "directors as their own brainstorm.",
        red_flag="They praise you 1-on-1 while keeping you uninvited or silent in leadership rooms.",
        counter_move="Share work in visible project channels ('Dropping my Q3 analysis deck here ahead of 2 PM sync—cc @Director!') and speak smoothly to your data.",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y, "03", "The Dangling Carrot ('Crush Next Quarter & We'll Talk Title')",
        "Vague verbal promises of stipends, full-time conversion, or raises with zero written KPIs—pushed forward every 90 days.",
        red_flag="Allergic reaction whenever you ask to write down measurable targets.",
        counter_move="Pin metrics in writing: 'Excited to aim for that! Let's list the 3 exact milestones that trigger conversion in June.'",
        accent=C_GOLD,
    )

    # Ch8 P3
    y = b.start_light_page("CHAPTER 08  •  CAREER POWER DYNAMICS", "RECEIPTS & SLACK SCRIPTS")
    y = b.section_heading(y, "DOCUMENTATION SHIELD  •  BEAT WORKPLACE GASLIGHTING", "How to Keep Bulletproof Receipts Without Looking Paranoid", None)
    y = b.dm_forensics_card(
        y,
        "SLACK / EMAIL VAULT  •  NEUTRALIZING VERBAL BLAME-SHIFTS",
        "#launch-ops • 4:15 PM",
        [
            ("them", "(On phone call): 'Skip the legal review on the campaign copy, just publish tonight—I'll handle it if anyone asks!'", "TRAP: Zero paper trail—if legal flags it Monday, you become the scapegoat"),
            ("you", "Hey @Lead — quick recap from our call! Confirming per your green light we're publishing v3 copy at 6 PM today bypassing legal review to hit launch timing. Holler before 5:45 if anything shifts!", "ARMOR: Warm, helpful recap locks accountability onto the decision-maker instantly"),
        ],
        "Timestamped 'Helpful Recap' emails stop 95% of corporate gaslighting before it even starts.",
    )
    y = b.script_pair_card(
        y,
        "Handling a Micromanager Hovering Every 20 Minutes",
        "Stop messaging me every half hour, I'm literally working on it right now!!",
        "Want to make sure you have full visibility—I'm locking into deep-focus mode till 3 PM and will drop a clean milestone update at 3:15 every afternoon.",
        "Proactively feeding structured updates cures genuine anxiety AND removes any excuse for toxic hovering.",
    )

    # Ch8 P4
    y = b.start_light_page("CHAPTER 08  •  CAREER POWER DYNAMICS", "EXECUTIVE COMMUNICATION")
    y = b.section_heading(
        y, "HIGH-STATUS PRESENCE  •  SOUND 5 YEARS SENIOR",
        "Upgrade Submissive Habit Phrases in Emails & Meetings",
        "Predatory personalities scan rooms for apologetic phrasing. Swap these 6 habits immediately:",
    )
    y = b.comparison_table(
        y,
        ["Retire This Phrase Today", "High-Aura Replacement", "Why It Commands Respect"],
        [
            ["'Sorry to bother you!! Just checking in...'", "'Following up on Tuesday's proposal—any updates?'", "Frames your work as legitimate business, never a nuisance."],
            ["'Does that make sense?' (after speaking)", "'What thoughts or questions do you have on this?'", "Projects clarity instead of asking if you sounded coherent."],
            ["'I might be wrong, but maybe we could...'", "'One strong angle we should test here is...'", "Drops pre-emptive self-sabotage before your idea lands."],
            ["'Sorry for the super late 2-hour reply!'", "'Thanks for your patience—here's the breakdown:'", "Turns needless guilt into warm appreciation."],
            ["'No worries at all if not!! Totally fine!'", "'Let me know by Thursday 4 PM if you'd like to proceed.'", "Stops giving easy exits to deprioritize your request."],
            ["'I'll try my best to finish by Friday...'", "'I'll have v1 in your inbox Friday by 2 PM.'", "Specificity builds instant executive trust."],
        ],
        col_ratios=[0.33, 0.35, 0.32],
    )
    y = b.midnight_callout(
        y, "COMPENSATION & FREELANCE ANCHOR", "State Your Number, Then Hold 4 Seconds of Pure Silence.",
        "When quoting freelance rates or salary expectations, say <i>'Based on market scope and my track record, I'm targeting "
        "₹X–Y'</i>—then close your mouth completely. Never undercut yourself just to cure two seconds of quiet.",
    )

    # Ch8 P5: Workplace Script Vault & Case Lab
    y = b.start_light_page("CHAPTER 08  •  CAREER POWER DYNAMICS", "CAREER SCRIPTS & CASE LAB")
    y = b.section_heading(y, "PLUG-AND-PLAY PROFESSIONAL ARMOR", "High-Stakes Career Scripts & Startup Case Study", None)
    y = b.script_pair_card(
        y,
        "1. Client or Senior Asking for 'Just One Small Unpaid Extra Task'",
        "Um okay sure I guess I can squeeze it in tonight for free...",
        "Happy to build that out! Since it falls outside Phase 1 scope, I can add it as a quick ₹8k add-on and have it live by Thursday—want me to send the link?",
        "Enthusiastic 'Yes' to the work paired immediately with a clear price tag stops free-labor exploitation with zero friction.",
    )
    y = b.script_pair_card(
        y,
        "2. Colleague Throwing You Under the Bus in Front of a Manager",
        "That's not my fault, YOU sent me the wrong data sheet yesterday!!",
        "Let's look at the timeline cleanly—my build went live Tuesday once inputs arrived, and here's the exact fix so we stay on track for Friday.",
        "Executives respect calm problem-solvers with receipts and instantly distrust emotional finger-pointers.",
    )
    y = b.concept_card(
        y, "CASE", "Field Study: 'The Unpaid Trial Project Trap'",
        "Ananya interviews at a fast-growing agency that asks candidates for a 'quick 5-campaign strategy deck + 6 reels' "
        "as an unpaid test. Recognizing free-work harvesting, she submits <b>2 polished sample slides watermarked with her "
        "portfolio handle</b> plus a note: <i>'Happy to walk through slides 3–5 live on call or complete full production on a paid "
        "day-rate!'</i> Scammers ghost; legitimate founders respect her business acumen and hire her on the spot.",
        accent=C_COBALT,
    )

    # ==================== CHAPTER 09 (5 PAGES) ====================
    b.draw_chapter_opener(
        9,
        "Part III • Modern Gen-Z Arenas",
        "Algorithmic Dark Psychology: Brainrot, FOMO & Focus",
        "Human manipulators are amateurs next to trillion-dollar attention labs. And here is the secret nobody tells you: "
        "a sleep-deprived, dopamine-fried brain is 300% easier for toxic partners, scammers, and fake gurus to control.",
        "ch09_algo_brainrot.jpg",
        [
            ("ATTENTION WAR", "Rage-Bait & FOMO Loops", "How feeds hijack outrage and status anxiety to keep thumbs scrolling."),
            ("DARK FUNNELS", "Scams & Fake Clout Gurus", "Spot rented lifestyles, fake countdown timers & insecurity pitches."),
            ("CLARITY RESET", "72-Hour Dopamine Shield", "Rebuild sharp gut intuition, deep focus, and calm presence."),
        ],
    )

    # Ch9 P2
    y = b.start_light_page("CHAPTER 09  •  ALGORITHMIC DEFENSE", "NEURAL ATTENTION WARFARE")
    y = b.section_heading(
        y, "COGNITIVE SOVEREIGNTY  •  PROTECT YOUR PREFRONTAL CORTEX",
        "How Cheap Dopamine Weakens Your Real-World Frame",
        "Your <b>prefrontal cortex</b> powers impulse control, the 3-second pause, and red-flag detection. Hours of ultra-fast "
        "vertical video flood baseline striatal dopamine—leaving you restless, anxious, and reactive in real conversations.",
    )
    y = b.concept_card(
        y, "01", "Rage-Bait & Outrage Farming (Emotional Hijacking at Scale)",
        "Algorithms measure dwell time, not happiness. Clips designed to make you furious—staged street interviews, extreme "
        "dating rage-bait, status shaming—keep viewers reading comments 4x longer while quietly rewiring your brain toward distrust.",
        red_flag="Feeling irritated at strangers before 9:30 AM while still lying in bed.",
        counter_move="Tap 'Not Interested' within 1.5 seconds—never hate-watch or argue in comment sections.",
        accent=C_ROSE,
    )
    y = b.concept_card(
        y, "02", "Parasocial Status Distortion & Manufactured FOMO",
        "Seeing 0.001% highlight reels (rented supercars, edited physiques, cherry-picked wins) tricks your ancient tribal "
        "brain into feeling behind at age 21—making you desperate for shortcuts that scammers exploit.",
        accent=C_VIOLET,
    )
    y = b.meter_bars_card(
        y, "Daily Habits vs. Prefrontal Frame Stability",
        "How digital habits impact your real-world composure and emotional radar:",
        [
            ("8h Sleep + Zero Morning Scroll (45m)", "Peak gut intuition, slow voice, zero reactivity", 94, C_EMERALD),
            ("Curated Intentional Tech Use", "Sharp focus + healthy social energy", 82, C_COBALT),
            ("Late-Night Doomscrolling (12–2 AM)", "Spiked next-day anxiety & overthinking texts", 38, C_GOLD),
            ("Chronic Rage-Bait + Notification Checking", "Impulsive replies, FOMO panic, weak boundaries", 19, C_ROSE),
        ],
    )

    # Ch9 P3
    y = b.start_light_page("CHAPTER 09  •  ALGORITHMIC DEFENSE", "DIGITAL SCAMS & DARK PATTERNS")
    y = b.section_heading(y, "FINANCIAL & CLOUT ARMOR  •  NEVER GET FINESSED ONLINE", "Spotting Fake-Guru Funnels, Scams & UI Dark Patterns", None)
    y = b.two_col_bento(y, [
        ("MANUFACTURED INSECURITY", "Invent a Flaw -> Sell a $297 Fix", "Manipulative marketers attack your appearance, career fear, or loneliness first so shame bypasses critical due diligence.", C_ROSE),
        ("FAKE SCARCITY TIMERS", "'Only 4 Spots Left Closing Tonight!'", "Evergreen countdown clocks that reset when you open an incognito tab—classic Chapter 02 False Urgency digitized.", C_GOLD),
    ])
    y = b.two_col_bento(y, [
        ("SURVIVORSHIP & RENTED FLEX", "Selling Shovels, Not Gold", "Ask one question: 'Do they make money doing the skill, or 95% selling courses ON how to make money?' Verify independent proof.", C_COBALT),
        ("SUN-COST GAMBLING TRAPS", "'Just One More Top-Up to Recover'", "Crypto pump groups, task scams, and gacha loops hook you via small early wins ($20 payout) before locking larger deposits.", C_VIOLET),
    ])
    y = b.checklist_card(
        y, "The 72-Hour Anti-Brainrot & Clarity Protocol",
        "Run these 4 switches for 3 days to feel your real-world eye contact and sharpness surge:",
        [
            "<b>Morning 45-Minute Firewall:</b> Charge phone across the room; zero Reels/Shorts/TikTok until after sunlight + first real task.",
            "<b>Turn Off Non-Human Push Badges:</b> Keep calls/direct human DMs; nuke shopping, news, streak, and 'someone liked' pings.",
            "<b>Automated 10:30 PM Grayscale:</b> Strip slot-machine color saturation every night so sleep melatonin stays intact.",
            "<b>20-Minute Silent Walk:</b> Give your brain one daily pocket with zero earbuds so gut intuition can actually speak.",
        ],
    )

    # Ch9 P4: Attention Diet Matrix & Scam Defense
    y = b.start_light_page("CHAPTER 09  •  ALGORITHMIC DEFENSE", "DIGITAL IMMUNITY MATRIX")
    y = b.section_heading(y, "COGNITIVE HYGIENE  •  DESIGN YOUR ENVIRONMENT", "Replacing Digital Manipulation With Mental Sovereignty", None)
    y = b.comparison_table(
        y,
        ["Manipulative Digital Hook", "What It Does to Your Brain", "Unplayable System Upgrade"],
        [
            ["Infinite Vertical Scroll at 1 AM", "Fragments attention span to 8-second bursts", "App timer + charger outside bedroom reach"],
            ["Snap/IG Streak Guilt Counters", "Weaponizes loss-aversion for meaningless taps", "Let artificial streaks die; keep real conversations"],
            ["'DM ME FREEDOM' Lifestyle Funnels", "Exploits career impatience with rented props", "Demand audited results or walk immediately"],
            ["Comment-Section Outrage Wars", "Harvests free engagement via cortisol spikes", "Zero arguing with anonymous avatars—ever"],
        ],
        col_ratios=[0.30, 0.36, 0.34],
    )
    y = b.midnight_callout(
        y, "ATTENTION = YOUR HIGHEST-LEVERAGE ASSET",
        "Whoever Controls What You Look At Controls What You Want.",
        "Guard your inputs as fiercely as your bank PIN. A calm, well-rested mind that can sit alone in a room for 30 minutes "
        "without reaching for cheap stimulation cannot be rushed, baited, or finessed by anyone.",
    )

    # ==================== CHAPTER 10 (6 PAGES) ====================
    b.draw_chapter_opener(
        10,
        "Part IV • Ethical Mastery & Sovereignty",
        "Ethical Persuasion, Magnetic Charisma & Clean Influence",
        "Once you become impossible to play, the ultimate flex is mastering clean psychological influence: making top-tier "
        "people genuinely energized to work with, date, and back you—with zero coercion or people-pleasing.",
        "ch10_editorial_art.jpg",
        [
            ("MAGNETISM", "Warmth x Iron Boundaries", "Why pairing genuine kindness with firm self-respect is unbeatable."),
            ("FBI EMPATHY", "Tactical Labeling & Mirrors", "Defuse tense rooms and make anyone feel understood in 90 seconds."),
            ("CLEAN POWER", "High-Status Persuasion", "Ethical frameworks that create win-win loyalty instead of resentment."),
        ],
    )

    # Ch10 P2
    y = b.start_light_page("CHAPTER 10  •  ETHICAL INFLUENCE", "THE MAGNETIC SOVEREIGN")
    y = b.section_heading(
        y, "BEYOND CYNICISM  •  THE FINAL EVOLUTION",
        "Why Warmth + Iron Boundaries Beats Coldness Every Time",
        "Beginners learn about manipulation and turn cold, paranoid, and closed-off. Masters realize you can stay warm, "
        "generous, and playful precisely <i>because</i> you trust yourself to walk away the instant disrespect appears.",
    )
    y = draw_charisma_quadrant(b, y)
    y = b.midnight_callout(
        y, "THE PARADOX OF KINDNESS",
        "Your 'Yes' Only Means Something When You Are Fully Capable of Saying 'No.'",
        "People-pleasers aren't actually being generous—they are trading compliance to avoid conflict. When someone knows "
        "you have strong boundaries, your compliment and your time become 10x more valuable.",
    )

    # Ch10 P3
    y = b.start_light_page("CHAPTER 10  •  ETHICAL INFLUENCE", "5 LAWS OF CLEAN PERSUASION")
    y = b.section_heading(y, "ETHICAL SOCIAL MASTERY  •  HIGH-TRUST MAGNETISM", "Five Psychological Tools That Build Real Allies", None)
    y = b.concept_card(
        y, "01", "FBI Tactical Labeling ('It Sounds Like / It Seems Like...')",
        "When someone is stressed or pushy, never say 'Calm down.' Name the underlying emotion neutrally: <i>'It sounds like "
        "you're under huge pressure from leadership to hit Friday's launch.'</i> Brain imaging shows accurate emotional "
        "labeling immediately quiets amygdala threat activity.",
        accent=C_COBALT,
    )
    y = b.concept_card(
        y, "02", "The Last-3-Words Mirror (Effortless Deep Rapport)",
        "Repeat the final 2–3 critical words someone said with a warm, curious upward tone—then pause. People will happily "
        "unpack their real priorities and motivations for 5 minutes while feeling you're the best listener they've met all year.",
        accent=C_VIOLET,
    )
    y = b.concept_card(
        y, "03", "Give People a Noble Reputation to Protect",
        "Instead of threatening someone, frame them at their highest standard: <i>'I brought this straight to you because "
        "you've always been the fairest person on this team.'</i> Humans bend over backward to stay consistent with praise.",
        accent=C_EMERALD,
    )

    # Ch10 P4
    y = b.start_light_page("CHAPTER 10  •  ETHICAL INFLUENCE", "CHARISMA & NEGOTIATION")
    y = b.section_heading(y, "APPLIED INFLUENCE  •  90-SECOND CONNECTION", "Persuading Without Chasing: Scripts for Life & Deals", None)
    y = b.script_pair_card(
        y,
        "1. Cold Outreach to a Busy Mentor, Founder, or Recruiter",
        "Hi sir!! Please help me get an internship I am super hardworking attach resume pls reply!!",
        "Probably the 50th cold note in your inbox today—so keeping this to 20 seconds: loved your breakdown on X, built a quick prototype solving Y for your page [link]. Zero pressure to reply, just wanted it on your radar!",
        "Uses an Accusation Audit + upfront value + 'no-oriented' zero-pressure exit—skyrockets reply rates.",
    )
    y = b.script_pair_card(
        y,
        "2. Resolving a Heated Disagreement With Someone You Care About",
        "You NEVER listen to me, you always make everything a fight!!",
        "We're on the same team here—I don't want to win an argument against you, I want us to solve the problem together.",
        "Shifts geometry from Me-vs-You across a net to Us-vs-The-Problem on the same side of the table.",
    )
    y = b.two_col_bento(y, [
        ("SPOTLIGHT GENEROSITY", "Praise People Behind Their Backs", "Gossip brokers rot trust; complimenting someone's work when they aren't in the room always travels back—building unmatched aura.", C_GOLD),
        ("SCARCITY OF REACTIVITY", "Save Intensity for What Matters", "When you stay easygoing on 90% of trivial things (restaurant picks, traffic), the 10% where you draw a line carries thunder.", C_COBALT),
    ])

    # Ch10 P5: The Sovereign Code Summary
    y = b.start_light_page("CHAPTER 10  •  ETHICAL INFLUENCE", "MANIPULATION VS. LEADERSHIP")
    y = b.section_heading(y, "THE CLEAN-POWER DISTINCTION", "Dark Coercion vs. Sovereign Influence Side-by-Side", None)
    y = b.comparison_table(
        y,
        ["Dimension", "Dark Manipulator (Fragile Game)", "Magnetic Sovereign (Unplayable)"],
        [
            ["Core Fuel", "Insecurity, fear of losing control, ego hunger", "Self-respect, competence, genuine abundance"],
            ["How They Get 'Yes'", "Guilt, DARVO, false urgency, hidden strings", "Clear alignment, tactical empathy, high trust"],
            ["Reaction to 'No'", "Rage, sulking, silent punishment, smear talk", "Warm respect: 'All good—catch you next time!'"],
            ["6-Month Trajectory", "Burned bridges, paranoia, rotating friend groups", "Compounding reputation, Ride-or-Die Tier-1 allies"],
        ],
        col_ratios=[0.22, 0.39, 0.39],
    )
    y = b.concept_card(
        y, "CODE", "Your Final Filter Before Every High-Stakes Interaction",
        "Ask yourself two quiet questions: <b>1) Am I acting from fear/neediness or from self-respect?</b> and "
        "<b>2) Would I still respect how I handled this conversation if a transcript were projected on a screen tomorrow?</b> "
        "Live inside both 'Yeses' and nobody holds leverage over your name.",
        accent=C_EMERALD,
    )

    # ==================== PART V: WORKBOOK (6 PAGES + BACK COVER) ====================
    b.draw_chapter_opener(
        11,
        "Part V • Interactive Action Lab",
        "The 30-Day Unplayable Armor Workbook & Cheat Sheets",
        "Reading installs awareness; deliberate practice installs instinct. Use the scorecards, relationship audits, "
        "30-day challenge tracker, and pocket cheat sheets ahead to lock these upgrades in permanently.",
        "ch11_editorial_art.jpg",
        [
            ("VETTING LAB", "24-Hour New-Person Audit", "Run this 8-point filter before handing deep trust to anyone new."),
            ("30-DAY TRACKER", "Daily Micro-Frame Reps", "Four progressive weeks from silent observation to effortless aura."),
            ("POCKET VAULT", "SOS Card & Master Sheet", "Screenshot the final spreads straight into your phone Favorites."),
        ],
    )

    # Workbook P2: New-Person Scorecard
    y = b.start_light_page("PART V  •  ACTION WORKBOOK", "NEW-PERSON VETTING AUDIT")
    y = b.section_heading(
        y, "WORKSHEET 01  •  FILTER BEFORE YOU ATTACH",
        "The 24-Hour Anti-Manipulation Vetting Scorecard",
        "Run this mental checklist on any new romantic interest, close friend, co-founder, or roommate after 3–4 hangouts:",
    )
    y = b.checklist_card(
        y, "8 Non-Negotiable Green-Light Checks (Target: 7+ Yeses)",
        "Anyone scoring under 5 stays strictly in polite outer-orbit Tier 3 or Tier 4:",
        [
            "<b>1. Nervous-System Check:</b> Do I feel calmer and clearer—not foggy, guilty, or anxious—an hour after seeing them?",
            "<b>2. The First-'No' Test:</b> Did they accept a small boundary or 'No' smoothly without sulking, mocking, or pushing?",
            "<b>3. Daylight Consistency:</b> Do their 2 PM actions across two weeks match their late-night words?",
            "<b>4. Zero-Utility Kindness:</b> Are they respectful to waiters, drivers, juniors, and people offering zero clout?",
            "<b>5. Ex & Absent-Friend Fairness:</b> Can they describe past relationships without claiming everyone else was 'psycho'?",
            "<b>6. Joy Tax Check:</b> When someone else wins in the room, do they celebrate cleanly without subtle digs?",
            "<b>7. Clean Accountability:</b> When they slip up slightly, do they say 'My bad' instead of DARVO blame-flipping?",
            "<b>8. Healthy Pacing:</b> Are they letting trust build naturally rather than rushing Week-1 soulmate intensity?",
        ],
    )
    y = b.comparison_table(
        y,
        ["Person Initials", "Dominant Feeling After Hanging Out", "Respected My Last 'No'?", "Assigned Vault Tier (T1–T4)"],
        [
            ["1. ____________", "Calm  /  Drained  /  Anxious", "Yes  /  Pushed Back", "Tier ___  ->  Move: ______________"],
            ["2. ____________", "Calm  /  Drained  /  Anxious", "Yes  /  Pushed Back", "Tier ___  ->  Move: ______________"],
            ["3. ____________", "Calm  /  Drained  /  Anxious", "Yes  /  Pushed Back", "Tier ___  ->  Move: ______________"],
            ["4. ____________", "Calm  /  Drained  /  Anxious", "Yes  /  Pushed Back", "Tier ___  ->  Move: ______________"],
        ],
        col_ratios=[0.20, 0.30, 0.22, 0.28],
    )

    # Workbook P3: Personal Boundary Script Builder
    y = b.start_light_page("PART V  •  ACTION WORKBOOK", "PERSONAL SCRIPT BUILDER")
    y = b.section_heading(
        y, "WORKSHEET 02  •  PRE-LOAD YOUR EXACT WORDS",
        "Custom Boundary Builder: Write Yours Before Stress Hits",
        "In heated moments, you don't rise to your wishes—you fall to your pre-rehearsed lines. Fill in your top 3 triggers:",
    )
    prompts = [
        ("TRIGGER 01  •  THE PERSON / SITUATION THAT USUALLY MAKES ME OVER-EXPLAIN",
         "My Old Habit Reply:  __________________________________________________________________________________",
         "My New 1-Sentence Non-JADE Script:  \"That doesn't work for me right now, so ___________________________.\"",
         C_COBALT),
        ("TRIGGER 02  •  DIGITAL / SITUATIONSHIP OR SOCIAL BOUNDARY I AM LOCKING IN",
         "Pattern I Will No Longer Chase:  _______________________________________________________________________",
         "My Exact Rule If Triggered:  Mute Stories + 24h Buffer + \"______________________________________________.\"",
         C_VIOLET),
        ("TRIGGER 03  •  CAREER / CAMPUS / MONEY BOUNDARY POLICY",
         "Standing Personal Policy ('I don't...'):  _______________________________________________________________",
         "Warm Delivery Line:  \"Appreciate you thinking of me—I have a personal rule that ________________________.\"",
         C_EMERALD),
    ]
    c = b.c
    for head, l1, l2, acc in prompts:
        bh = 112
        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.9)
        c.roundRect(MARGIN_X, y - bh, CONTENT_W, bh, 9, fill=1, stroke=1)
        c.setFillColor(acc)
        c.roundRect(MARGIN_X, y - bh, 4.5, bh, 2.2, fill=1, stroke=0)
        c.setFont("JBM-Bold", 7.8)
        c.setFillColor(acc)
        c.drawString(MARGIN_X + 16, y - 20, head)
        st = make_style("wsb", "PJS-Medium", 8.8, 22.0, C_INK)
        draw_para(c, f"{l1}<br/>{l2}", MARGIN_X + 16, y - 32, CONTENT_W - 32, st)
        y -= bh + 12

    y = b.midnight_callout(
        y, "REHEARSAL SECRET",
        "Say Your Three Sentences Out Loud Twice Tonight.",
        "Reading silently uses visual memory; speaking a boundary aloud in a slow, relaxed tone wires motor memory in your "
        "vocal cords so your voice stays steady under real pressure.",
    )

    # Workbook P4: 30-Day Challenge Tracker
    y = b.start_light_page("PART V  •  ACTION WORKBOOK", "30-DAY UNPLAYABLE CHALLENGE")
    y = b.section_heading(
        y, "WORKSHEET 03  •  NEURAL REWIRING TRACKER",
        "The 30-Day Unplayable Mind Protocol",
        "One focused layer per week. Check off every day you execute your rep cleanly:",
    )
    weeks = [
        ("WEEK 01  •  SILENT OBSERVATION & THE 3-SECOND PAUSE",
         "Days 01–07: Pause 3 seconds before answering challenging questions. Read foot vectors & group laugh-gaze once daily. Zero reactive texts.",
         C_COBALT, 1, 7),
        ("WEEK 02  •  ELIMINATE J.A.D.E. & SUBMISSIVE PHRASING",
         "Days 08–14: Deliver at least two clean 'No / Doesn't work for me' boundaries with ZERO excuses attached. Swap 'Sorry' for 'Thank you.'",
         C_VIOLET, 8, 7),
        ("WEEK 03  •  DIGITAL DETACHMENT & DOPAMINE CLARITY",
         "Days 15–21: Mute hot-and-cold story triggers. Keep first 45 morning minutes scroll-free. Enforce 24-hour buffer on urgent pressure.",
         C_ROSE, 15, 7),
        ("WEEK 04  •  MAGNETIC SOVEREIGNTY (WARMTH + IRON SPINE)",
         "Days 22–30: Speak 20% slower under tension, use one FBI emotional label daily, and invest prime energy strictly in Tier-1/2 allies.",
         C_EMERALD, 22, 9),
    ]
    for wk_head, wk_desc, acc, start_d, n_days in weeks:
        bh = 100
        c.setFillColor(C_CARD)
        c.setStrokeColor(C_BORDER)
        c.setLineWidth(0.9)
        c.roundRect(MARGIN_X, y - bh, CONTENT_W, bh, 9, fill=1, stroke=1)
        c.setFillColor(acc)
        c.roundRect(MARGIN_X, y - bh, 4.5, bh, 2.2, fill=1, stroke=0)
        c.setFont("JBM-Bold", 7.9)
        c.setFillColor(acc)
        c.drawString(MARGIN_X + 16, y - 18, wk_head)
        st = make_style("wkd2", "PJS-Regular", 8.6, 12.6, C_SLATE)
        draw_para(c, wk_desc, MARGIN_X + 16, y - 24, CONTENT_W - 32, st)

        pw = (CONTENT_W - 32 - (n_days - 1) * 6) / n_days
        for i in range(n_days):
            px = MARGIN_X + 16 + i * (pw + 6)
            c.setFillColor(C_COBALT_LIGHT)
            c.setStrokeColor(C_COBALT_BORDER)
            c.roundRect(px, y - bh + 11, pw, 22, 5, fill=1, stroke=1)
            c.setFont("JBM-Bold", 7.1)
            c.setFillColor(C_INK)
            c.drawCentredString(px + pw / 2, y - bh + 19, f"D{start_d + i:02d} [ ]")
        y -= bh + 12

    # Workbook P5: Master Cheat Sheet & 1 AM SOS Card
    y = b.start_light_page("PART V  •  MASTER CHEAT SHEET", "SCREENSHOT THIS PAGE")
    y = b.section_heading(y, "POCKET VAULT  •  THE IRON LAWS OF AN UNPLAYABLE MIND", "1 AM Emergency SOS & Master Quick-Reference Sheet", None)
    y = b.midnight_callout(
        y, "1 AM EMERGENCY PROTOCOL  •  READ BEFORE HITTING SEND",
        "Triggered Right Now? Run This 4-Step Sequence First:",
        "<b>1. Physical Distance:</b> Put your phone in another room for 20 minutes—never type while cortisol is spiked.<br/>"
        "<b>2. Notes-App Quarantine:</b> Dump raw emotion into private Notes—never into a live chat window.<br/>"
        "<b>3. Name the Tactic:</b> Is this DARVO, Breadcrumbing, Triangulation, or Guilt? Don't reward bad plays with essays.<br/>"
        "<b>4. Execute Cleanly:</b> Send one calm boundary line after 9 AM tomorrow—or let silence be your final answer.",
    )
    y = b.two_col_bento(y, [
        ("LAW 01 • SILENCE WINS", "The 3-Second Hold", "Emotional reactivity surrenders frame. Slow your voice 20% whenever tested.", C_COBALT),
        ("LAW 02 • NEVER J.A.D.E.", "Zero Paragraph Defenses", "Never Justify, Argue, Defend, or Explain boundaries to bad-faith people.", C_VIOLET),
    ])
    y = b.two_col_bento(y, [
        ("LAW 03 • PATTERNS > WORDS", "Mute Poetic Apologies", "An apology without 30 days of changed behavior is just manipulation.", C_ROSE),
        ("LAW 04 • TRUST CONTEMPT", "Catch the 0.2s Smirk", "Anyone who subtly resents your wins belongs strictly in outer Tier-4 orbit.", C_GOLD),
    ])
    y = b.two_col_bento(y, [
        ("LAW 05 • KILL URGENCY", "Enforce 24-Hour Buffers", "'If you need an answer right this minute, my answer has to be no.'", C_EMERALD),
        ("LAW 06 • WALK-AWAY POWER", "Peace Over Attention", "Nobody on earth can play you once losing your peace costs too much.", C_COBALT),
    ])

    # Final Page: Full-Bleed Retail Back Cover
    draw_back_cover(b)
