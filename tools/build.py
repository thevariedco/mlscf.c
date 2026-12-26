#!/usr/bin/env python3
"""Builds the Miles Café & Co. redesign: four static pages sharing one CSS and JS file.
All copy comes from the live site (Dec 26, 2026)."""
import html, os, sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/miles-cafe-redesign"
E = html.escape
EMAIL = "hello@milescafe.co"
QUOTE_FORM = "cms92qkte0003jx043zqxn2o7"

PAGES = {
    "index.html": ("Miles Café & Co. — Craft beverage catering",
                   "Slow-steeped coffee, matcha, and refreshers poured on site. Tell us the headcount, we bring the bar.",
                   "https://milescafe.co/", "Home"),
    "catering.html": ("Catering — Miles Café & Co.",
                      "A full espresso and tea bar that fits your floor plan. Get a quote for your event.",
                      "https://milescafe.co/catering.html", "Catering"),
    "menu.html": ("Menu — Miles Café & Co.",
                  "Seasonal drinks, coffee, matcha and iced teas, refreshers, and retail bags.",
                  "https://milescafe.co/menu.html", "Menu"),
    "about.html": ("About — Miles Café & Co.",
                   "Who we are, how we pour, and why every cup is made on site.",
                   "https://milescafe.co/about.html", "About"),
}
NAV = [("Home", "index.html"), ("Catering", "catering.html"), ("Menu", "menu.html"), ("About", "about.html")]


def head(fname):
    title, desc, canon, _ = PAGES[fname]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="claude:search" content="A redesign preview of the Miles Café &amp; Co. website, a mobile coffee and matcha catering bar. Each page is a stack of bold colored statement sections with oversized serif headlines, a layered hills-and-sun illustration at the top, and gentle parallax as you scroll. It works like a small business marketing site with home, catering, menu and about pages.">
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Miles Café &amp; Co.">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="https://milescafe.co/assets/img/share.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#fffaf0">
<link rel="icon" href="assets/img/icon-32.png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/img/icon-180.png">
<link rel="preload" href="assets/fonts/Giaza-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def nav(active):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if n == active else ""}>{n}</a></li>' for n, h in NAV)
    return f"""<header class="nav">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Miles Café &amp; Co. home"><img src="assets/img/logo-wordmark.webp" alt="Miles café &amp; co." width="88" height="34"></a>
    <nav aria-label="Main"><ul id="main-nav">{items}</ul></nav>
    <a class="btn sm" href="catering.html#quote">Get a quote</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
  </div>
</header>
"""


FOOT = f"""<footer class="foot">
  <div class="wrap">
    <div class="grid">
      <div>
        <img src="assets/img/logo-lockup.webp" alt="Miles café &amp; co." width="96" height="96" loading="lazy">
        <p>A mobile barista experience in your space, on your terms.</p>
        <p><a href="mailto:{EMAIL}?subject=Catering%20inquiry">{EMAIL}</a></p>
      </div>
      <div>
        <h2>Pages</h2>
        <ul><li><a href="index.html">Home</a></li><li><a href="catering.html">Catering</a></li><li><a href="menu.html">Menu</a></li><li><a href="about.html">About us</a></li></ul>
      </div>
      <div>
        <h2>Catering</h2>
        <ul><li><a href="catering.html#quote">Get a quote</a></li><li><a href="catering.html#included">What's included</a></li><li><a href="catering.html#setups">Bar setups</a></li><li><a href="catering.html#faq">Questions</a></li></ul>
      </div>
      <div>
        <h2>Follow along</h2>
        <ul><li><a href="https://instagram.com/themilescoffeebar">Instagram</a></li><li><a href="https://tiktok.com/@milescafe.co">TikTok</a></li><li><a href="mailto:{EMAIL}">Email us</a></li></ul>
      </div>
    </div>
    <div class="base"><span>© 2026 Miles Café &amp; Co.</span><span>Poured on site, every time.</span></div>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
"""


def frame(src, alt, cls="r43", eager=False):
    lazy = "" if eager else ' loading="lazy"'
    return f'<div class="frame {cls}"><img src="assets/img/{src}" alt="{E(alt)}"{lazy} decoding="async"></div>'


def band(tone, inner, id_=None, extra=""):
    dark = tone in ("azure", "green")
    cls = f"band {tone}" + (" on-dark" if dark else "") + (f" {extra}" if extra else "")
    idattr = f' id="{id_}"' if id_ else ""
    return f'<section class="{cls}" data-tone="{tone}"{idattr}>\n<div class="wrap">\n{inner}\n</div>\n</section>\n'


def points(items):
    return '<div class="points">' + "".join(
        f'<div><span class="k">{E(k)}</span><h3>{E(t)}</h3><p>{E(b)}</p></div>' for k, t, b in items) + "</div>"


def reel(items, pre):
    """Rows that light up one at a time (see .reel in site.css and site.js)."""
    rows = "".join(
        f'<li{" class=\"on\"" if i == 0 else ""}><button type="button" id="{pre}-b{i}" aria-expanded="{"true" if i == 0 else "false"}" aria-controls="{pre}-d{i}">'
        f'<span class="t">{E(t)}</span><span class="k">{E(k)}</span></button>'
        f'<div class="d" id="{pre}-d{i}" role="region" aria-labelledby="{pre}-b{i}"><div><p>{E(b)}</p></div></div></li>'
        for i, (k, t, b) in enumerate(items))
    return f'<ul class="reel">{rows}</ul>\n<span class="reel-dot" aria-hidden="true"></span>'


def steps(items, n=None, timeline=False):
    n = n or len(items)
    cls = "steps timeline" if timeline else "steps"
    lis = ""
    for it in items:
        if timeline:
            y, t, b = it
            lis += f'<li data-year="{E(y)}"><h3>{E(t)}</h3><p>{E(b)}</p></li>'
        else:
            t, b = it
            lis += f"<li><h3>{E(t)}</h3><p>{E(b)}</p></li>"
    return f'<ol class="{cls}" style="--n:{n}">{lis}</ol>'


def quote_box(mail_href):
    return f"""<div class="quote">
  <div class="embed" data-quote-form="{QUOTE_FORM}"></div>
  <p class="fallback">Form not loading? <a href="{mail_href}">Email us instead</a> at {EMAIL}.</p>
</div>"""


HILLS = """<div class="land" aria-hidden="true">
  <div class="sun" data-speed="-0.32"></div>
  <svg class="l1" data-speed="0.26" viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#e35d1e" d="M0 118C220 38 430 62 640 152V300H0Z"/><path fill="#3f704b" d="M560 172C820 34 1120 18 1440 104V300H560Z"/></svg>
  <svg class="l2" data-speed="0.17" viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#ec8f4c" d="M0 150C300 60 560 206 860 122S1300 36 1440 92V300H0Z"/></svg>
  <svg class="l3" data-speed="0.09" viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#3394b0" d="M0 168C260 88 520 252 800 160S1260 70 1440 118V300H0Z"/></svg>
  <svg class="l4" viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#023f57" d="M0 122C360 22 700 204 1080 92S1380 58 1440 70V300H0Z"/></svg>
</div>"""


# ---------------------------------------------------------------- Home
def home():
    s = head("index.html") + nav("Home") + '<main id="main">\n'
    s += f"""<section class="hero" data-tone="cream">
  <div class="wrap copy">
    <h1 class="statement">We'll bring the café experience to you.</h1>
    <p class="lede">A mobile barista experience in your space, on your terms. Ten years behind the bar, packed into a footprint the size of a luxurious coffee cart.</p>
    <div class="actions"><a class="btn" href="catering.html#quote">Get a quote</a><a class="btn ghost" href="menu.html">See the menu</a></div>
  </div>
  {HILLS}
</section>
"""
    s += band("azure", f"""<h2 class="statement">We mastered this behind a counter.</h2>
<div class="split">
  {frame("old-cafe.webp", "Inside the original Miles café")}
  <div class="stack">
    <p class="lede"><b>Miles</b> started as a neighborhood café — the kind where you knew guest's orders before the door opened. Taking the bar mobile didn't change the job. It just means the regulars can be anywhere now: a warehouse, a rooftop, someone's backyard.</p>
    <p class="lede">Same hands, same standards, more zip codes.</p>
    <a class="btn ghost" href="about.html">Read the whole story</a>
  </div>
</div>""")
    corners = [
        ("Hospitality", "Hosts first, baristas second", "Eye contact, names remembered, the second cup offered before it's asked for. The drink lasts minutes, the experience is timeless."),
        ("The bar", "Fits your floor plan", "Two tables' worth of footprint, full espresso service. Discreet plumbing, and compact mobile power stations run the show."),
        ("Craft", "A decade of practice", "10+ years pulling shots, dialing grinders, whisking matcha. Nothing on our bar is something we're trying for the first time."),
    ]
    s += band("green", '<h2 class="statement long">Three things we don\'t cut corners on.</h2>\n' + reel(corners, "corners"), extra="corners")
    s += band("cream", '<h2 class="statement long">Three steps, one bar, zero guesswork.</h2>\n' + steps([
        ("Tell us the details", "Headcount, hours, and whatever the venue is going to be weird about. A few sentences is plenty to start."),
        ("We build the bar", "A menu and a setup shaped to your room. We have portable equipment to fit all needs. Power and water management included."),
        ("We show up early", "Set up, pour, break down, and leave the space cleaner than we found it. You don't hear from us until it's over."),
    ]))
    drinks = [
        ("drink-sesame.webp", "Seasonal", "Toasted sesame latte", "Toasted black sesame, lush, rich and balanced."),
        ("drink-shakerato.webp", "Coffee", "Brown sugar shakerato", "Shaken cold until it foams. The one that converts the tea drinkers."),
        ("drink-guava.webp", "Matcha & iced teas", "Iced guava matcha", "Tropical meets Asian inspiration for our seasonal tea kick."),
        ("drink-blood-orange.webp", "Refreshers", "Blood orange refresher", "For the guests who've had enough caffeine, do it with lemonade or coconut water."),
    ]
    cards = "".join(f'<article class="drink">{frame(i, n)}<span class="k">{E(k)}</span><h3>{E(n)}</h3><p>{E(b)}</p></article>' for i, k, n, b in drinks)
    s += band("teal", f"""<h2 class="statement mid">What people ask for twice.</h2>
<div class="drinks">{cards}</div>
<p style="margin-top:56px"><a class="btn" href="menu.html">See the full menu</a></p>""")
    s += band("honey", f"""<h2 class="statement mid">Every room prices differently.</h2>
<div class="split">
  <div class="stack">
    <p class="lede">Headcount, hours, customizations and how far we're driving move the number more than anything on the menu does. Answer a few questions and we'll send a real figure — not a range.</p>
    <ul class="facts"><li>Most events land between 2 and 4 hours of service.</li><li>Two baristas past 60 guests.</li><li>Signature drinks can be made on request.*</li></ul>
  </div>
  {quote_box(f"mailto:{EMAIL}?subject=Catering%20quote")}
</div>""", id_="pricing")
    s += band("orange", f"""<h2 class="statement mid">Let's put a bar in your room.</h2>
<div class="split flip">
  <div class="stack">
    <p class="lede">Send us the date and the headcount. We'll come back with a menu, a setup, and a number.</p>
    <div class="actions"><a class="btn" href="mailto:{EMAIL}?subject=Catering%20quote">Get a quote</a><a class="btn ghost" href="catering.html">How catering works</a></div>
  </div>
  {frame("cart.webp", "The Miles coffee cart set up indoors", "r11")}
</div>""")
    return s + "</main>\n" + FOOT


# ---------------------------------------------------------------- Catering
def catering():
    s = head("catering.html") + nav("Catering") + '<main id="main">\n'
    s += band("cream", f"""<h1 class="statement">A bar that fits your floor plan.</h1>
<div class="split flip">
  <div class="stack">
    <p class="lede">Weddings, offices, activations, launches, film sets, shoots, festivals, fairs, backyards. We roll in with the cart, set up out of the way, and pour real drinks for as long as you need us.</p>
    <div class="actions"><a class="btn" href="#quote">Get a quote</a><a class="btn ghost" href="menu.html">See the menu</a></div>
  </div>
  {frame("bar-in-action.webp", "The Miles bar serving guests at an outdoor market", "r11", eager=True)}
</div>""", extra="lead")
    s += band("azure", '<h2 class="statement mid">Everything but the room.</h2>\n' + reel([
        ("The bar", "Cart, machine, and everything on it", "Espresso setup, grinders, coolers, ice, cups, lids, napkins, sanitation and power. We arrive self-contained and haul it all back out."),
        ("The menu", "Built for your guest list", "Four to six drinks, chosen with you — one seasonal, something iced, a matcha, and a non-caffeinated option nobody feels stuck with."),
        ("The people", "Baristas who host", "One barista to 60 guests, two above that. They talk to your guests, not just to the machine."),
    ], "included"), id_="included", extra="corners")
    s += band("cream", '<h2 class="statement long">From first email to last cup.</h2>\n' + steps([
        ("Tell us the details", "Date, headcount, venue, whether you need custom branding and what the day actually looks like. If you don't know the numbers yet, guess — we'll adjust later."),
        ("We send a plan", "A drink list, a setup sketch, timing, and a flat number. One page, no add-on maze."),
        ("Never hurts to ask", "We offer broad range of customizations and partner with other services and vendors. We want to help you achieve a phenomenal event day. Not everything comes at a cost."),
        ("Final review", "After you confirm and review the final plan, we'll get a deposit and send you confirmation details."),
        ("Event day", "We arrive 90 minutes early, dial in, and pour. Breakdown takes 30. You won't be asked a single logistics question during your own event."),
    ], n=3))
    setups = [
        ("setup-indoor.webp", "The compact indoor cart seen from above", "Indoors and cozy", "6 ft of footprint, one barista, up to 60 guests. Rolls through a standard doorway and fits in a corner."),
        ("setup-outdoor.webp", "The extended outdoor bar at a market", "Outdoors and ready.", "Extended bar area, two baristas, two lines moving. For 75 to 250 guests, rain-or-shine."),
        ("setup-battery.webp", "The battery-powered bar setup outdoors", "Anywhere. Charged up.", "No power, no water, no problem. Battery and tanks on board — for fields, rooftops, and venues that say no to extension cords."),
    ]
    figs = "".join(f"<figure>{frame(i, a, 'r34')}<h3>{E(t)}</h3><p>{E(b)}</p></figure>" for i, a, t, b in setups)
    s += band("teal", f'<h2 class="statement mid">Three footprints. Same drinks.</h2>\n<div class="setups">{figs}</div>', id_="setups")
    s += band("orange", f"""<h2 class="statement mid">Six questions, one real number.</h2>
<div class="split">
  <div class="stack">
    <p class="lede">No ranges, no "starting at". Tell us the shape of the event and we'll price the actual thing — usually back within a day.</p>
    <ul class="facts"><li>Dates hold for 5 days once quoted.</li><li>Travel inside 40 miles is included.</li><li>Tastings are free if you book.</li></ul>
  </div>
  {quote_box(f"mailto:{EMAIL}?subject=Catering%20quote&amp;body=Date%3A%0AHeadcount%3A%0AVenue%3A%0AService%20hours%3A")}
</div>""", id_="quote")
    faq = [
        ("How much space do you need?", "Six feet against a wall for the bar cart. Add three feet behind us to work in."),
        ("Do you need power and water?", "Nice to have, not required. Two standard outlets on separate circuits is ideal; otherwise we run off battery and bring our own water. We bring enough ice for your event."),
        ("How far in advance should we book?", "3-4 weeks is comfortable. Weekends in spring and fall go earlier than that, and we do take last-minute if the calendar allows."),
        ("Can guests pay, or is it hosted?", "Either. Hosted is the norm for private events; for markets and open houses we can run a card reader and take orders directly."),
        ("Do you still have a café we can visit?", "Not a storefront — the bar goes where the people are now. Tastings happen at our prep space, and you'll find us at markets and pop-ups most months."),
    ]
    q = "".join(f"<details><summary>{E(a)}</summary><p>{E(b)}</p></details>" for a, b in faq)
    s += band("cream", f"""<div class="split">
  <h2 class="statement sticky">Asked often.</h2>
  <div class="faq">{q}</div>
</div>""", id_="faq")
    return s + "</main>\n" + FOOT


# ---------------------------------------------------------------- Menu
ITEMS = [
    ("seasonal", "Seasonal", "Dulce cloud latte", "Dulce de leche, espresso and your choice of milk under a caramel cold foam."),
    ("seasonal", "Seasonal", "Blood orange cortado", "Two ounces, a little citrus oil, gone in three sips."),
    ("seasonal", "Seasonal", "Toasted sesame latte", "Toasted sesame syrup, espresso and your choice of milk. Nutty, warm, a little savory."),
    ("coffee", "Coffee", "Espresso", "Whatever single origin is in the hopper that week, dialed on site."),
    ("coffee", "Coffee", "Americano", "Espresso and water, hot or iced. Simple and strong."),
    ("coffee", "Coffee", "Cortado", "Equal parts. The drink our baristas order on their own break."),
    ("coffee", "Coffee", "Latte", "Hot or iced, oat by default. Poured, not stirred."),
    ("coffee", "Coffee", "Cappuccino", "Eight ounces, rich foam, served in a cup you can hold with one hand."),
    ("coffee", "Coffee", "Brown sugar shakerato", "Shaken cold until it foams. The one that converts the tea drinkers."),
    ("coffee", "Coffee", "Cold brew", "Slow-steeped 18 hour concentrate. Equal part milk or water."),
    ("matcha", "Matcha & tea", "Iced ceremonial matcha", "Ceremonial grade because you deserve better."),
    ("matcha", "Matcha & tea", "Matcha latte", "Hot and cozy. Grassy and sweet in the right order."),
    ("matcha", "Matcha & tea", "Iced guava matcha", "Guava puree under a layer of matcha. Yes, it photographs well."),
    ("matcha", "Matcha & tea", "Iced citrus green tea", "Citrusy, refreshing, unsweetened unless you say otherwise."),
    ("matcha", "Matcha & tea", "Iced peach black tea", "Light, stonefruit, the quiet option on a loud menu."),
    ("matcha", "Matcha & tea", "Iced chai tea latte", "The best chai concentrate blend ever, poured over ice and milk."),
    ("refreshers", "Refresher", "Mango refresher", "Tart, refreshing lemonade or coconut water."),
    ("refreshers", "Refresher", "Cucumber mint soda", "Pressed cucumber, fresh mint, soda. The 4 p.m. drink."),
    ("refreshers", "Refresher", "Hibiscus lime", "Tart, deep red, no caffeine, kids drink it too."),
    ("refreshers", "Refresher", "Blueberry coco", "Blueberry puree with coconut and cashew milk. No caffeine."),
    ("refreshers", "Refresher", "Still dreamin'", "Orange juice, oat milk, lime and agave, shaken cold."),
    ("retail", "Retail", "Whole bean, 12 oz", "The espresso and filter we're pouring now, bagged the week it roasted."),
    ("retail", "Retail", "Syrup bottles", "The seasonal syrups, 8 oz, made the same way we make them for the bar."),
    ("retail", "Retail", "Ceremonial matcha tin", "The same tin we whisk from. 30 g."),
    ("retail", "Retail", "Miles mug", "Heavy, cream-glazed, holds eight ounces and a bit of nostalgia."),
]
# category colors carried over from the live menu's tab settings
CAT = {"all": ("Everything", "#f5f0e0", "#0a0a0a"), "seasonal": ("Seasonal drinks", "#e35d1e", "#0a0a0a"),
       "coffee": ("Coffee drinks", "#ec8f4c", "#0a0a0a"), "matcha": ("Matcha & iced teas", "#3f704b", "#fffaf0"),
       "refreshers": ("Refreshers", "#3394b0", "#0a0a0a"), "retail": ("Retail", "#023f57", "#fffaf0")}


def menu():
    s = head("menu.html") + nav("Menu") + '<main id="main">\n'
    s += band("cream", f"""<h1 class="statement">Every cup, poured on site.</h1>
<div class="split flip">
  <div class="stack">
    <p class="lede">This is the full range. For an event we'll narrow it to four to six drinks with you, so the line keeps moving and nothing sits.</p>
    <p class="note">Seasonal drinks rotate. Everything else is always on.</p>
  </div>
  {frame("finished-drink.webp", "A latte being finished at the bar", "r43", eager=True)}
</div>""", extra="lead")
    tabs = "".join(
        f'<button type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}" style="--tab:{c};--tab-ink:{ci}">{E(n)}</button>'
        for k, (n, c, ci) in CAT.items())
    rows = "".join(
        f'<li data-cat="{c}"><span class="n">{E(n)}</span><span class="t" style="--c:{CAT[c][1]};--ci:{CAT[c][2]}">{E(t)}</span><p>{E(d)}</p></li>'
        for c, t, n, d in ITEMS)
    s += f"""<section class="band card" data-tone="card" id="drinks">
<div class="wrap">
  <h2 class="statement mid">{len([i for i in ITEMS if i[0] != 'retail'])} drinks, one bar.</h2>
  <div class="tabs" role="group" aria-label="Filter the menu">{tabs}</div>
  <p class="note" id="menu-count" aria-live="polite" style="margin-bottom:16px">{len(ITEMS)} items shown</p>
  <ul class="menu-list">{rows}</ul>
</div>
</section>
"""
    s += band("green", points([
        ("Sourcing", "Single-origin or Reserve blends.", "One shot of espresso at a time, from roasters we've bought from for years. We'll tell you exactly what's in the hopper."),
        ("Milk & alternatives", "Oat, whole, almond, coconut.", "Oat is the house default because it behaves. Every drink on the list works dairy-free without becoming a worse drink."),
        ("Syrups", "Meticulously sourced or hand-made.", "No artificial nothing. We either use a quality maker or craft it ourselves with clean ingredients. Which is why the seasonal list is short."),
    ]))
    s += band("azure", f"""<h2 class="statement">Pick six for your event.</h2>
<div class="split flip">
  <div class="stack">
    <p class="lede">Send us the date and we'll build the short list around your guests — not around what's easiest for us.</p>
    <div class="actions"><a class="btn" href="catering.html#quote">Get a quote</a><a class="btn ghost" href="mailto:{EMAIL}?subject=Tasting%20request">Book a tasting</a></div>
  </div>
  {frame("menu-board.webp", "The Miles event menu board", "r34")}
</div>""")
    return s + "</main>\n" + FOOT


# ---------------------------------------------------------------- About
def about():
    s = head("about.html") + nav("About") + '<main id="main">\n'
    s += band("cream", """<h1 class="statement long">We started in the neighborhood, and kept the neighbors with us.</h1>
<p class="lede">Miles Café was born from <i><b>The Miles Coffee Bar</b></i>, a neighborhood café with warm vibes, and a regular crowd. The bar is mobile now — we come to the crowd.</p>""", extra="lead")
    s += '<div class="band-photo">' + frame("original-cafe-wide.webp", "The original Miles Coffee Bar", "wide", eager=True) + "</div>\n"
    s += band("azure", """<div class="split">
  <h2 class="statement sticky">Ten years, one true obsession.</h2>
  <div class="story">
    <p>The first decade happened behind a counter — as a barista, a manager, and then a partner; the person who made every detail was perfect before anyone else showed up. That's where the standards came from. Not from a book.</p>
    <p>A neighborhood café where the first scents to decorate the air were fresh grounds and bacon. Where the neighborhood held meetings, and where people came back not for the coffee but for the culture we had cultivated.</p>
    <p>The thing we kept hearing was: can you bring this to us? A wedding, an office, a Saturday market. So we built a bar that travels — the same espresso, the same syrups cooked by hand, the same greeting — and stopped waiting for people to walk past.</p>
    <p>A café taught us hospitality on a fixed floor plan. Going mobile returns the favor in your own space.</p>
  </div>
</div>""")
    s += band("cream", '<h2 class="statement long">Four turns worth mentioning.</h2>\n' + steps([
        ("2017", "First shift", "The first cortado was poured. It was the beginning of something legendary."),
        ("2020", "Losing and gaining", "Our founder passed, but his impact was too large. Business grew, the community connection grew."),
        ("2022", "Closing a chapter", "We couldn't have done anything without the community we served. We made a promise to come back."),
        ("Today", "Keeping a promise", "Back in service to everyone that supported and everyone who never got to experience us."),
    ], n=4, timeline=True) + '\n<div class="split" style="margin-top:clamp(56px,8vw,112px)">' +
        frame("cafe-days.webp", "A corner of the café in its café days", "r34") +
        frame("cart-today.webp", "The Miles cart today", "r11") + "</div>")
    s += band("orange", '<h2 class="statement mid">Three rules we don\'t bend.</h2>\n' + points([
        ("Hospitality", "Nobody waits without knowing why", "If the line is long, you hear it from us first. Being looked after is the product; the drink is the receipt."),
        ("Community", "We still work like a neighborhood shop", "We remember orders, we know our roasters by name, and we'd rather turn down a date than staff it thin."),
        ("Craft", "Made the slow way, on purpose", "Syrups cooked, matcha whisked, espresso dialed on site the morning of. It costs us time. It's the part you taste."),
    ]))
    team = [
        ("team-han.webp", "Han", "Owner, lead barista", "Ten-plus years doing hospitality right. Your lead point of contact before, during, and after.", "62% 70%"),
        ("team-lins.webp", "Lins", "R&D/barista", "Always leading culinary creativity. Always present at the bar.", "6% 50%"),
        ("team-guest.webp", "guest", "Barista", "We're looking for more baristas for our team, shoot us a msg.", "50% 100%"),
    ]
    figs = "".join(
        f'<figure><div class="frame"><img src="assets/img/{i}" alt="{E(n)}, {E(r)}" loading="lazy" decoding="async" style="object-position:{pos}"></div>'
        f'<h3>{E(n)}</h3><span class="role">{E(r)}</span><p>{E(b)}</p></figure>' for i, n, r, b, pos in team)
    s += band("cream", f'<h2 class="statement mid">The people who show up.</h2>\n<div class="team">{figs}</div>')
    s += band("green", f"""<h2 class="statement long">Come find us, or have us come to you.</h2>
<div class="stack">
  <p class="lede">Say hello at {EMAIL}, or watch where the cart turns up next.</p>
  <div class="actions"><a class="btn" href="catering.html#quote">Get a quote</a><a class="btn ghost" href="https://instagram.com/themilescoffeebar">Follow along</a></div>
</div>""")
    return s + "</main>\n" + FOOT


os.makedirs(OUT, exist_ok=True)
for name, fn in [("index.html", home), ("catering.html", catering), ("menu.html", menu), ("about.html", about)]:
    with open(os.path.join(OUT, name), "w") as f:
        f.write(fn())
    print("wrote", name)
