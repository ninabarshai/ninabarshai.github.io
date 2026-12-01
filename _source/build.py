#!/usr/bin/env python3
"""Builds Nina Barshai's portfolio site into ./site (static HTML for GitHub Pages)."""
import os, html

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
os.makedirs(OUT, exist_ok=True)

L = {
    "kyma": "https://www.kymarestaurants.com/",
    "auz": "https://www.auzaatar.com/",
    "wstc": "https://thewestsidetennisclub.com/",
    "rq": "https://www.rqpartners.com/",
    "enactus": "https://enactusmcgill.ssmu.ca/",
    "mwil": "https://ssmu.ca/clubs/networking-and-leadership-development-clubs/mcgill-women-in-leadership-students-association-mwil",
    "mcgill": "https://www.mcgill.ca/",
    "kew": "https://www.kewforest.org/",
    "kent": "https://www.kent-school.edu/",
    "bmc": "https://portal.bloombergforeducation.com/certificates/BTjj86rHHCtKMM7hyRCzCdkX",
    "li": "https://www.linkedin.com/in/ninabarshai",
}
EMAIL = "nina@barshai.com"

NAV = [("work-experience.html", "Work Experience"), ("leadership.html", "Leadership"),
       ("volunteering.html", "Volunteering"), ("education.html", "Education &amp; Skills"),
       ("contact.html", "Contact")]


def ext(url, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{url}" target="_blank" rel="noopener">{text}</a>'


def visit(url, label):
    return f'<p class="visit">{ext(url, label + " <span aria-hidden=true>↗</span>")}</p>'


def role(title, meta, bullets=(), url=None, label=None, tone="blush"):
    b = "".join(f"<li>{x}</li>" for x in bullets)
    return (f'<article class="card {tone}"><h3>{title}</h3><p class="meta">{meta}</p>'
            + (f"<ul>{b}</ul>" if b else "") + (visit(url, label) if url else "") + "</article>")


def soon(meta):
    return f'<article class="card soon"><h3>Coming soon</h3><p class="meta">{meta}</p></article>'


SKYLINE = """
<svg class="scene" viewBox="0 0 560 420" role="img" aria-label="Illustration of the New York and Montréal skylines under a setting sun">
  <defs>
    <pattern id="win" width="14" height="18" patternUnits="userSpaceOnUse"><rect x="4" y="4" width="6" height="8" rx="1" fill="#FFF1C9" opacity=".85"/></pattern>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FF8A6B"/><stop offset="1" stop-color="#FFC9A8"/></linearGradient>
    <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7FCFAE"/><stop offset="1" stop-color="#4FA987"/></linearGradient>
  </defs>
  <rect width="560" height="420" rx="28" fill="url(#sky)"/>
  <circle cx="300" cy="190" r="86" fill="#FFE08A"/>
  <circle cx="300" cy="190" r="86" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="10"/>
  <!-- Montréal: Mount Royal and its cross -->
  <path d="M250 330 C 330 220, 430 215, 560 300 L560 420 L250 420 Z" fill="url(#hill)"/>
  <path d="M300 330 C 360 270, 440 262, 560 320 L560 420 L300 420Z" fill="#3E9677" opacity=".55"/>
  <g transform="translate(418 214)" fill="#fff"><rect x="-3" y="0" width="6" height="44" rx="2"/><rect x="-14" y="10" width="28" height="6" rx="2"/></g>
  <!-- New York towers -->
  <g>
    <rect x="34" y="170" width="58" height="250" fill="#3D2C8D"/><rect x="34" y="170" width="58" height="250" fill="url(#win)"/>
    <rect x="34" y="170" width="10" height="250" fill="#2B1F66"/>
    <rect x="100" y="110" width="46" height="310" fill="#5240A8"/><rect x="100" y="110" width="46" height="310" fill="url(#win)"/>
    <polygon points="100,110 123,62 146,110" fill="#5240A8"/><rect x="121" y="30" width="4" height="36" fill="#5240A8"/>
    <rect x="100" y="110" width="8" height="310" fill="#3D2C8D"/>
    <rect x="154" y="200" width="70" height="220" fill="#2B1F66"/><rect x="154" y="200" width="70" height="220" fill="url(#win)"/>
    <rect x="232" y="250" width="48" height="170" fill="#6A57C4"/><rect x="232" y="250" width="48" height="170" fill="url(#win)"/>
  </g>
  <!-- Montréal low-rise -->
  <g>
    <rect x="300" y="300" width="64" height="120" fill="#FF6F59"/><rect x="300" y="300" width="64" height="120" fill="url(#win)"/>
    <rect x="372" y="282" width="52" height="138" fill="#E4553F"/><rect x="372" y="282" width="52" height="138" fill="url(#win)"/>
    <rect x="432" y="318" width="80" height="102" fill="#FF6F59"/><rect x="432" y="318" width="80" height="102" fill="url(#win)"/>
    <rect x="300" y="300" width="64" height="8" fill="#fff" opacity=".35"/>
  </g>
  <rect y="396" width="560" height="24" fill="#1E1B2E" opacity=".18"/>
  <g font-family="Manrope, sans-serif" font-size="15" font-weight="700" fill="#fff">
    <text x="156" y="188">NEW YORK</text><text x="440" y="200">MONTRÉAL</text>
  </g>
</svg>"""


def page(fname, title, body, hero_tone="plum", eyebrow="", h1="", lead="", hero_extra="", hero_art=""):
    nav = "".join(f'<a href="{h}"{" aria-current=page" if h == fname else ""}>{t}</a>' for h, t in NAV)
    hero_cls = "hero has-art" if hero_art else "hero"
    doc = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="Nina Barshai — McGill University student in Montréal and New York. Hospitality, events and business.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="top"><div class="wrap">
  <a class="brand" href="index.html">Nina Barshai</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
</div></header>
<main>
<section class="band {hero_tone} {hero_cls}"><div class="wrap">
  <div class="hero-text">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    {f'<p class="lead">{lead}</p>' if lead else ''}
    {hero_extra}
  </div>
  {hero_art}
</div></section>
{body}
</main>
<footer class="foot"><div class="wrap">
  <p>© 2026 Nina Barshai</p>
  <p><a href="mailto:{EMAIL}">{EMAIL}</a> · {ext(L['li'], 'LinkedIn')}</p>
</div></footer>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def band(tone, inner):
    return f'<section class="band {tone}"><div class="wrap">{inner}</div></section>'


def grid(*cards, cols=3):
    return f'<div class="grid g{cols}">' + "".join(cards) + "</div>"


# ---------- Home ----------
home = (
    band("cream", """
      <div class="split">
        <div><p class="eyebrow">About me</p><h2>Hi, I’m Nina.</h2></div>
        <div>
          <p class="big">I was born and raised in Queens, New York, and I’m now a first-year student at McGill University in Montréal. I’ve spent the last several years working in New York hospitality, and I’m drawn to anything that brings people together: restaurants, events, startups and community work.</p>
          <p>Outside of class and work, I love to travel, and I do a lot of work with nonprofits and volunteering. Sustainability is an important part of my life, and I hope to start a business of my own one day.</p>
        </div>
      </div>""")
    + band("lav", f"""
      <p class="eyebrow">Current studies</p>
      <h2>{ext(L['mcgill'], 'McGill University')}, Faculty of Arts</h2>
      <p class="sub">B.A., first year (U0) · Intended major in Psychology, intended minor in Management · 2026–2030</p>
      {grid(
        '<article class="card white"><h3>Coursework</h3><ul><li><strong>Fall 2026:</strong> entrepreneurship (BUSA 303, The Entrepreneurial Mindset), international business, anthropology, religious studies and English literature</li><li><strong>Winter 2027:</strong> psychology, sociology, public policy and industrial relations</li></ul></article>',
        '<article class="card white"><h3>Course projects</h3><ul><li><strong>Mccup:</strong> marketing team for our BUSA 303 class venture</li><li><strong>Oura Ring in India:</strong> market-entry analysis; I wrote the product and service section</li><li><strong>Cyprus:</strong> PESTEL and business-climate analysis</li></ul></article>',
        f'<article class="card white"><h3>On campus</h3><ul><li>{ext(L["enactus"], "Enactus McGill")}, Director of the Marketing Team</li><li>{ext(L["mwil"], "McGill Women in Leadership")}</li><li>International Business Club</li><li>Claude Builder Club</li></ul></article>')}""")
    + band("white", f"""
      <p class="eyebrow">Interests</p><h2>What I care about</h2>
      {grid(
        '<article class="card blush"><h3>Hospitality &amp; events</h3><p>Creating great guest experiences, from busy dining rooms to private events and nightlife.</p></article>',
        '<article class="card sun"><h3>Startups &amp; consulting</h3><p>Ventures, entrepreneurship and business strategy, and one day a business of my own.</p></article>',
        '<article class="card mint"><h3>Travel</h3><p>Seeing new places, meeting new people and learning how other cultures live and host.</p></article>',
        '<article class="card lav"><h3>Nonprofits &amp; volunteering</h3><p>I do a lot of work with nonprofits and volunteering, in school and in my community.</p></article>',
        '<article class="card mint"><h3>Sustainability</h3><p>An important part of my life and of how I think about building things.</p></article>',
        '<article class="card blush"><h3>Marketing &amp; storytelling</h3><p>Social media, content and campaigns that bring communities together.</p></article>')}""")
    + band("coral", '<h2>Explore my portfolio</h2><div class="btns">' + "".join(
        f'<a class="btn light" href="{h}">{t}</a>' for h, t in NAV) + "</div>")
)
page("index.html", "Nina Barshai", home, "plum", "McGill University · Montréal &amp; New York", "Nina Barshai",
     "Hospitality, events &amp; business. Born and raised in Queens, New York, and now studying at McGill University in Montréal.",
     '<div class="btns"><a class="btn coral" href="work-experience.html">Work experience</a><a class="btn ghost" href="contact.html">Get in touch</a></div>',
     SKYLINE)

# ---------- Work experience ----------
work = band("white", "<h2>Hospitality</h2>" + '<div class="stack">' + "".join([
    role("Kyma Restaurants — Maître d’ &amp; Hospitality Specialist", "New York, NY · June 2026 – August 2026", [
        "Promoted from host to maître d’ within one summer at an upscale Greek restaurant in Hudson Yards, leading a team of hosts during peak service",
        "Managed guest arrivals, reservations on SevenRooms and phone lines for a high-volume dining room",
        "Coordinated large corporate lunches and prix fixe dinners, working directly with clients to tailor each experience",
        "Supported nightlife operations after 10:30 pm, including DJ setup and lighting, and opened and closed the restaurant three times a week"],
        L["kyma"], "kymarestaurants.com", "blush"),
    role("Au Za’atar — Hostess", "New York, NY · December 2025 – August 2026", [
        "Managed reservations and wait times on Resy across indoor and outdoor dining areas",
        "Helped host private parties and multi-room buyouts, and led event decorating and setup",
        "Monitored Yelp and Google reviews daily and shared guest feedback in post-shift debriefs with management",
        "Closed the restaurant independently once a week, and waited tables when the floor was understaffed"],
        L["auz"], "auzaatar.com", "sun"),
    role("The West Side Tennis Club — Camp Counselor &amp; Pro Shop Associate", "Forest Hills, NY · Summers, June 2022 – August 2025", [
        "Led daily activities for children ages 4–14, five days a week",
        "Worked Friday pro shop shifts handling member retail sales, court bookings and court management"],
        L["wstc"], "thewestsidetennisclub.com", "mint"),
]) + "</div><h2>Business &amp; operations</h2>" + '<div class="stack">' + role(
    "RQ Partners, Inc. — Office Support Assistant", "Forest Hills, NY · January 2022 – September 2024", [
        "Managed four concurrent client projects, coordinating deliverables across internal teams and outside stakeholders to meet deadlines",
        "Led workspace transition logistics for a major financial services client, improving operational efficiency",
        "Tracked and resolved about 12 tickets per week on an internal software platform and helped shape its design",
        "Maintained financial records and budget documentation in QuickBooks across multiple active projects"],
    L["rq"], "rqpartners.com", "lav") + soon("New role · Location · Dates") + "</div>")
page("work-experience.html", "Work Experience · Nina Barshai", work, "plum", "Work experience", "Work experience",
     "Hospitality and operations roles in New York City, most recently as a maître d’ in Hudson Yards.")

# ---------- Leadership ----------
lead = band("white", "<h2>McGill University</h2>" + '<div class="stack">' + role(
    "Enactus McGill — Director, Marketing Team", "Montréal, QC · November 2026 – present",
    ["Lead social media, email campaigns and campus outreach for club events and recruitment"],
    L["enactus"], "Enactus McGill", "lav") + "</div><h2>Campus involvement</h2>" + grid(
    role("McGill Women in Leadership", "Member", (), L["mwil"], "MWIL on SSMU", "blush"),
    role("International Business Club", "Member", tone="sun"),
    role("Claude Builder Club", "Member", tone="mint")) + grid(
    soon("New leadership role · Organization · Dates"), soon("New leadership role · Organization · Dates"), cols=2))
page("leadership.html", "Leadership · Nina Barshai", lead, "coral", "Leadership", "Leadership",
     "Leading teams, building communities and telling stories at McGill and beyond.")

# ---------- Volunteering ----------
vol = band("white", grid(
    role("Enactus McGill", "Montréal, QC · 2026 – present", [
        "Director of the Marketing Team at Enactus, a student organization that uses entrepreneurial action to create social impact in the Montréal community",
        "Lead social media, email campaigns and campus outreach"], L["enactus"], "Enactus McGill", "lav"),
    soon("Organization · Role · Dates"), soon("Organization · Role · Dates"), soon("Organization · Role · Dates"), cols=2)) + band(
    "coral", '<h2>Let’s work together</h2><p class="big">Reach out if you’re working on a nonprofit or community project in Montréal or New York.</p><div class="btns"><a class="btn light" href="contact.html">Get in touch</a></div>')
page("volunteering.html", "Volunteering · Nina Barshai", vol, "mint", "Volunteering &amp; nonprofits", "Volunteering",
     "I do a lot of work with nonprofits and volunteering, and I’m always looking for new ways to give back in Montréal and New York.")

# ---------- Education ----------
edu = band("white", "<h2>Education</h2>" + '<div class="stack">'
           + role(ext(L["mcgill"], "McGill University") + ", Faculty of Arts", "Montréal, QC · 2026–2030",
                  ["B.A., first year (U0). Intended major in Psychology, intended minor in Management."], tone="lav")
           + role(ext(L["kew"], "The Kew-Forest School"), "Forest Hills, NY · Graduated 2026", tone="sun")
           + role(ext(L["kent"], "Kent School"), "Kent, CT · 2022–2025 · High Honor Roll", tone="blush") + "</div>") + band(
    "sun", """<div class="split"><div><h2>Skills</h2><ul>
      <li><strong>Hospitality:</strong> guest relations, front-of-house leadership, reservations, event coordination, private dining, nightlife operations</li>
      <li><strong>Systems:</strong> Resy, SevenRooms, Microsoft Office, QuickBooks, Canva</li>
      <li><strong>Marketing:</strong> social media strategy and content (Instagram, TikTok), email campaigns, campus outreach</li></ul></div>
      <div><h2>Certifications</h2><article class="card white cert"><h3>Bloomberg Market Concepts</h3><p class="meta">Bloomberg for Education · 2025</p>"""
    + f'<p><a class="btn plum" href="{L["bmc"]}" target="_blank" rel="noopener">View certificate</a></p></article></div></div>')
page("education.html", "Education & Skills · Nina Barshai", edu, "mint", "Education &amp; skills", "Education &amp; skills")

# ---------- Contact ----------
con = band("cream", grid(
    f'<article class="card blush"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></article>',
    f'<article class="card lav"><h3>LinkedIn</h3><p>{ext(L["li"], "linkedin.com/in/ninabarshai")}</p></article>',
    '<article class="card mint"><h3>Based in</h3><p>Montréal, QC &amp; New York, NY</p></article>'))
page("contact.html", "Contact · Nina Barshai", con, "plum", "Contact", "Let’s connect",
     "I’m always happy to talk about hospitality and event roles in Montréal or New York, startups, consulting and nonprofit work.",
     f'<div class="btns"><a class="btn coral" href="mailto:{EMAIL}">Email me</a>{ext(L["li"], "Connect on LinkedIn", "btn ghost")}</div>')

print("built", sorted(os.listdir(OUT)))
