#!/usr/bin/env python3
"""IndieLab (indielab.online) — static blog generator v2.
Build: python3 build.py  →  dist/  (deploy dist/ to Vercel)
Design: editorial paper-and-ink, quiet chrome, real photos carry the colour.
Passes applied: unslop (tinted neutrals, one accent, no gradients/glows/emoji icons)
+ UI/UX Pro Max (mobile-first, 44px touch targets, reserved image space, density)
+ SEO/GEO (answer-first intros, question H2s, FAQ + Article + Breadcrumb schema,
  internal linking, unique per-post angles and meta).
"""
import os, json, html, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")
IMG_SRC = os.path.join(ROOT, "assets", "img")
SITE = "https://indielab.online"
SITE_NAME = "IndieLab"
TAGLINE = "Gift ideas and home finds worth your money"
GA_ID = "G-RKPVDND4EG"
DATE = "2026-11-18"
DATE_HUMAN = "18 November 2026"
try:
    from handwritten import HANDWRITTEN
except ImportError:
    HANDWRITTEN = {}

PRODUCTS = {
    "blanket": {
        "name": "Electric Heated Throw Blanket",
        "short": "Heated Blanket",
        "link": "https://link.amazon/B069CSpVFU",
        "blurb": "A plush electric throw that warms up in minutes — for sofas, beds and anyone who is always cold.",
        "points": ["Adjustable warmth for sofas, beds and reading chairs", "Costs pennies to run compared with heating a whole room", "The gift that gets used every single night of winter"],
        "pair": "a favourite paperback and a box of good tea",
        "who": "Moms, grandmas, cold sleepers, and anyone whose house runs colder than they like. It lands especially well with people who feel the cold but hate heating bills.",
        "facts": ["Electric throw blanket — plugs in, warms in minutes", "Made for sofas, beds, reading chairs and home offices", "Adjustable heat, so one blanket suits the whole sofa", "Throw size: made to cover one person generously, not a whole bed"],
        "checks": ["Check the heat settings and whether it has auto shut-off — most people want both", "Look at the washing instructions; most heated throws are hand-wash or gentle-cycle with the controller removed", "Measure your sofa or bed: a throw is smaller than a full electric blanket", "Check the cord length against where the nearest outlet sits"],
        "limits": "It needs a mains outlet nearby, and it warms one person, not a room. If the recipient's home has no spare outlet near the sofa, a non-electric sherpa throw may suit better.",
        "ideas": ["Drape it over the reading chair so it is warm before she sits down", "Use the lowest setting as a bed-warmer for twenty minutes before sleep", "Keep it on the sofa for film nights instead of turning the heating up", "Fold it at the foot of a guest bed in winter"],
        "faqs": [
            ("Is a heated blanket a good Christmas gift for mom?", "Yes — it is one of the most-used winter gifts there is. Moms who feel the cold use it daily from December to March, on the sofa and in bed."),
            ("How much does a heated throw cost to run?", "Very little — electric throws use roughly as much power as a bright light bulb, far less than heating a whole room for one person."),
            ("Can you wash an electric heated blanket?", "Most are washable on a gentle cycle once the controller is unplugged and removed. Always check the care label on the listing before the first wash."),
            ("Is a throw big enough for a bed?", "A throw is sized for one person on a sofa or across the foot of a bed. For full-bed coverage, look for a full-size electric blanket instead."),
            ("What if she is always cold but hates gadgets?", "That is exactly who this suits — there is one simple controller, no apps, no setup. Plug in, pick a heat level, done."),
        ],
    },
    "mask": {
        "name": "BIODANCE Bio-Collagen Face Mask Set",
        "short": "Collagen Mask Set",
        "link": "https://link.amazon/B09nPdyVm",
        "blurb": "The viral overnight hydrogel mask — wear it while you sleep, wake up with firmer, glowing skin.",
        "points": ["Hydrogel mask that turns transparent as skin absorbs it", "Made for overnight wear or a 3–4 hour spa session", "Gift-ready set that fits in a stocking"],
        "pair": "a silk pillowcase or a scented candle for a full spa-night kit",
        "who": "Skincare lovers, sisters, friends who follow beauty trends, and anyone with a big event coming up — photos, parties, weddings — who wants a glow the day before.",
        "facts": ["Overnight hydrogel sheet mask with collagen", "Turns transparent as the essence absorbs into the skin", "Wear it overnight, or 3–4 hours as a spa session", "Individually wrapped masks — easy to split into stockings or gift bags"],
        "checks": ["Check how many masks are in the pack before comparing prices — sets vary", "Patch-test first if the recipient has sensitive skin, as with any new skincare", "It is a single-use sheet mask; the glow is an event-prep boost, not a permanent change", "Buy from the listing with the brand name shown, so she gets the genuine product"],
        "limits": "Results are temporary — think of it as event prep, not a skincare routine in a box. Overnight wear also suits back-sleepers best; side-sleepers may prefer the 3–4 hour daytime session.",
        "ideas": ["The night before a party or photos, as the last step of her routine", "A Sunday self-care ritual: mask, candle, early night", "Split the set across several stockings — one mask each still feels luxe", "Pair two masks with a note for a sisters' spa night"],
        "faqs": [
            ("How does the BIODANCE collagen mask work?", "It is a hydrogel sheet soaked in collagen essence. As the skin absorbs the essence over several hours, the mask turns transparent — that is the sign it has done its work."),
            ("Do you sleep in the mask?", "You can — it is designed for overnight wear. If she prefers, a 3–4 hour session before bed gives a similar glow."),
            ("Is it a good stocking stuffer?", "One of the best beauty ones this year: small, light, individually wrapped, and it is the mask people have actually seen all over their feeds."),
            ("Is it suitable for sensitive skin?", "As with any new skincare, a patch test on the jawline first is the sensible move, especially for very sensitive skin."),
            ("How many masks should I gift?", "A full set for one recipient, or split a set between stockings — a single mask still reads as a treat, not a token."),
        ],
    },
    "thermo": {
        "name": "Digital Meat Thermometer",
        "short": "Meat Thermometer",
        "link": "https://link.amazon/B0flxAzBs",
        "blurb": "An instant-read digital probe that ends the guesswork — perfect steak, chicken and roasts, every time.",
        "points": ["Reads the temperature in seconds, right at the grill", "Ends dry turkey and undercooked chicken for good", "Small, practical and genuinely appreciated by home cooks"],
        "pair": "a jar of smoked sea salt or a set of grill tongs",
        "who": "Dads, husbands, BBQ obsessives, and home cooks who are tired of cutting into meat to check it. Also the person hosting Christmas dinner this year.",
        "facts": ["Instant-read digital probe thermometer", "Reads in seconds — no waiting while heat escapes the oven", "For grills, ovens, pans and smokers", "Small enough for a stocking or a kitchen drawer"],
        "checks": ["Check the probe style — fold-out probes store safest in a drawer", "Look for a backlit display if he grills after dark (most winter grilling is after dark)", "Water-resistant models rinse clean; fully waterproof ones can be washed properly", "It measures food temperature — for oven or grill air temperature you want a different gauge"],
        "limits": "An instant-read probe is not a leave-in thermometer: you open the oven or grill, take a reading, and close it again. For long smokes without opening the lid, a leave-in probe with a cable is the other tool for the job.",
        "ideas": ["Turkey: probe the thickest part of the thigh, away from bone — 74°C / 165°F and it is done", "Steak: pull it 3–5 degrees before target and rest it; the temperature coasts up", "Chicken breasts: the difference between juicy and dry is about four degrees", "Reheating leftovers: 74°C / 165°F all the way through, every time"],
        "faqs": [
            ("What temperature should chicken be cooked to?", "74°C (165°F) at the thickest part. A thermometer is the only reliable way to know — colour and clear juices both mislead."),
            ("Is a meat thermometer a good gift for men who grill?", "It is the classic useful gift for grillers: small, affordable, and it visibly improves every cook from the first steak onward."),
            ("Instant-read or leave-in thermometer?", "Instant-read for grilling, roasting and everyday cooking. Leave-in probes are for long, low smokes where the lid stays shut for hours."),
            ("Why does meat need resting?", "Resting lets juices redistribute and the temperature coast up a few degrees. Probe just before your target, rest, and it lands perfectly."),
            ("Can I use it for turkey at Christmas?", "That is its finest hour. One probe reading in the thigh ends the annual is-it-done debate — and the dry-turkey era."),
        ],
    },
    "fairy": {
        "name": "Fairy Lights — 12 Pack",
        "short": "Fairy Lights 12-Pack",
        "link": "https://link.amazon/B0hbdqlz5",
        "blurb": "Twelve strands of warm copper-wire fairy lights for jars, wreaths, shelves, mirrors and beds.",
        "points": ["Battery powered — no outlets, no visible cords", "One pack decorates a whole room (or a whole house)", "Works all year: Christmas, bedrooms, weddings, patios"],
        "pair": "a set of glass mason jars for instant lantern gifts",
        "who": "Teens and students decorating a first room, hosts who love a table setting, and anyone whose home needs warming up for winter evenings.",
        "facts": ["12 separate strands of copper-wire fairy lights", "Battery powered — place them anywhere, no outlet needed", "Warm-white glow for jars, wreaths, shelves, mirrors and headboards", "Flexible wire holds its shape around branches, rails and frames"],
        "checks": ["Check the strand length and LED count per strand — packs vary a lot", "See whether batteries are included or needed separately", "Check the rating if she wants them outdoors; not all strands are weatherproof", "Warm white vs bright white changes the whole mood — warm suits Christmas and bedrooms"],
        "limits": "Battery strands need battery changes, and a 12-pack spread across a whole house will still leave one corner unlit. For a permanent outdoor installation, solar or mains-powered lights are the longer-term answer.",
        "ideas": ["Fill mason jars and line them along the table as a centrepiece", "Weave one strand through the Christmas wreath on the door", "Run a strand along the headboard for a soft evening glow", "Wrap the banister or a mirror frame — five minutes, whole-room change"],
        "faqs": [
            ("Are battery fairy lights bright enough?", "They are mood lighting, not task lighting — perfect for glow and atmosphere in the evening, not for reading by."),
            ("How long do the batteries last?", "It depends on the batteries and hours per day; used for evenings only, a set typically lasts weeks. Switch them off overnight to stretch them further."),
            ("Can fairy lights go in jars?", "That is their best trick — the copper wire coils neatly into jars, bottles and lanterns with the small battery pack hidden behind."),
            ("Are they safe around fabric and bedding?", "LED fairy lights stay cool to the touch, which is why they are used on headboards and wreaths. Keep battery packs accessible and dry."),
            ("Why a 12-pack instead of one long strand?", "Twelve separate strands decorate twelve spots at once — jars, shelves, wreaths, mirrors — with no cords running between them."),
        ],
    },
    "lamp": {
        "name": "Electric Candle Warmer Lamp (Black)",
        "short": "Candle Warmer Lamp",
        "link": "https://link.amazon/B05Fm6zjo",
        "blurb": "Melts jar candles from the top with warm light — full scent, no flame, no smoke, no soot. Timer and adjustable height, 2 bulbs included.",
        "points": ["Flame-free fragrance — safer around kids and pets", "Built-in timer and adjustable height for any jar candle", "Candles last far longer than burning, with no tunnelling"],
        "pair": "her favourite jar candle so she can use it the same night",
        "who": "Candle lovers, moms with kids or pets, renters who cannot burn candles, and anyone with a shelf of half-burned jar candles tunnelling away.",
        "facts": ["Electric candle warmer lamp in black", "Melts jar candles from the top down with a warm bulb", "Built-in timer — set it and forget it", "Adjustable height to fit different jar candles", "2 bulbs included in the box"],
        "checks": ["Check her candle jars fit: the adjustable height suits most standard jar candles", "A timer matters — it is the feature owners say they use most", "Replacement bulbs are standard for this style; two are already included", "Place it where the cord reaches — it is a lamp, so it needs an outlet"],
        "limits": "You get scent and glow without a real flame's flicker — some candle lovers miss that. And it only works with jar candles; pillar candles and wax melts in open dishes are not what it is made for.",
        "ideas": ["On the nightstand with the timer set — scent while reading, off while sleeping", "In the hallway as a warm welcome-home glow", "Rescue a tunnelled candle: the lamp melts the wasted wax down the sides", "Kitchen counter corner, to keep cooking smells from winning"],
        "faqs": [
            ("How does a candle warmer lamp work?", "A warm bulb melts the top layer of a jar candle, releasing the fragrance without a flame — no smoke, no soot, and no tunnelling down the middle."),
            ("Do candles last longer with a warmer lamp?", "Yes, noticeably. Melting from the top uses the wax evenly instead of burning a tunnel, so the same jar gives far more hours of scent."),
            ("Is it safer than burning candles?", "There is no open flame, which is why it suits homes with kids, pets, or rental rules against candles. The bulb and melted wax still get warm, so treat it like a lamp."),
            ("What candles fit under it?", "Most standard jar candles. The height adjusts, so taller and shorter jars both fit — check the jar's height against the lamp's range on the listing."),
            ("Does it have a timer?", "Yes — this model has a built-in timer, plus adjustable height and 2 bulbs included."),
        ],
    },
    "chopper": {
        "name": "Fullstar Vegetable Chopper",
        "short": "Vegetable Chopper",
        "link": "https://link.amazon/B0ih0f76O",
        "blurb": "The viral kitchen chopper that dices onions, salads and meal prep in seconds — no tears, no knife skills.",
        "points": ["Dices, slices and chops with interchangeable blades", "Meal prep for the week in a fraction of the time", "The kitchen gift home cooks actually keep using"],
        "pair": "a set of glass meal-prep containers",
        "who": "Home cooks, meal-preppers, and anyone who hates chopping onions.",
        "facts": ["Manual vegetable chopper with interchangeable blades", "Dices, slices and chops into its own container", "Built for onions, salads and weekly meal prep"],
        "checks": ["Check the blade set included — configurations vary", "Container size matters if she meal-preps for a family"],
        "limits": "It is a prep tool, not a food processor — hard, large items still need a knife first.",
        "ideas": ["Sunday meal prep: a week of onions, peppers and cucumbers in minutes", "Salsa and pico de gallo with even dice, no tears"],
        "faqs": [
            ("Is the Fullstar chopper worth it?", "For anyone who cooks with onions and salads several times a week, yes — the time and tears it saves are the whole point."),
            ("Is it easy to clean?", "The parts separate for washing; a rinse right after use keeps the blades simple to clean."),
        ],
    },
}

CATEGORIES = {
    "gifts-for-mom": ("Christmas Gifts for Mom", "blanket-5", "Gift ideas for the woman who insists she doesn't need anything — warm, useful and quietly luxurious picks she will use every week, not shelve."),
    "gifts-for-her": ("Christmas Gifts for Her", "mask-4", "Beauty, self-care and cozy-home gifts for sisters, friends, partners and daughters — the ones already all over her feed, checked properly."),
    "gifts-for-him": ("Gifts for Him", "thermo-4", "Practical gifts for dads, husbands and brothers who say they want nothing: tools for the grill and kitchen that visibly improve the next cook."),
    "cozy-home": ("Cozy Christmas Home", "fairy-4", "Small changes that make a whole home feel warmer in December — light, warmth and scent, without a renovation or a big spend."),
    "stocking-stuffers": ("Stocking Stuffers", "mask-6", "Small, light and genuinely exciting stocking fillers — no joke gifts, no filler tat, everything here earns its place in the stocking."),
    "kitchen-gadgets": ("Kitchen Gadgets & Tools", "thermo-5", "Kitchen tools that solve one annoying job properly — for home cooks, Christmas-dinner hosts and anyone feeding a crowd this season."),
}

# (title, product, category, angle) — titles match the Pinterest pins exactly
POSTS = [
    ("Christmas Gifts for Mom: A Cozy Heated Blanket", "blanket", "gifts-for-mom", "gift"),
    ("A Cozy Gift She'll Use Every Single Night", "blanket", "gifts-for-mom", "gift"),
    ("Christmas Gifts for Grandma: Warm, Soft & Snuggly", "blanket", "gifts-for-mom", "gift"),
    ("Stay Warm All Winter: Electric Heated Throw", "blanket", "cozy-home", "guide"),
    ("Heated Blanket Gift Idea for Cold Sleepers", "blanket", "cozy-home", "guide"),
    ("Cozy Winter Gift Ideas for Her", "blanket", "gifts-for-her", "roundup"),
    ("Best Heated Blanket for Winter Nights", "blanket", "cozy-home", "guide"),
    ("Affordable Christmas Gifts for Mom", "blanket", "gifts-for-mom", "roundup"),
    ("Warm Gifts for People Who Are Always Cold", "blanket", "gifts-for-mom", "roundup"),
    ("Heated Blanket: This Year's Gift Pick", "blanket", "cozy-home", "guide"),
    ("Christmas Gifts for Her: The Viral Collagen Mask", "mask", "gifts-for-her", "gift"),
    ("The Overnight Mask Everyone's Talking About", "mask", "gifts-for-her", "guide"),
    ("Self Care Gift Ideas: Overnight Glow Mask", "mask", "gifts-for-her", "care"),
    ("Stocking Stuffers for Her: Glow-Up Edition", "mask", "stocking-stuffers", "roundup"),
    ("Beauty Gifts Under $25 She'll Actually Love", "mask", "stocking-stuffers", "roundup"),
    ("The Viral Korean Mask Everyone Wants", "mask", "gifts-for-her", "guide"),
    ("Skincare Christmas Gifts for Women", "mask", "gifts-for-her", "roundup"),
    ("Overnight Face Mask for Glowing Skin", "mask", "gifts-for-her", "care"),
    ("Cute Stocking Stuffers for Beauty Lovers", "mask", "stocking-stuffers", "roundup"),
    ("Self Care Sunday Essentials", "mask", "gifts-for-her", "care"),
    ("Christmas Gifts for Dad: The Grill Master's Secret", "thermo", "gifts-for-him", "gift"),
    ("Perfect Steak Every Time: No More Guessing", "thermo", "gifts-for-him", "howto"),
    ("Gifts for Men Who Love to Grill", "thermo", "gifts-for-him", "roundup"),
    ("Stocking Stuffers for Him: Useful & Under $25", "thermo", "stocking-stuffers", "roundup"),
    ("Never Serve Dry Turkey Again", "thermo", "kitchen-gadgets", "howto"),
    ("Best Meat Thermometer for Grilling", "thermo", "gifts-for-him", "guide"),
    ("Christmas Gifts for Husbands Who BBQ", "thermo", "gifts-for-him", "gift"),
    ("Cook Steak Perfectly Every Single Time", "thermo", "kitchen-gadgets", "howto"),
    ("Kitchen Gadgets Every Home Cook Needs", "thermo", "kitchen-gadgets", "roundup"),
    ("Instant Read Thermometer: A Grill Essential", "thermo", "gifts-for-him", "guide"),
    ("Bedroom Glow-Up: Fairy Lights Edition", "fairy", "cozy-home", "decor"),
    ("Cozy Christmas Home: Fairy Light Magic", "fairy", "cozy-home", "decor"),
    ("Mason Jar Fairy Lights: 5-Minute Christmas Decor", "fairy", "cozy-home", "decor"),
    ("12 Fairy Light Strands for Every Corner", "fairy", "cozy-home", "guide"),
    ("Stocking Stuffer Idea: Twinkle Lights 12-Pack", "fairy", "stocking-stuffers", "roundup"),
    ("Fairy Light Decor Ideas for Christmas", "fairy", "cozy-home", "decor"),
    ("Battery Fairy Lights for Jars & Wreaths", "fairy", "cozy-home", "guide"),
    ("Cozy Room Decor Ideas on a Budget", "fairy", "cozy-home", "decor"),
    ("Christmas Table Decor Ideas That Glow", "fairy", "cozy-home", "decor"),
    ("Twinkle Lights for Cozy Girls' Rooms", "fairy", "cozy-home", "decor"),
    ("All the Candle Glow, None of the Flame", "lamp", "cozy-home", "guide"),
    ("The Cozy Candle Corner Every Home Needs", "lamp", "cozy-home", "decor"),
    ("Make Your Candles Last 4x Longer", "lamp", "cozy-home", "howto"),
    ("Christmas Gifts for Mom: The Candle Warmer Lamp", "lamp", "gifts-for-mom", "gift"),
    ("The Perfect Gift for Candle Lovers", "lamp", "gifts-for-her", "gift"),
    ("Candle Warmer Lamp: This Year's Gift Pick", "lamp", "gifts-for-her", "guide"),
    ("Cozy Home Gifts for Candle Lovers", "lamp", "cozy-home", "roundup"),
    ("Flameless Candle Ideas for Every Room", "lamp", "cozy-home", "decor"),
    ("Thoughtful Gifts for Candle Lovers", "lamp", "gifts-for-her", "roundup"),
    ("Wax Warmer Lamp Decor Ideas", "lamp", "cozy-home", "decor"),
]

def slugify(t):
    s = t.lower()
    for ch in ":,&'’":
        s = s.replace(ch, "")
    s = "-".join(s.split())
    while "--" in s:
        s = s.replace("--", "-")
    return s

def image_pool(prod_key):
    """All images for a product, sorted — grows as new photos are added."""
    if not os.path.isdir(IMG_SRC):
        return [f"{prod_key}-1"]
    pool = sorted(f[:-4] for f in os.listdir(IMG_SRC) if f.startswith(prod_key + "-") and f.endswith(".jpg"))
    return pool or [f"{prod_key}-1"]

POSTS = [dict(title=t, product=p, cat=c, angle=a, slug=slugify(t)) for (t, p, c, a) in POSTS]
# Daily posts appended by the Pinterest workflow: posts_extra.json = [{title, product, cat, angle}]
_extra_path = os.path.join(ROOT, "posts_extra.json")
if os.path.exists(_extra_path):
    with open(_extra_path) as _f:
        for _e in json.load(_f):
            if slugify(_e["title"]) not in {p["slug"] for p in POSTS}:
                POSTS.append(dict(title=_e["title"], product=_e["product"], cat=_e["cat"],
                                  angle=_e["angle"], slug=slugify(_e["title"])))
for _slug, _hw in HANDWRITTEN.items():
    if _slug not in {p["slug"] for p in POSTS}:
        POSTS.append(dict(title=_hw["title"], product=_hw["product"], cat=_hw["cat"],
                          angle=_hw.get("angle","guide"), slug=_slug))
_by_product = {}
for _p in POSTS:
    _by_product.setdefault(_p["product"], []).append(_p)
for _key, _plist in _by_product.items():
    _pool = image_pool(_key)
    for _i, _p in enumerate(_plist):
        _p["hero"] = _pool[_i % len(_pool)]
        _p["second"] = _pool[(_i + 2) % len(_pool)]
        _p["buyimg"] = _pool[(_i + 1) % len(_pool)]

def related(post, n=3):
    same = [p for p in POSTS if p["product"] == post["product"] and p["slug"] != post["slug"]]
    same.sort(key=lambda p: 0 if p["cat"] == post["cat"] else 1)
    return same[:n]

def meta_desc(post):
    if post["slug"] in HANDWRITTEN and HANDWRITTEN[post["slug"]].get("meta"):
        return HANDWRITTEN[post["slug"]]["meta"]
    prod = PRODUCTS[post["product"]]
    d = f"{post['title']} — {prod['blurb']} Who it's for, what to check before you buy, and how to gift it well."
    return d[:158].rsplit(" ", 1)[0] if len(d) > 158 else d

CSS = """
:root{--paper:#FAF6F0;--ink:#20241F;--muted:#64685C;--line:#E3DACA;--accent:#C24914;--accent-ink:#9A3A0E;--soft:#F2EADF;--card:#FFFDF9}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:var(--paper);color:var(--ink);font-family:Inter,system-ui,-apple-system,'Segoe UI',sans-serif;font-size:17px;line-height:1.65;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%;height:auto}
a{color:var(--accent-ink);text-decoration:none}
a:hover{text-decoration:underline}
.wrap{max-width:1120px;margin:0 auto;padding:0 22px}
header.site{border-bottom:1px solid var(--line);background:var(--paper);position:sticky;top:0;z-index:10}
.bar{display:flex;align-items:center;justify-content:space-between;padding:13px 0;gap:16px}
.wordmark{font-family:Fraunces,Georgia,serif;font-size:29px;font-weight:700;color:var(--ink);letter-spacing:-.5px;display:inline-flex;align-items:center;gap:10px}
.wordmark .logo{width:32px;height:32px;border-radius:9px;flex:none}
.wordmark span{color:var(--accent)}
nav.main{display:flex;gap:20px;flex-wrap:wrap}
nav.main a{color:var(--ink);font-size:15px;font-weight:500;padding:6px 0}
nav.main a:hover{color:var(--accent-ink);text-decoration:none}
.masthead{padding:38px 0 4px}
.masthead h1{font-family:Fraunces,Georgia,serif;font-size:clamp(36px,5.2vw,58px);line-height:1.08;font-weight:700;letter-spacing:-1px;max-width:17ch}
.masthead p{color:var(--muted);font-size:18.5px;margin-top:13px;max-width:58ch}
.kicker{font-size:12.5px;font-weight:600;letter-spacing:.13em;text-transform:uppercase;color:var(--accent-ink);margin-bottom:12px}
.hero-grid{display:grid;grid-template-columns:1.12fr .88fr;gap:36px;align-items:center}
.hero-gif img{border-radius:18px;width:100%;aspect-ratio:3/2;object-fit:cover;border:1px solid var(--line)}
@media(max-width:800px){.hero-grid{grid-template-columns:1fr}.hero-gif{max-width:460px}}
.chips{display:flex;gap:9px;flex-wrap:wrap;margin-top:20px}
.chips a{display:inline-flex;align-items:center;min-height:42px;padding:8px 16px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink);font-size:14.5px;font-weight:500}
.chips a:hover{border-color:var(--accent);text-decoration:none}
h2.sec{font-family:Fraunces,Georgia,serif;font-size:28px;letter-spacing:-.5px;margin:38px 0 16px;padding-top:24px;border-top:1px solid var(--line)}
h2.sec:first-of-type{border-top:none;padding-top:0}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden}
.card a{color:var(--ink)}
.card a:hover{text-decoration:none}
.card img{aspect-ratio:4/3.2;object-fit:cover;width:100%}
.card .pad{padding:15px 18px 17px}
.card h3{font-family:Fraunces,Georgia,serif;font-size:20px;line-height:1.25;letter-spacing:-.3px}
.card p{color:var(--muted);font-size:14.5px;margin-top:7px}
.tag{display:inline-block;font-size:12px;font-weight:600;color:var(--accent-ink);background:var(--soft);border-radius:999px;padding:3px 10px;margin-bottom:9px}
.feature{display:grid;grid-template-columns:1.12fr 1fr;gap:30px;align-items:center;margin-top:22px}
.feature img{border-radius:18px;aspect-ratio:4/3.4;object-fit:cover;width:100%}
.feature h2{font-family:Fraunces,Georgia,serif;font-size:clamp(27px,3.4vw,40px);line-height:1.12;letter-spacing:-.6px}
.feature p{color:var(--muted);margin-top:12px;font-size:17.5px}
.btn{display:inline-flex;align-items:center;min-height:48px;background:var(--ink);color:#FFF8F0;font-weight:600;font-size:16px;padding:12px 26px;border-radius:999px;margin-top:18px}
.btn:hover{background:var(--accent-ink);text-decoration:none;color:#fff}
.picks{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.pick{display:flex;gap:15px;background:var(--card);border:1px solid var(--line);border-radius:16px;padding:14px;align-items:center}
.pick img{width:82px;height:82px;border-radius:12px;object-fit:cover;flex:none}
.pick h3{font-size:16.5px;font-family:Fraunces,Georgia,serif;line-height:1.3}
.pick p{color:var(--muted);font-size:13.5px;margin-top:3px}
.cats{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.cat-card{position:relative;border-radius:16px;overflow:hidden;border:1px solid var(--line)}
.cat-card img{aspect-ratio:16/9.5;object-fit:cover;width:100%}
.cat-card .lbl{padding:13px 18px 15px;background:var(--card)}
.cat-card h3{font-family:Fraunces,Georgia,serif;font-size:20px}
.cat-card p{color:var(--muted);font-size:14px;margin-top:3px}
.cat-card a{color:var(--ink)}
.cat-card a:hover{text-decoration:none}
article.post{max-width:760px;margin:0 auto;padding:34px 22px 6px}
.crumbs{font-size:13.5px;color:var(--muted);margin-bottom:16px}
.crumbs a{color:var(--muted)}
article.post h1{font-family:Fraunces,Georgia,serif;font-size:clamp(31px,4.6vw,46px);line-height:1.13;letter-spacing:-.8px}
article.post .meta{color:var(--muted);font-size:14px;margin:12px 0 20px}
article.post img.hero{border-radius:18px;width:100%;aspect-ratio:16/10.5;object-fit:cover}
article.post img.mid{border-radius:16px;width:100%;aspect-ratio:16/9.5;object-fit:cover;margin:22px 0 6px}
article.post h2{font-family:Fraunces,Georgia,serif;font-size:26px;letter-spacing:-.4px;margin:32px 0 10px}
article.post p{margin:11px 0}
article.post ul{margin:11px 0 11px 22px}
article.post li{margin:6px 0}
.lede{font-size:19px;line-height:1.6}
.disc{font-size:13.5px;color:var(--muted);background:var(--soft);border-radius:10px;padding:10px 14px;margin:16px 0}
.facts{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px 22px;margin:22px 0}
.facts h2{margin:0 0 8px;font-size:22px}
.facts ul{margin:6px 0 0 20px}
.buybox{display:grid;grid-template-columns:180px 1fr;gap:22px;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px;margin:28px 0;align-items:center}
.buybox img{border-radius:12px;aspect-ratio:1/1.1;object-fit:cover;width:100%}
.buybox h3{font-family:Fraunces,Georgia,serif;font-size:23px}
.buybox ul{margin:10px 0 0 20px;font-size:15.5px}
.faq{border-top:1px solid var(--line);padding:14px 0}
.faq h3{font-size:17.5px;font-family:Fraunces,Georgia,serif}
.faq p{color:#3C4038}
.rel{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:6px}
footer.site{border-top:1px solid var(--line);margin-top:48px;padding:34px 0 42px;color:var(--muted);font-size:14.5px}
footer.site .cols{display:flex;gap:40px;flex-wrap:wrap;justify-content:space-between}
footer.site a{color:var(--ink)}
table.admin{width:100%;border-collapse:collapse;font-size:14.5px}
table.admin th,table.admin td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}
table.admin th{font-size:12.5px;text-transform:uppercase;letter-spacing:.08em;color:var(--muted)}
.table-wrap{overflow-x:auto;margin:14px 0}
table.temps{border-collapse:collapse;width:100%;min-width:520px;font-size:15px;background:var(--card)}
table.temps th,table.temps td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
table.temps th{background:var(--ink);color:var(--paper)}
table.temps tr:nth-child(even) td{background:var(--soft)}
.source-note{font-size:13.5px;color:var(--muted)}
.stat{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:22px 0}
.stat .box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px}
.stat .num{font-family:Fraunces,Georgia,serif;font-size:32px}
.stat .lab{color:var(--muted);font-size:13.5px}
.note{background:var(--soft);border-radius:12px;padding:15px 17px;font-size:15px;margin:16px 0}
@media(max-width:900px){.grid,.cats{grid-template-columns:repeat(2,1fr)}.picks{grid-template-columns:repeat(2,1fr)}.rel{grid-template-columns:1fr 1fr}}
@media(max-width:800px){.feature{grid-template-columns:1fr}.stat{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){
 body{font-size:16px}
 .wrap{padding:0 16px}
 .bar{padding:10px 0 4px}
 header.site{position:static}
 nav.main{order:3;width:100%;flex-wrap:nowrap;overflow-x:auto;gap:8px;padding:6px 0 10px;-webkit-overflow-scrolling:touch;scrollbar-width:none}
 nav.main::-webkit-scrollbar{display:none}
 nav.main a{flex:none;display:inline-flex;align-items:center;min-height:42px;padding:8px 14px;border:1px solid var(--line);border-radius:999px;background:var(--card);font-size:14px}
 .masthead{padding:24px 0 0}
 .masthead h1{font-size:34px}
 .masthead p{font-size:16.5px}
 h2.sec{font-size:24px;margin:28px 0 13px;padding-top:20px}
 .grid,.cats,.picks,.rel{grid-template-columns:1fr}
 .card{display:flex}
 .card a{display:flex;width:100%}
 .card img{width:118px;height:100%;aspect-ratio:auto;flex:none}
 .card .pad{padding:12px 14px}
 .card h3{font-size:17.5px}
 .card p{display:none}
 .feature{gap:18px;margin-top:16px}
 .feature img{aspect-ratio:16/10}
 .pick img{width:72px;height:72px}
 .buybox{grid-template-columns:1fr;padding:18px}
 .buybox img{aspect-ratio:16/10}
 article.post{padding:22px 16px 4px}
 article.post h2{font-size:23px;margin:26px 0 8px}
 .lede{font-size:17.5px}
 footer.site{margin-top:36px}
}
"""

def head(title, desc, path, extra="", ogimg=None):
    # GA4 + explicit amazon_click event: GA's automatic outbound-click event
    # does not say WHICH product was clicked. Map each SiteStripe short link
    # to its product key so the funnel (session -> Amazon click) is readable
    # per product and per landing page.
    ga = f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA_ID}");
document.addEventListener("click",function(e){{var a=e.target.closest?e.target.closest("a[href]"):null;if(!a||a.href.indexOf("link.amazon/")===-1)return;var products={{"B069CSpVFU":"blanket","B09nPdyVm":"mask","B0flxAzBs":"thermo","B0hbdqlz5":"fairy","B05Fm6zjo":"lamp","B0ih0f76O":"chopper"}};var code=a.href.split("link.amazon/")[1].split(/[?#]/)[0];gtag("event","amazon_click",{{product:products[code]||"unknown",link_code:code,link_url:a.href,page_path:location.pathname,transport_type:"beacon"}});}});</script>'''
    og = f"{SITE}/img/{ogimg}.jpg" if ogimg else f"{SITE}/img/blanket-1.jpg"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#FAF6F0">
<meta name="p:domain_verify" content="a7d8aea566a7a391274ad6a394e5ff80"/>
<link rel="canonical" href="{SITE}{path}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
{ga}
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"IndieLab","url":"{SITE}/","logo":"{SITE}/favicon-512.png"}}</script>
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"WebSite","name":"IndieLab","url":"{SITE}/"}}</script>
{extra}
</head>
<body>
<header class="site"><div class="wrap bar">
<a class="wordmark" href="/"><img class="logo" src="/favicon-192.png" alt="IndieLab logo" width="32" height="32">Indie<span>Lab</span></a>
<nav class="main" aria-label="Categories">
<a href="/category/gifts-for-mom/">For Mom</a>
<a href="/category/gifts-for-her/">For Her</a>
<a href="/category/gifts-for-him/">For Him</a>
<a href="/category/cozy-home/">Cozy Home</a>
<a href="/category/stocking-stuffers/">Stocking Stuffers</a>
<a href="/products/">Top Picks</a>
</nav>
</div></header>
"""

FOOT = f"""
<footer class="site"><div class="wrap cols">
<div style="max-width:420px">
<div class="wordmark" style="font-size:24px">Indie<span>Lab</span></div>
<p style="margin-top:8px">{TAGLINE}. Every pick is researched from what shoppers actually search for and buy.</p>
</div>
<div>
<p><strong style="color:var(--ink)">Explore</strong></p>
<p><a href="/products/">Top picks</a><br><a href="/category/cozy-home/">Cozy Christmas home</a><br><a href="/category/stocking-stuffers/">Stocking stuffers</a></p>
</div>
<div>
<p><strong style="color:var(--ink)">About</strong></p>
<p><a href="/about/">About IndieLab</a><br><a href="/affiliate-disclosure/">Affiliate disclosure</a><br><a href="/privacy-policy/">Privacy policy</a></p>
</div>
</div>
<div class="wrap" style="margin-top:24px;font-size:13px">
<p>IndieLab is a participant in the Amazon Services LLC Associates Program. As an Amazon Associate, IndieLab earns from qualifying purchases. Prices and availability on Amazon change often — check the product page for the current price.</p>
<p style="margin-top:8px">© 2026 IndieLab · indielab.online</p>
</div></footer>
</body></html>
"""

def card(post):
    cat_name = CATEGORIES[post["cat"]][0]
    return f"""<div class="card"><a href="/blog/{post['slug']}/">
<img src="/img/{post['hero']}.jpg" alt="{html.escape(post['title'])} — {html.escape(PRODUCTS[post['product']]['short'])}" loading="lazy" width="640" height="512">
<div class="pad"><span class="tag">{cat_name}</span>
<h3>{html.escape(post['title'])}</h3>
<p>{html.escape(meta_desc(post))}</p></div></a></div>"""

# Answer-first ledes (GEO): one per angle, completed with product specifics below.
LEDES = {
    "gift": "Short answer: yes — this is one of those rare gifts that gets used the same week it is opened, and then all winter. {blurb}",
    "guide": "Short answer: if you want the version people keep recommending to each other, this is it. {blurb}",
    "howto": "Short answer: the fix is simpler than you think, and it is mostly about one small tool used at the right moment. {blurb}",
    "decor": "Short answer: yes, one small change really can make the whole room feel different — this is the change. {blurb}",
    "care": "Short answer: this is the self-care gift that actually feels like a treat, not a chore. {blurb}",
    "roundup": "Short answer: if you need one small, affordable pick that still feels thoughtful, start here. {blurb}",
}

ANGLE_SECTIONS = {
    "gift": ["who", "gift"],
    "guide": ["checks", "limits"],
    "howto": ["ideas", "checks"],
    "decor": ["ideas", "who"],
    "care": ["ideas", "limits"],
    "roundup": ["who", "facts"],
}

SECTION_TITLES = {
    "who": "Who is the {short} for?",
    "checks": "What should you check before buying?",
    "limits": "What are the honest downsides?",
    "ideas": "How do you get the most from it?",
    "facts": "Quick facts about the {short}",
    "gift": "How do you gift it well?",
}

# Hand-written extra sections for specific posts (keyed by slug), inserted after
# the standard sections. Added 2026-11-23 for the viral-playbook content posts.
CUSTOM_SECTIONS = {
    "meat-temperature-chart-safe-temps-for-beef-chicken-pork-and-more": """
<h2>The meat temperature chart: USDA safe minimums</h2>
<p>These are <strong>food-safety minimums</strong>, not taste preferences. Measure the internal temperature at the thickest part of the meat with an instant-read probe, away from bone. Where a rest time is listed, let the meat rest for at least that long after it comes off the heat before carving or eating.</p>
<div class="table-wrap"><table class="temps">
<tr><th>Food</th><th>Safe minimum internal temperature</th><th>Notes</th></tr>
<tr><td>Chicken, turkey and other poultry — whole, pieces, ground, and stuffing inside poultry</td><td><strong>165°F / 74°C</strong></td><td>Probe the thickest part, away from bone.</td></tr>
<tr><td>Ground beef, pork, veal and lamb, including sausage</td><td><strong>160°F / 71°C</strong></td><td>Burgers and meatballs included. Colour is not a reliable test.</td></tr>
<tr><td>Beef, veal and lamb steaks, chops and roasts</td><td><strong>145°F / 63°C</strong></td><td>Plus a rest of at least 3 minutes.</td></tr>
<tr><td>Pork steaks, chops and roasts</td><td><strong>145°F / 63°C</strong></td><td>Plus a rest of at least 3 minutes.</td></tr>
<tr><td>Raw ham</td><td><strong>145°F / 63°C</strong></td><td>Plus a rest of at least 3 minutes.</td></tr>
<tr><td>Precooked ham, reheated</td><td><strong>165°F / 74°C</strong></td><td>Cooked hams packaged in USDA-inspected plants may be reheated to 140°F / 60°C.</td></tr>
<tr><td>Fish</td><td><strong>145°F / 63°C</strong></td><td>Or until the flesh is no longer translucent and separates easily with a fork.</td></tr>
<tr><td>Shrimp, lobster, crab and scallops</td><td><strong>No single temperature listed</strong></td><td>Cook until the flesh is pearly or white, and opaque. Clams, oysters and mussels: until the shells open during cooking.</td></tr>
<tr><td>Egg dishes, such as frittata and quiche</td><td><strong>160°F / 71°C</strong></td><td>Casseroles containing meat or poultry go to 165°F / 74°C.</td></tr>
<tr><td>Leftovers and casseroles</td><td><strong>165°F / 74°C</strong></td><td>All the way through, every time.</td></tr>
</table></div>
<p class="source-note">Source: U.S. Department of Agriculture / FoodSafety.gov, <a href="https://www.foodsafety.gov/food-safety-charts/safe-minimum-cooking-temperature">Safe Minimum Internal Temperature Chart for Cooking</a> (page updated 21 November 2024; checked December 2026).</p>
<h2>Steak doneness, by temperature</h2>
<p>Doneness is a <strong>culinary preference</strong>, and it is not the same thing as the USDA safety chart above. Rare and medium-rare steak sit <strong>below</strong> the USDA safe minimum for beef steaks of 145°F / 63°C plus a 3-minute rest, so the USDA does not describe them as safely cooked. The ranges below are culinary <strong>final temperatures after resting</strong> (ThermoWorks steak temperature guide).</p>
<div class="table-wrap"><table class="temps">
<tr><th>Doneness</th><th>Final temperature after rest</th><th>Against the USDA line</th></tr>
<tr><td>Rare</td><td>120–130°F</td><td>Below the USDA minimum</td></tr>
<tr><td>Medium-rare</td><td>130–135°F</td><td>Below the USDA minimum</td></tr>
<tr><td>Medium</td><td>135–145°F</td><td>Below the USDA minimum except at the very top</td></tr>
<tr><td>Medium-well</td><td>145–155°F</td><td>At or above it, with the 3-minute rest</td></tr>
<tr><td>Well done</td><td>155°F and up</td><td>Above it</td></tr>
<tr><td><strong>USDA safe minimum (whole cuts)</strong></td><td><strong>145°F + 3 min rest</strong></td><td>The safety line, not a doneness style</td></tr>
</table></div>
<p>Colour and clear juices both mislead; the probe does not. For the dedicated walk-through, see our <a href="/blog/steak-doneness-chart-rare-to-well-done/">steak doneness chart</a>.</p>
""",
    "steak-doneness-chart-rare-to-well-done": """
<h2>The steak doneness chart</h2>
<p>Probe the thickest part of the steak, keeping the tip in the centre and away from bone, fat or gristle. These are culinary <strong>final temperatures after resting</strong> for each style (ThermoWorks steak temperature guide) — a steak keeps cooking as it rests, so the reading off the heat is not the final one.</p>
<div class="table-wrap"><table class="temps">
<tr><th>Doneness</th><th>Final temperature after rest</th></tr>
<tr><td>Rare</td><td>120–130°F</td></tr>
<tr><td>Medium-rare</td><td>130–135°F</td></tr>
<tr><td>Medium</td><td>135–145°F</td></tr>
<tr><td>Medium-well</td><td>145–155°F</td></tr>
<tr><td>Well done</td><td>155°F and up</td></tr>
<tr><td><strong>USDA safe minimum (whole cuts)</strong></td><td><strong>145°F + 3 min rest</strong></td></tr>
</table></div>
<h2>Doneness is not the same as food safety</h2>
<p>Here is the honest part most charts skip: the USDA safe minimum for beef steaks is <strong>145°F / 63°C, plus a rest of at least 3 minutes</strong>. Rare to medium sit below that minimum (medium only touches it at the very top of its range) — so those styles are a taste choice, not something the USDA calls safely cooked. Ground beef is different again: burgers and other ground beef go to <strong>160°F / 71°C</strong>, whatever doneness you prefer in a whole steak.</p>
<p class="source-note">Doneness ranges: <a href="https://blog.thermoworks.com/steak-temps-getting-it-right/">ThermoWorks steak temperature guide</a>. Safety minimums: U.S. Department of Agriculture / FoodSafety.gov, <a href="https://www.foodsafety.gov/food-safety-charts/safe-minimum-cooking-temperature">Safe Minimum Internal Temperature Chart for Cooking</a> (page updated 21 November 2024; checked December 2026). The full chart for chicken, pork, fish, ham and leftovers is in our <a href="/blog/meat-temperature-chart-safe-temps-for-beef-chicken-pork-and-more/">meat temperature chart</a>.</p>
""",
    "collagen-mask-routine-for-glowing-skin": """
<h2>The routine, step by step</h2>
<p>A collagen hydrogel mask works best as the <strong>last step</strong> of a gentle evening routine — it seals everything in and feeds the skin for hours. Here is the order that gets the most from it:</p>
<ol>
<li><strong>Cleanse.</strong> A gentle cleanser and lukewarm water. Pat dry — do not rub.</li>
<li><strong>Tone or essence.</strong> A hydrating toner or essence, patted in while the skin is still slightly damp.</li>
<li><strong>Serum (optional).</strong> A simple hydrating serum pairs well. On mask nights, keep the rest of the routine gentle — skip strong exfoliating acids if your skin is at all sensitive.</li>
<li><strong>The mask.</strong> Apply the hydrogel mask, smooth out the edges, and settle in. As the essence absorbs over the next hours, the mask gradually turns transparent — that is the sign it has done its work.</li>
<li><strong>Wear it 3–4 hours, or overnight.</strong> The evening session suits side-sleepers; overnight suits back-sleepers.</li>
<li><strong>Remove and pat in.</strong> Peel it off and pat the remaining essence into the skin. No rinsing — that glow is the point.</li>
</ol>
<h2>How often, and when it matters most</h2>
<p>Two to three times a week is the rhythm most people settle into. The highest-value night of all is the <strong>night before</strong> something — a party, photos, a wedding, a big day at work — because the glow is at its best the next morning. Patch-test on the jawline before the first full use, as with any new skincare, and remember the honest limit: this is a temporary hydration and glow boost, not a permanent change. Used before the days that matter, it earns its place.</p>
""",
    "winter-home-decor-ideas-for-a-cozy-home": """
<h2>Which room should you warm up first?</h2>
<p>The living room — it is where the dark evenings actually happen. The trick is layered light, not more light: switch off the overhead, then place small glows at three heights. One strand of fairy lights along the mantel or shelf (eye level), a filled mason jar on the coffee table (low), and a strand woven through the wreath or along a bookcase (high). Three low glows read as warmth; one bright lamp reads as an office. A 12-pack of battery strands covers all three spots in one room with strands to spare, and because they are battery powered, none of them needs to live near an outlet.</p>
<h2>How do you make the bedroom feel like winter, not just dark?</h2>
<p>Bedrooms go cozy fastest at the headboard. Run one strand along the headboard frame — the flexible copper wire holds its shape, so it stays where you bend it — and put a second strand inside a jar or bottle on the nightstand as a soft lantern. LED fairy lights stay cool to the touch, which is why they are safe to use around bedding and fabric. Add one texture layer you can feel, not just see: a folded throw at the foot of the bed and the curtains drawn early. The room should feel finished by 7pm, not merely lit.</p>
<h2>What about the hallway everyone forgets?</h2>
<p>The hallway is the first thing you and every guest see, and it usually gets nothing. Two five-minute fixes: wrap one strand around the banister or stair rail, and one around a mirror frame — the reflection doubles the glow for free. If there is a console table or a shelf, a single lit jar there does more than a scented candle nobody lights. Because the strands are separate, the hallway, living room and bedroom can all be done from the same pack in the same evening.</p>
<h2>How do you add scent without an open flame?</h2>
<p>Light is only half of cozy; the other half is scent — and winter is exactly when you least want a naked flame near garlands, throws and wrapping paper. This is where a candle warmer lamp earns its shelf space: a warm bulb melts the top of a jar candle, so you get the full fragrance with no flame, no smoke and no soot, and the candle lasts far longer than burning it. Put one on a sideboard or hallway table, set the built-in timer, and the house smells like Christmas before anyone walks in. We go deeper on styling one into a room in <a href="/blog/the-cozy-candle-corner-every-home-needs/">the cozy candle corner guide</a>, and the lamp itself is on our <a href="/products/">top picks page</a>.</p>
<h2>How do you keep winter decor safe?</h2>
<ul>
<li><strong>Prefer flameless near fabric.</strong> Garlands, stockings, throws and curtains are all flammable — keep real candles on clear, stable surfaces well away from them, or go flameless with a warmer lamp.</li>
<li><strong>LED strands stay cool,</strong> but keep battery packs accessible (you will be switching them off nightly) and dry — not buried in a damp wreath or under a plant you water.</li>
<li><strong>Treat a warmer lamp like a lamp.</strong> The bulb and the melted wax get warm: place it on a heat-safe surface, out of reach of small children, and use the timer rather than leaving it on all night.</li>
<li><strong>Mind the cords.</strong> A warmer lamp needs an outlet; run its cord along the wall, never across a walkway or under a rug.</li>
</ul>
<h2>Winter decor questions, answered</h2>
<div class="faq"><h3>How many fairy light strands does one room need?</h3><p>Three is the sweet spot for a living room — mantel or shelf, table, and one high spot — which is why a 12-pack realistically decorates three to four rooms rather than one.</p></div>
<div class="faq"><h3>Can fairy lights stay up after Christmas?</h3><p>Yes — that is their advantage over most seasonal decor. Headboards, shelves, mirrors and jars look just as good in January as in December; only the wreath and tree strands are obviously festive.</p></div>
<div class="faq"><h3>How long do the batteries last?</h3><p>It depends on the batteries and how many hours a day they run; used for evenings only, a set typically lasts weeks. Switching strands off overnight stretches them much further.</p></div>
""",
    "christmas-mantle-decor-ideas-that-glow": """
<h2>What is the basic formula for a mantle that glows?</h2>
<p>Four layers, in this order. <strong>Greenery first:</strong> a garland laid along the mantle shelf, ends hanging slightly. <strong>Light second:</strong> fairy lights woven through the garland so the glow comes from inside the greenery, not on top of it. <strong>Height third:</strong> something tall at each end — candlesticks, small trees, stacked books — so the eye travels. <strong>A glow source last:</strong> one warm pool of light at the centre or side, which is where a candle warmer lamp does the work a real candle should not be doing this close to greenery and stockings (more on that below). Get the order right and even a plain garland looks deliberate.</p>
<h2>How do you weave fairy lights through a garland?</h2>
<p>Lay the garland first and step back. Then work one battery strand along it in loose S-curves, pushing the wire down into the branches so only the bulbs peek out — the flexible copper wire holds whatever shape you bend it into. Hide the small battery pack inside the garland at one end, somewhere you can reach it without dismantling the display; you will be switching it off every night. Two strands on a standard mantle is plenty: one reads as sparse, three starts to look like a shop window. For the full method, see our <a href="/blog/fairy-light-decor-ideas-for-christmas/">fairy light decor ideas</a>.</p>
<h2>Where do stockings fit without crowding the display?</h2>
<p>Hang stockings last, after the garland and lights are settled, and hang them from proper stocking holders or hooks at the front edge — not draped over the garland, where their weight drags it down. Space them evenly and leave a gap in the middle if the fireplace is in use, so heat and the occasional spark stay well away from fabric. Empty stockings are decor; once they are filled on Christmas Eve, check the holders still hold — a loaded stocking is heavier than it looks.</p>
<h2>Can you put a candle on the mantle safely?</h2>
<p>Honestly: it is the riskiest place in the house for one. A mantle concentrates everything a flame should avoid — dry garland, hanging stockings, cards, tinsel — usually within inches. The flame-free way to get the same glow and scent is an electric candle warmer lamp: a warm bulb melts the top layer of a jar candle, releasing the fragrance with no flame, no smoke and no soot, and the wax melts evenly instead of tunnelling, so the candle lasts far longer. Style it at one end of the mantle where its cord can drop neatly behind, or on the hearth beside the fireplace if the mantle is crowded. Two practical checks: it needs an outlet within cord reach, and it is made for jar candles — pillars and open wax-melt dishes are not what it fits. The built-in timer is the feature to use here: scent and glow for the evening, off by itself after.</p>
<h2>No fireplace? How do you fake a mantle?</h2>
<p>The formula travels. A floating shelf, the top of a low bookcase, a console table or even a wide windowsill can all carry the same four layers: a shorter garland, one strand of lights, something tall at each end, stockings hung from the front edge with removable hooks. A warmer lamp actually works better on a shelf than a real candle would — no flame near the wall or the shelf above. Plenty of the most-saved mantle photos online are shelves in rentals; nobody can tell from the picture, and nobody in the room minds.</p>
<h2>Mantle questions, answered</h2>
<div class="faq"><h3>How long a garland do I need for a standard mantle?</h3><p>Measure the mantle shelf and add roughly half as much again — the drape and the hanging ends are what make it look generous rather than stretched. A garland cut exactly to the shelf always looks mean.</p></div>
<div class="faq"><h3>Are fairy lights safe inside a garland?</h3><p>LED strands stay cool to the touch, which is why they are the standard choice for wreaths and garlands. Keep the battery pack reachable and dry, and switch the strands off overnight.</p></div>
<div class="faq"><h3>Does a candle warmer lamp smell as strong as a burning candle?</h3><p>Yes — the bulb melts the whole top layer of wax, so the fragrance throw is at least as good as a flame, and it starts within minutes. What you do not get is the flicker; what you gain is no soot on the wall above the mantle.</p></div>
""",
}

# Utility charts (2026-12-11): the full charts behind the utility reel/pin lane,
# added INTO the existing posts those posts point to. Numbers are copied exactly
# from UTILITY_LANE.md and its cited sources; no new posts, slugs or titles.
# The lane's original candle-warmer wax-melt charts are deliberately NOT here:
# the lamp we list is for jar candles only (see PRODUCTS["lamp"]["limits"]), so
# wax-cube timing on its posts would mislead buyers. The lamp tables below use
# the lane's corrected jar-candle guidance only (2026-12-11, [LAMP] sources).
def _chart(title, intro, headers, rows, note=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    out = f'<h2>{title}</h2>\n<p>{intro}</p>\n<div class="table-wrap"><table class="temps"><tr>{th}</tr>{trs}</table></div>\n'
    if note:
        out += f'<p class="source-note">{note}</p>\n'
    return out

_USDA_TEMP = 'Source: U.S. Department of Agriculture / FoodSafety.gov, <a href="https://www.foodsafety.gov/food-safety-charts/safe-minimum-cooking-temperature">Safe Minimum Internal Temperature Chart for Cooking</a> (updated 21 November 2024; checked December 2026).'
_USDA_COLD = 'Sources: FoodSafety.gov, <a href="https://www.foodsafety.gov/food-safety-charts/cold-food-storage-charts">Cold Food Storage Chart</a>, and USDA FSIS, <a href="https://ask.fsis.usda.gov/article/How-do-I-handle-leftovers-safely/">How do I handle leftovers safely?</a> (checked December 2026).'

UTILITY_SECTIONS = {
    "how-to-check-chicken-is-cooked-safely": _chart(
        "Chicken temperature chart: one number for all poultry",
        "Chicken is done at <strong>165°F (74°C)</strong> — every cut, every time. Probe the thickest part, away from bone; colour and clear juices are not reliable tests.",
        ("Cut", "USDA safe minimum"),
        [("Chicken breast", "165°F (74°C)"), ("Thighs, legs, wings", "165°F (74°C)"),
         ("Whole chicken", "165°F (74°C)"), ("Ground chicken", "165°F (74°C)"),
         ("Stuffing inside poultry", "165°F (74°C)")],
        _USDA_TEMP),
    "holiday-ham-cooking-temperatures": _chart(
        "Pork and ham temperature chart",
        "Pork chops and roasts are done at <strong>145°F plus a 3-minute rest</strong> — and at 145°F pork can still look slightly pink. Trust the thermometer, not the colour.",
        ("Pork", "USDA safe minimum"),
        [("Steaks, roasts, chops", "145°F (63°C), rest 3 minutes"),
         ("Ground pork + sausage", "160°F (71°C)"),
         ("Raw ham", "145°F (63°C), rest 3 minutes"),
         ("Precooked ham, reheat", "165°F (74°C); 140°F (60°C) if packaged in a USDA-inspected plant")],
        _USDA_TEMP),
    "never-serve-dry-turkey-again": _chart(
        "Turkey temperature chart: check three spots",
        "A whole turkey is done at <strong>165°F (74°C)</strong> — but one reading is not enough, because a big bird cooks unevenly. Check all three spots below.",
        ("Check", "Number / place"),
        [("Whole turkey", "165°F (74°C)"), ("Spot 1", "Innermost part of the thigh"),
         ("Spot 2", "Innermost part of the wing"), ("Spot 3", "Thickest part of the breast"),
         ("Stuffing inside the bird", "165°F (74°C) too")],
        _USDA_TEMP + " Probe placement: USDA FSIS food-thermometer guidance."),
    "how-to-tell-when-steak-is-done": _chart(
        "Resting and carryover: steak keeps cooking as it rests",
        "The centre of a steak keeps rising after it leaves the heat. How much depends on thickness and how hot you cooked it — which is why culinary charts quote final temperatures after resting. The safety rule is separate: for the USDA minimum, whole cuts should reach <strong>145°F and then rest at least 3 minutes</strong>.",
        ("Situation", "What happens"),
        [("USDA whole cuts (145°F)", "Rest at least 3 minutes — part of the safety rule"),
         ("Thinner steak, resting", "Centre rises about 3–5°F"),
         ("Larger/thick steak, resting", "Centre can rise 10–15°F"),
         ("Low-heat cooking", "Less carryover, about 2–5°F"),
         ("Chef tip", "Pull ~5°F before your culinary target")],
        'Carryover ranges: <a href="https://blog.thermoworks.com/steak-temps-getting-it-right/">ThermoWorks steak temperature guide</a> (culinary guidance, not a safety rule). ' + _USDA_TEMP),
    "instant-read-thermometer-a-grill-essential": _chart(
        "Where to put the probe",
        "A thermometer only tells the truth about the spot it is in. The general rule: the thickest part, away from bone, fat or gristle.",
        ("Food", "Where the probe goes"),
        [("General rule", "Thickest part, away from bone, fat or gristle"),
         ("Thin foods (burgers, chops)", "In through the side to the centre"),
         ("Whole poultry", "Innermost thigh + innermost wing + thickest breast"),
         ("Roasts/steaks", "Centre of the thickest part"),
         ("Reading", "Wait for it to settle before you decide")],
        "Source: USDA FSIS food-thermometer placement guidance (checked December 2026)."),
    "kitchen-gadgets-every-home-cook-needs": _chart(
        "Reheating leftovers: the temperatures to save",
        "Reheat leftovers to <strong>165°F (74°C)</strong> all the way through — whatever temperature they were originally cooked to.",
        ("Item", "Number"),
        [("Leftovers, any type", "Reheat to 165°F (74°C)"), ("Casseroles", "165°F (74°C)"),
         ("Egg dishes (frittata, quiche)", "160°F (71°C)"), ("Fridge", "40°F or below"),
         ("Leftovers keep", "3 to 4 days")],
        _USDA_TEMP + ' Storage: USDA FSIS, <a href="https://ask.fsis.usda.gov/article/How-do-I-handle-leftovers-safely/">How do I handle leftovers safely?</a>'),
    "heated-blanket-gift-idea-for-cold-sleepers": _chart(
        "Heated blanket settings: high to preheat, low to sleep",
        "A handy rule of thumb from manufacturer guidance — settings vary by model and makers do not publish a universal temperature per setting, so <strong>your blanket's own manual wins</strong>. The dial below is one maker's 1–9 example, not a promise about every blanket.",
        ("Setting (example 1–9 dial)", "Maker guidance"),
        [("1–3 Low", "Gentle heat for all-night use"), ("4–6 Medium", "Medium heat"),
         ("7–9 High", "Preheating only"),
         ("High settings", "Do not sleep on them more than 30 minutes"),
         ("Auto-off (example)", "Sunbeam blankets/pads 10 hours; throws 3 hours")],
        "Source: Sunbeam electric blanket user guide and manufacturer cautions (checked December 2026). Guidance, not a safety certification — check your manual."),
    "stay-warm-all-winter-electric-heated-throw": _chart(
        "Heated blanket safety: lay it flat, never fold it",
        "The safety basics that matter more than any setting — from CPSC/UL guidance and maker warnings. Your blanket's manual is still the final word.",
        ("Rule", "Why / detail"),
        [("Lay flat, untucked", "Folded/bunched blankets may overheat"),
         ("Nothing on top in use", "No other blankets, comforters or sleeping pets (CPSC)"),
         ("Not for infants/children", "Also not for anyone incapacitated or insensitive to heat"),
         ("Check each season", "Cracks, frayed or charred spots = discard"),
         ("Auto-shutoff", "Use it; turn off/unplug when not in use")],
        "Source: CPSC/UL safety basics and manufacturer warnings (checked December 2026)."),
    "how-to-use-an-overnight-collagen-mask": _chart(
        "How long to leave the collagen mask on",
        "The brand's own directions: <strong>3–4 hours in the daytime, or overnight</strong>. The gel turning transparent is the signal it has done its work.",
        ("Use", "Brand directions"),
        [("Overnight", "Last step of routine, remove next morning"),
         ("Daytime", "3–4 hours, or until it becomes transparent"),
         ("Before", "Cleanse, then toner or serum"),
         ("Pro tip", "Eye/mouth pieces on nose sides, under eyes or neck"),
         ("After", "Pat in remaining essence, no rinse needed")],
        'Source: <a href="https://biodance.com/pages/biodance-collagen-mask-faq">BIODANCE official product page and FAQ</a> (checked December 2026). Cosmetic directions, not medical advice.'),
    "collagen-mask-routine-for-glowing-skin": _chart(
        "How often? A few nights a week, not every night",
        "The official directions give a wear time, not a strict weekly prescription — so here is the honest version, without invented percentages or medical claims.",
        ("Question", "Honest answer"),
        [("Wear time (official)", "3–4 hours daytime or overnight"),
         ("Signal it's done", "Gel turns transparent"),
         ("Frequency", "A few times a week is common brand/retailer guidance — not a medical rule"),
         ("Sensitive skin", "Patch-test first; skip broken/irritated skin"),
         ("Morning after", "Moisturiser + sunscreen as usual")],
        'Source: <a href="https://biodance.com/pages/biodance-collagen-mask-faq">BIODANCE official FAQ</a> (checked December 2026).'),
    "how-to-put-lights-on-a-christmas-tree": _chart(
        "How many lights does a Christmas tree need?",
        "The retailer rule of thumb is about <strong>100 mini lights per vertical foot</strong> of tree, or around 150 for a bright look. Fairy/micro strands are subtler than standard mini lights, so treat this as a starting point, not a guarantee — and test every strand before you hang it.",
        ("Tree height", "Standard (100/ft)", "Bright (150/ft)"),
        [("4 ft", "400", "600"), ("5 ft", "500", "750"), ("6 ft", "600", "900"),
         ("7.5 ft", "750", "1,125"), ("9 ft", "900", "1,350")],
        "Source: retailer rule of thumb (~100 mini lights per vertical foot; Heal's, Bob Vila, Christmas Lights Etc.), checked December 2026. Guidance, not a safety rule."),
    "christmas-tree-lights-ideas-that-sparkle": _chart(
        "Pick your glow: lights per foot, by look",
        "A handy rule of thumb for mini lights — fairy strands read softer, so lean to the higher end if you want the same brightness.",
        ("Look", "Mini lights per foot"),
        [("Soft and understated", "About 50–75"), ("Classic Christmas glow", "About 100"),
         ("Rich and luminous", "About 150–200"), ("Before you hang", "Test every strand first")],
        "Source: retailer intensity guidance (checked December 2026). Guidance, not a safety rule."),
    "how-to-use-a-candle-warmer-lamp": _chart(
        "Candle warmer lamp setup: height, sessions and bulb",
        "The one adjustment that matters most: keep the bulb <strong>about 2–4 inches above the wax surface</strong>. Too far and the top layer barely melts; the rest is short sessions and the right bulb. This is jar-candle guidance — <strong>your lamp's own manual wins</strong>.",
        ("Step", "Guidance"),
        [("Bulb height", "About 2–4 inches above the wax surface"),
         ("Melt pool", "Top layer melts from above, scent builds as it liquefies"),
         ("Session", "1–2 hours is usually enough to scent a room"),
         ("Maximum", "Never more than 4 hours at a time"),
         ("Bulb type", "Halogen/incandescent warming bulb — an LED will not melt wax")],
        'Switch it off when you leave or go to bed, like any appliance; the jar and bulb get hot, so keep it away from kids and pets. Source: <a href="https://treyfarley.com/blogs/news/candle-warmer-lamp-guide">Trey Farley candle warmer lamp guide</a> (checked December 2026). Maker/retailer guidance, not a safety certification.'),
    "how-to-make-jar-candles-last-longer": _chart(
        "Why the wax stays but the scent fades first",
        "Under a warmer lamp a jar candle lasts longer because the wax is melted, not burned away — but there is <strong>no universal hour count</strong> for a jar under a lamp, and anyone printing one is guessing. Here is the honest version.",
        ("Question", "Guidance"),
        [("Why jars last longer", "Wax is melted, not burned away"),
         ("What runs out first", "Fragrance oils evaporate before the wax"),
         ("Timer habit", "Short sessions (1–2 h, max 4 h) beat all day"),
         ("Scent gone but wax left", "Normal — the top layer loses scent first"),
         ("Remember", "Jar candles only, no pillars or open melt dishes")],
        'Sources: <a href="https://treyfarley.com/blogs/news/candle-warmer-lamp-guide">Trey Farley candle warmer lamp guide</a> and <a href="https://mburcandle.co/blogs/mbur-blog/do-candle-warmers-use-up-candles-faster-or-slower-the-surprising-truth">MBur Candle Co. on warmer scent life</a> (checked December 2026). Guidance, not a guarantee — jars and fragrances vary.'),
    "candle-warmer-lamp-with-timer-why-it-matters": _chart(
        "How long to run it: the session lengths to set",
        "A timer earns its keep because the right session is shorter than most people guess: <strong>1–2 hours is usually enough to scent a room, and never more than 4 hours at a time</strong>. Running a jar all day mostly spends its fragrance faster — the wax stays, the scent fades first.",
        ("Habit", "Guidance"),
        [("A normal session", "1–2 hours is usually enough to scent a room"),
         ("The ceiling", "Never more than 4 hours at a time"),
         ("All day instead", "Short sessions (1–2 h, max 4 h) beat all day"),
         ("Leaving or bedtime", "Switch off when you leave or go to bed, like any appliance"),
         ("Bulb height still matters", "About 2–4 inches above the wax surface")],
        'The jar and bulb get hot in use, so keep the lamp away from kids and pets, and use jar candles only — no pillars or open melt dishes. Sources: <a href="https://treyfarley.com/blogs/news/candle-warmer-lamp-guide">Trey Farley candle warmer lamp guide</a> and <a href="https://mburcandle.co/blogs/mbur-blog/do-candle-warmers-use-up-candles-faster-or-slower-the-surprising-truth">MBur Candle Co. on warmer scent life and timers</a> (checked December 2026). Your lamp manual wins.'),
}
for _slug, _html in UTILITY_SECTIONS.items():
    CUSTOM_SECTIONS[_slug] = CUSTOM_SECTIONS.get(_slug, "") + _html

# Chopper/kitchen charts live on /products/ — there is no chopper blog post, and
# the website-first rule already sends chopper content to the products page.
PRODUCTS_CHARTS = (
    "<h2>Kitchen charts worth saving</h2>\n"
    "<p>The storage and prep numbers behind our chopper guides, in one place.</p>\n"
    + _chart(
        "How long leftovers last in the fridge",
        "Leftovers keep <strong>3 to 4 days</strong> in a fridge at 40°F (4°C) or below — and they need to get chilled promptly.",
        ("Food", "Fridge"),
        [("Cooked meat or poultry leftovers", "3 to 4 days"),
         ("Soups and stews (veg or meat)", "3 to 4 days"),
         ("Egg/chicken/ham/tuna/macaroni salads", "3 to 4 days"),
         ("Hard-cooked eggs", "1 week"),
         ("Get food chilled", "Within 2 hours (1 hour if above 90°F)")],
        _USDA_COLD)
    + _chart(
        "Chopped vegetables: chop once, chill fast",
        "The honest version: the official chart has no single \"cut veg\" day count, so we do not print one as a USDA rule.",
        ("Step", "Guidance"),
        [("Fridge temperature", "40°F (4°C) or below"),
         ("Cut produce", "Refrigerate promptly, sealed container; use within a few days"),
         ("Cooked veg in soups/stews", "3 to 4 days"),
         ("Salads (egg/chicken/tuna…)", "3 to 4 days"),
         ("Sitting out", "Chill within 2 hours (1 hour above 90°F)")],
        _USDA_COLD)
    + _chart(
        "Dice sizes: what medium dice really means",
        "The culinary standard cuts — <strong>medium dice is 1/2 inch cubes</strong>. Even pieces are the point: they cook at the same speed.",
        ("Cut", "Size", "Good for"),
        [("Brunoise", "1/8 × 1/8 inch", "Garnish, fine sauces"),
         ("Small dice", "1/4 × 1/4 inch", "Sauces, salsas"),
         ("Medium dice", "1/2 × 1/2 inch", "Soups, stews, stir-fries"),
         ("Large dice", "3/4 × 3/4 inch", "Roasting, chunky stews")],
        'Source: <a href="https://www.webstaurantstore.com/article/796/types-of-knife-cuts.html">WebstaurantStore, Types of Knife Cuts</a> (checked December 2026).')
    + _chart(
        "How to store onions",
        "Whole onions want cool, dry and airy — about a month in the pantry. Cut onion is a fridge job, sealed, for several days; there is no fixed government day count for it.",
        ("Onion", "Keeps"),
        [("Whole dry, pantry (cool, dry, airy)", "About 1 month"),
         ("Whole dry, fridge", "About 2 months"),
         ("Cut/chopped raw", "Sealed in fridge, several days"),
         ("Chopped, freezer", "10–12 months"),
         ("Green onions, fridge", "About 1 week"),
         ("Cooked onion leftovers", "3–4 days")],
        "Sources: USDA FoodKeeper onion times and National Onion Association cut-onion guidance (checked December 2026).")
)


def section_html(kind, prod):
    title = SECTION_TITLES[kind].format(short=prod["short"].lower())
    if kind == "who":
        body = f"<p>{prod['who']}</p>"
    elif kind == "checks":
        body = "<ul>" + "".join(f"<li>{c}</li>" for c in prod["checks"]) + "</ul>"
    elif kind == "limits":
        body = f"<p>{prod['limits']}</p>"
    elif kind == "ideas":
        body = "<ul>" + "".join(f"<li>{i}</li>" for i in prod["ideas"]) + "</ul>"
    elif kind == "facts":
        body = "<ul>" + "".join(f"<li>{f}</li>" for f in prod["facts"]) + "</ul>"
    elif kind == "gift":
        body = (f"<p>Wrap it simply, and pair it with {prod['pair']}. Add a short note saying why you picked it — "
                f"one honest sentence does more than any gift tag.</p>")
    return f"<h2>{title}</h2>\n{body}"

def post_body(post):
    prod = PRODUCTS[post["product"]]
    cat_name, _, _ = CATEGORIES[post["cat"]]
    lede = LEDES[post["angle"]].format(blurb=prod["blurb"])
    points = "".join(f"<li>{p}</li>" for p in prod["points"])
    pool = prod["faqs"]
    start = sum(post["slug"].encode()) % len(pool)
    faqs = [pool[(start + i) % len(pool)] for i in range(min(4, len(pool)))]
    faq_html = "".join(f'<div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs)
    hw = HANDWRITTEN.get(post["slug"])
    if hw:
        faqs = hw["faqs"]
        faq_html = "".join(f'<div class="faq"><h3>{q}</h3><p>{a}</p></div>' for q, a in faqs)
        secs = hw["body"]
        lede = hw["lede"]
    else:
        secs = "\n".join(section_html(k, prod) for k in ANGLE_SECTIONS[post["angle"]])
        custom = CUSTOM_SECTIONS.get(post["slug"], "")
        if custom:
            secs = secs + "\n" + custom
    rel = related(post)
    rel_html = "".join(f"""<div class="card"><a href="/blog/{r['slug']}/">
<img src="/img/{r['hero']}.jpg" alt="{html.escape(r['title'])}" loading="lazy" width="640" height="512">
<div class="pad"><h3>{html.escape(r['title'])}</h3></div></a></div>""" for r in rel)
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}
    art_ld = {"@context": "https://schema.org", "@type": "Article",
              "headline": post["title"], "description": meta_desc(post),
              "image": f"{SITE}/img/{post['hero']}.jpg", "datePublished": (HANDWRITTEN.get(post["slug"],{}).get("date", DATE)), "dateModified": (HANDWRITTEN.get(post["slug"],{}).get("date", DATE)),
              "author": {"@type": "Organization", "name": "IndieLab"},
              "publisher": {"@type": "Organization", "name": "IndieLab"},
              "mainEntityOfPage": f"{SITE}/blog/{post['slug']}/"}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": cat_name, "item": f"{SITE}/category/{post['cat']}/"},
        {"@type": "ListItem", "position": 3, "name": post["title"]}]}
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in (art_ld, faq_ld, crumb_ld))
    why_html = "" if hw else (f"<h2>Why does the {prod['short'].lower()} make the list?</h2>\n<ul>{points}</ul>")
    when_html = "" if hw else ("<h2>When should you order it?</h2>\n"
        "<p>Order by mid-December to be safe — delivery windows stretch in the last two weeks, "
        "and popular gift picks do sell out. Prices also move through the season, so the price on "
        "the Amazon page today may not be the price tomorrow. Check the size, colour and pack "
        "options before ordering; the most-gifted variant is not always the default one.</p>")
    body = f"""
<p class="crumbs"><a href="/">Home</a> · <a href="/category/{post['cat']}/">{cat_name}</a> · {html.escape(prod['short'])}</p>
<h1>{html.escape(post['title'])}</h1>
<p class="meta">By the IndieLab editors · Updated {HANDWRITTEN.get(post["slug"],{}).get("date_human", DATE_HUMAN)} · {HANDWRITTEN.get(post["slug"],{}).get("read_mins", 3)} min read</p>
<img class="hero" src="/img/{post['hero']}.jpg" alt="{html.escape(post['title'])} — {html.escape(prod['short'])}" width="1200" height="788">
<div class="disc">This post contains affiliate links. If you buy through them, IndieLab may earn a commission at no extra cost to you. <a href="/affiliate-disclosure/">How this works</a></div>
<p class="lede">{lede}</p>
{why_html}
{secs}
<img class="mid" src="/img/{post['second']}.jpg" alt="{html.escape(prod['name'])} in a home setting" loading="lazy" width="1200" height="713">
<div class="buybox">
<img src="/img/{post['buyimg']}.jpg" alt="{html.escape(prod['name'])}" loading="lazy" width="360" height="396">
<div>
<h3>{html.escape(prod['name'])}</h3>
<p>{html.escape(prod['blurb'])}</p>
<a class="btn" href="{prod['link']}" rel="nofollow sponsored noopener" target="_blank">Check price on Amazon</a>
<p style="font-size:13px;color:var(--muted);margin-top:10px">As an Amazon Associate, IndieLab earns from qualifying purchases.</p>
</div></div>
{when_html}
<h2>Questions, answered</h2>
{faq_html}
<h2>Keep exploring</h2>
<div class="rel">{rel_html}</div>
<p style="margin-top:18px">More in <a href="/category/{post['cat']}/">{cat_name}</a> · See all <a href="/products/">top picks</a></p>
"""
    return body, ld

def page(path, content):
    full = os.path.join(DIST, path.strip("/"), "index.html") if path != "/" else os.path.join(DIST, "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(content)

def build():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    os.makedirs(os.path.join(DIST, "img"))
    for f in os.listdir(IMG_SRC):
        if f.endswith((".jpg", ".gif")):
            shutil.copy(os.path.join(IMG_SRC, f), os.path.join(DIST, "img", f))
    with open(os.path.join(DIST, "styles.css"), "w") as f:
        f.write(CSS.strip())
    with open(os.path.join(DIST, "vercel.json"), "w") as f:
        json.dump({"cleanUrls": True}, f)
    for fav in ("favicon.ico", "favicon-32.png", "favicon-192.png", "favicon-512.png", "apple-touch-icon.png"):
        src_f = os.path.join(ROOT, fav)
        if os.path.exists(src_f):
            shutil.copy(src_f, os.path.join(DIST, fav))

    urls = ["/"]
    # ---- posts
    for post in POSTS:
        body, ld = post_body(post)
        content = head(f"{post['title']} — {SITE_NAME}", meta_desc(post), f"/blog/{post['slug']}/", extra=ld, ogimg=post["hero"]) \
            + f'<article class="post">{body}</article>' + FOOT
        page(f"/blog/{post['slug']}/", content)
        urls.append(f"/blog/{post['slug']}/")
    # ---- categories
    for cslug, (cname, cimg, cint) in CATEGORIES.items():
        posts = [p for p in POSTS if p["cat"] == cslug]
        cards = "".join(card(p) for p in posts)
        content = head(f"{cname} — {SITE_NAME}", f"{cname}: {cint}", f"/category/{cslug}/", ogimg=cimg) + f"""
<div class="wrap">
<div class="masthead"><p class="kicker">Gift guides</p><h1 style="font-size:clamp(32px,4.4vw,48px)">{cname}</h1>
<p>{cint}</p></div>
<div class="grid" style="margin-top:24px">{cards}</div>
</div>""" + FOOT
        page(f"/category/{cslug}/", content)
        urls.append(f"/category/{cslug}/")
    # ---- home (dense: feature, picks, categories, latest, trending)
    feat = POSTS[0]
    featprod = PRODUCTS[feat["product"]]
    picks_html = ""
    for key in ("blanket", "mask", "thermo", "fairy", "lamp", "chopper"):
        pr = PRODUCTS[key]
        pool = image_pool(key)
        picks_html += f"""<div class="pick"><img src="/img/{pool[0]}.jpg" alt="{html.escape(pr['name'])}" loading="lazy" width="164" height="164">
<div><h3>{html.escape(pr['name'])}</h3><p>{html.escape(pr['blurb'])}</p>
<p><a href="{pr['link']}" rel="nofollow sponsored noopener" target="_blank">Check price on Amazon</a></p></div></div>"""
    cats_html = ""
    for cslug, (cname, cimg, cint) in CATEGORIES.items():
        n = len([p for p in POSTS if p["cat"] == cslug])
        cats_html += f"""<div class="cat-card"><a href="/category/{cslug}/">
<img src="/img/{cimg}.jpg" alt="{cname}" loading="lazy" width="720" height="428">
<div class="lbl"><h3>{cname}</h3><p>{n} gift guides</p></div></a></div>"""
    latest = "".join(card(p) for p in POSTS[1:10])
    trend_posts = [POSTS[i] for i in (24, 11, 32, 40, 4, 15)]
    trend = "".join(f'<a href="/blog/{p["slug"]}/">{html.escape(p["title"])}</a>' for p in trend_posts)
    home = head(f"{SITE_NAME} — {TAGLINE}", "IndieLab tracks what shoppers search for on Pinterest and Amazon, then writes the short, honest guide for each find — who it suits, how to gift it, and where to get it.", "/") + f"""
<div class="wrap">
<div class="masthead hero-grid">
<div>
<p class="kicker">Gift guides · Cozy home · Kitchen finds</p>
<h1>Gifts people actually use, found without the doom-scroll.</h1>
<p>IndieLab tracks what shoppers search for on Pinterest and Amazon, then writes the short, honest guide for each find — who it suits, how to gift it, and where to get it.</p>
<div class="chips">
<a href="/category/gifts-for-mom/">For Mom</a><a href="/category/gifts-for-her/">For Her</a><a href="/category/gifts-for-him/">For Him</a><a href="/category/stocking-stuffers/">Under the tree: stocking stuffers</a><a href="/products/">Top picks</a>
</div>
</div>
<div class="hero-gif"><img src="/img/cozy.gif" alt="A cat asleep under a cozy plaid blanket while fairy lights twinkle" width="500" height="334"></div>
</div>
<div class="feature">
<img src="/img/{feat['hero']}.jpg" alt="{html.escape(feat['title'])}" width="980" height="833">
<div>
<p class="kicker">Featured guide</p>
<h2>{html.escape(feat['title'])}</h2>
<p>{html.escape(featprod['blurb'])} Who it suits, what to check before you buy, and how to gift it well — in one short read.</p>
<a class="btn" href="/blog/{feat['slug']}/">Read the guide</a>
</div>
</div>
<h2 class="sec">This season's top picks</h2>
<div class="picks">{picks_html}</div>
<h2 class="sec">Shop by who you're buying for</h2>
<div class="cats">{cats_html}</div>
<h2 class="sec">Trending searches</h2>
<div class="chips">{trend}</div>
<h2 class="sec">Latest gift guides</h2>
<div class="grid">{latest}</div>
<p style="margin-top:22px">Looking for something specific? Start with the <a href="/products/">top picks</a> or browse <a href="/category/cozy-home/">cozy home</a> and <a href="/category/kitchen-gadgets/">kitchen gadgets</a>.</p>
</div>""" + FOOT
    page("/", home)
    # ---- products
    rows = ""
    for key, pr in PRODUCTS.items():
        pool = image_pool(key)
        pts = "".join(f"<li>{p}</li>" for p in pr["points"])
        rows += f"""<div class="buybox">
<img src="/img/{pool[0]}.jpg" alt="{html.escape(pr['name'])}" loading="lazy" width="360" height="396">
<div><h3>{html.escape(pr['name'])}</h3><p>{html.escape(pr['blurb'])}</p><ul>{pts}</ul>
<a class="btn" href="{pr['link']}" rel="nofollow sponsored noopener" target="_blank">Check price on Amazon</a></div></div>"""
    page("/products/", head(f"Top Picks — {SITE_NAME}", "The IndieLab top picks: the gift and home finds our guides keep coming back to, each with an honest summary and a direct Amazon link.", "/products/") + f"""
<article class="post" style="max-width:860px">
<p class="kicker">Top picks</p>
<h1>The finds our guides keep coming back to</h1>
<p class="lede">Six products, one standard: we would gift every one of these ourselves. Each links straight to Amazon — prices there are the live ones.</p>
{rows}
{PRODUCTS_CHARTS}
</article>""" + FOOT)
    urls.append("/products/")
    # ---- about / disclosure / privacy
    page("/about/", head(f"About — {SITE_NAME}", "About IndieLab: how we pick the gift and home finds we write about.", "/about/") + """
<article class="post">
<p class="kicker">About</p>
<h1>What IndieLab is</h1>
<p>IndieLab is a small gift-guide publication. We watch what people actually search for and save on Pinterest and Amazon, then write the guide we would want before buying: who the product suits, what to check, what the honest downsides are, and how to gift it well.</p>
<h2>How we pick</h2>
<p>Every pick starts as a search trend — real people looking for a real problem to solve. We check the listing, the variants and the details that matter before writing. If a product has a limitation worth knowing, it goes in the guide, not under the rug.</p>
<h2>How we earn</h2>
<p>Guides contain Amazon affiliate links. If you buy through one, we may earn a commission at no extra cost to you. That is the whole business model — no paid placements, no sponsored rankings. See the <a href="/affiliate-disclosure/">affiliate disclosure</a>.</p>
</article>""" + FOOT)
    urls.append("/about/")
    page("/affiliate-disclosure/", head(f"Affiliate Disclosure — {SITE_NAME}", "IndieLab's affiliate disclosure: Amazon Associates participation and how commissions work.", "/affiliate-disclosure/") + """
<article class="post">
<p class="kicker">Disclosure</p>
<h1>Affiliate disclosure</h1>
<p>IndieLab (indielab.online) is a participant in the Amazon Services LLC Associates Program, an affiliate advertising program designed to provide a means for sites to earn advertising fees by advertising and linking to Amazon.com. As an Amazon Associate, IndieLab earns from qualifying purchases.</p>
<p>Product links on this site are affiliate links. If you click one and make a purchase, we may receive a small commission — at no additional cost to you. Prices and availability shown on Amazon at the time of purchase apply.</p>
<p>Commissions never decide what we recommend. Products appear in our guides because shoppers search for them and because they pass our checks; the honest limitations of every pick are printed in its guide.</p>
</article>""" + FOOT)
    urls.append("/affiliate-disclosure/")
    page("/privacy-policy/", head(f"Privacy Policy — {SITE_NAME}", "IndieLab privacy policy: analytics, cookies and affiliate links explained plainly.", "/privacy-policy/") + """
<article class="post">
<p class="kicker">Privacy</p>
<h1>Privacy policy</h1>
<p>This site is a static publication: it has no accounts, no comments and no forms, and it does not collect names or email addresses.</p>
<h2>Analytics</h2>
<p>We use Google Analytics to understand which guides get read, so we can write more of the useful kind. Google Analytics uses cookies and records anonymous usage data such as pages visited, device type and approximate region. You can block cookies in your browser settings at any time.</p>
<h2>Affiliate links</h2>
<p>Links to Amazon are affiliate links. When you follow one, Amazon's own privacy policy governs what happens on their site, including any purchase you make.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page.</p>
</article>""" + FOOT)
    urls.append("/privacy-policy/")
    # ---- admin (static overview)
    stat = f"""<div class="stat">
<div class="box"><div class="num">{len(POSTS)}</div><div class="lab">Published guides</div></div>
<div class="box"><div class="num">{len(PRODUCTS)}</div><div class="lab">Products tracked</div></div>
<div class="box"><div class="num">{len(CATEGORIES)}</div><div class="lab">Categories</div></div>
<div class="box"><div class="num">{'Live' if GA_ID != 'G-XXXXXXXXXX' else 'Not set'}</div><div class="lab">Google Analytics ({GA_ID})</div></div>
</div>"""
    prod_rows = "".join(f"<tr><td>{html.escape(pr['name'])}</td><td><a href=\"{pr['link']}\">{pr['link']}</a></td></tr>" for pr in PRODUCTS.values())
    post_rows = "".join(f"<tr><td><a href=\"/blog/{p['slug']}/\">{html.escape(p['title'])}</a></td><td>{CATEGORIES[p['cat']][0]}</td><td>{PRODUCTS[p['product']]['short']}</td></tr>" for p in POSTS)
    page("/admin/", head(f"Admin — {SITE_NAME}", "IndieLab admin overview.", "/admin/", extra='<meta name="robots" content="noindex,nofollow">') + f"""
<div class="wrap">
<div class="masthead"><p class="kicker">Admin</p><h1 style="font-size:40px">Site overview</h1></div>
{stat}
<div class="note">This dashboard is a static overview generated at build time. To publish or change content, edit <strong>build.py</strong>, rebuild, and push — Vercel redeploys automatically. GA4 reports live data at analytics.google.com.</div>
<h2 class="sec">Products &amp; affiliate links</h2>
<table class="admin"><tr><th>Product</th><th>Affiliate link</th></tr>{prod_rows}</table>
<h2 class="sec">All guides</h2>
<table class="admin"><tr><th>Title</th><th>Category</th><th>Product</th></tr>{post_rows}</table>
</div>""" + FOOT)
    # ---- sitemap + robots
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"<url><loc>{SITE}{u}</loc><lastmod>{DATE}</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(DIST, "sitemap.xml"), "w") as f:
        f.write("\n".join(sm))
    with open(os.path.join(DIST, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE}/sitemap.xml\n")
    print(f"Built {len(POSTS)} posts, {len(CATEGORIES)} categories, home, products, about, disclosure, privacy, admin → dist/")

if __name__ == "__main__":
    build()
