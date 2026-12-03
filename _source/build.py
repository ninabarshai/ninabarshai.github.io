#!/usr/bin/env python3
"""Builds Nina Barshai's portfolio site into ./site (static HTML for GitHub Pages)."""
import os, html, time
VER = time.strftime("%Y%m%d%H%M")  # cache-buster so visitors always get the latest CSS/JS

# Pages are written straight to the repo root, which is what GitHub Pages serves.
OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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

CAT = "https://coursecatalogue.mcgill.ca/search/?P="
# (code, full title, term, what I did / connection)
COURSES = [
    ("BUSA 303", "The Entrepreneurial Mindset", "Fall 2026",
     "Building <strong>Mccup</strong>, our class venture. I’m on the marketing team, running campus postering and outreach in first-year residences. Guest speakers included founders like Jake Karls of Midday Squares."),
    ("BUSA 356", "Management in Global Context", "Fall 2026",
     "International business. I wrote a PESTEL analysis and a business-climate report on <strong>Cyprus</strong>, and the product and service section of a team market-entry analysis of the <strong>Oura Ring in India</strong>."),
    ("ANTH 202", "Socio-Cultural Anthropology", "Fall 2026", "How cultures, communities and everyday social life shape the way people live."),
    ("RELG 203", "Bible and Western Culture", "Fall 2026", "The Bible’s influence on Western literature, art and ideas."),
    ("ENGL 202", "Departmental Survey of English Literature 1", "Fall 2026", "A survey of English literature and close reading."),
    ("PSYC 215", "Social Psychology", "Winter 2027", "Attitudes, relationships, communication and social influence, part of my intended Psychology major."),
    ("SOCI 245", "The Sociology of Emotions", "Winter 2027", "How emotions are shaped by society and culture."),
    ("PPOL 198", "Introduction to Canadian Public Policy", "Winter 2027", "How public policy is made in Canada."),
    ("INDR 294", "Introduction to Labour-Management Relations", "Winter 2027", "Unions, labour law, collective bargaining and the workplace, useful context for leading teams in hospitality."),
]


def course_link(code, text=None):
    return ext(CAT + code.replace(" ", "%20"), text or code)


def course_card(code, title, term, what, tone):
    return (f'<article class="card {tone} course" data-tag="{term.split()[0].lower()}">'
            f'<p class="code">{course_link(code, code + " <span aria-hidden=true>↗</span>")}</p>'
            f'<h3>{title}</h3><p class="meta">{term} · McGill University</p><p>{what}</p></article>')

NAV = [("work-experience.html", "Work Experience"), ("leadership.html", "Leadership"),
       ("volunteering.html", "Volunteering"), ("education.html", "Education &amp; Skills"),
       ("contact.html", "Contact")]


def ext(url, text, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{url}" target="_blank" rel="noopener">{text}</a>'


def visit(url, label):
    return f'<p class="visit">{ext(url, label + " <span aria-hidden=true>↗</span>")}</p>'


CAMERA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 8h3l2-3h6l2 3h3v11H4z" fill="none" '
          'stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><circle cx="12" cy="13" r="3.5" '
          'fill="none" stroke="currentColor" stroke-width="1.6"/></svg>')


def photo(name, caption, tag="", cls=""):
    """A photo slot. Shows photos/<name> if it exists; otherwise a 'photo coming soon' frame.
    To fill a slot, upload a file with exactly this name into the photos/ folder."""
    t = f' data-tag="{tag}"' if tag else ""
    return (f'<figure class="ph {cls}"{t}><button type="button" class="ph-open" aria-label="Open photo: {caption}">'
            f'<img src="photos/{name}" alt="{caption}" loading="lazy" '
            f'onerror="this.closest(\'.ph\').classList.add(\'empty\')">'
            f'<span class="ph-empty">{CAMERA}<span>Photo coming soon</span></span></button>'
            f'<figcaption>{caption}</figcaption></figure>')


def strip(*photos):
    return '<div class="ph-strip" data-gallery>' + "".join(photos) + "</div>"


def role(title, meta, bullets=(), url=None, label=None, tone="blush", photos=(), tag=""):
    b = "".join(f"<li>{x}</li>" for x in bullets)
    t = f' data-tag="{tag}"' if tag else ""
    return (f'<article class="card {tone} reveal"{t}><h3>{title}</h3><p class="meta">{meta}</p>'
            + (f"<ul>{b}</ul>" if b else "") + (visit(url, label) if url else "")
            + (strip(*photos) if photos else "") + "</article>")


def chips(*labels):
    return ('<div class="chips" role="group" aria-label="Filter">' + "".join(
        f'<button type="button" class="chip" data-filter="{v}" aria-pressed="{str(i == 0).lower()}">{t}</button>'
        for i, (v, t) in enumerate(labels)) + "</div>")


def soon(meta):
    return f'<article class="card soon"><h3>Coming soon</h3><p class="meta">{meta}</p></article>'


SKYLINE = """
<svg class="scene" viewBox="0 0 560 420" role="img" aria-label="Illustration of the New York and Montréal skylines under an evening sky">
  <defs>
    <pattern id="win" width="14" height="18" patternUnits="userSpaceOnUse"><rect x="4" y="4" width="6" height="8" rx="1" fill="#FFF1C9" opacity=".85"/></pattern>
    <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2A3756"/><stop offset="1" stop-color="#3A4A70"/></linearGradient>
    <linearGradient id="hill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#56688F"/><stop offset="1" stop-color="#46577D"/></linearGradient>
  </defs>
  <rect width="560" height="420" rx="16" fill="url(#sky)"/>
  <circle cx="300" cy="190" r="86" fill="#D9C29A"/>
  <circle cx="300" cy="190" r="86" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="10"/>
  <!-- Montréal: Mount Royal -->
  <path d="M250 330 C 330 220, 430 215, 560 300 L560 420 L250 420 Z" fill="url(#hill)"/>
  <path d="M300 330 C 360 270, 440 262, 560 320 L560 420 L300 420Z" fill="#3A4A6E" opacity=".55"/>
  <!-- New York towers -->
  <g>
    <rect x="34" y="170" width="58" height="250" fill="#141D36"/><rect x="34" y="170" width="58" height="250" fill="url(#win)"/>
    <rect x="34" y="170" width="10" height="250" fill="#0F1629"/>
    <rect x="100" y="110" width="46" height="310" fill="#1A2440"/><rect x="100" y="110" width="46" height="310" fill="url(#win)"/>
    <polygon points="100,110 123,62 146,110" fill="#1A2440"/><rect x="121" y="30" width="4" height="36" fill="#1A2440"/>
    <rect x="100" y="110" width="8" height="310" fill="#141D36"/>
    <rect x="154" y="200" width="70" height="220" fill="#0F1629"/><rect x="154" y="200" width="70" height="220" fill="url(#win)"/>
    <rect x="232" y="250" width="48" height="170" fill="#24305A"/><rect x="232" y="250" width="48" height="170" fill="url(#win)"/>
  </g>
  <!-- Montréal low-rise -->
  <g>
    <rect x="300" y="300" width="64" height="120" fill="#2F3E66"/><rect x="300" y="300" width="64" height="120" fill="url(#win)"/>
    <rect x="372" y="282" width="52" height="138" fill="#283660"/><rect x="372" y="282" width="52" height="138" fill="url(#win)"/>
    <rect x="432" y="318" width="80" height="102" fill="#2F3E66"/><rect x="432" y="318" width="80" height="102" fill="url(#win)"/>
    <rect x="300" y="300" width="64" height="8" fill="#fff" opacity=".35"/>
  </g>
  <rect y="396" width="560" height="24" fill="#1E1B2E" opacity=".18"/>
  <g font-family="Manrope, sans-serif" font-size="15" font-weight="700" fill="#fff">
    <text x="156" y="188">NEW YORK</text><text x="440" y="200">MONTRÉAL</text>
  </g>
</svg>"""


def page(fname, title, body, hero_tone="plum", eyebrow="", h1="", lead="", hero_extra="", hero_art="", photo_hero=False):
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
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&family=Manrope:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css?v={VER}">
<script>try{{var t=localStorage.getItem("theme");if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<script src="script.js?v={VER}" defer></script>
</head>
<body id="top">
<header class="top"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Nina Barshai, home">Nina Barshai</a>
  <nav class="nav" aria-label="Main">{nav}</nav>
  <button type="button" class="theme-toggle" aria-label="Switch between light and dark mode" title="Light / dark mode">
    <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="currentColor"/></svg>
  </button>
</div></header>
<main>
{PHOTO_HERO if photo_hero else f'''<section class="band plum {hero_cls}"><div class="wrap">
  <div class="hero-text">
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    {f'<p class="lead">{lead}</p>' if lead else ''}
    {hero_extra}
  </div>
  {hero_art}
</div></section>'''}
{body}
</main>
<footer class="foot">
  <a class="to-top" href="#top" aria-label="Back to top"><svg viewBox="0 0 24 12" aria-hidden="true"><path d="M2 11 12 2l10 9" fill="none" stroke="currentColor" stroke-width="1.5"/></svg><span>Top</span></a>
  <div class="social">
    <a href="{L['li']}" target="_blank" rel="noopener" aria-label="LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M5 8.5h3V19H5zM6.5 4a1.75 1.75 0 1 1 0 3.5 1.75 1.75 0 0 1 0-3.5zM10 8.5h2.9v1.45h.04c.4-.76 1.39-1.56 2.86-1.56 3.06 0 3.6 2 3.6 4.62V19h-3v-5.1c0-1.22-.02-2.78-1.7-2.78-1.7 0-1.95 1.32-1.95 2.69V19H10z"/></svg></a>
    <a href="mailto:{EMAIL}" aria-label="Email"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="1.6" d="M4 6h16v12H4z M4 7l8 6 8-6"/></svg></a>
  </div>
  <p>© 2026 Nina Barshai</p>
</footer>
<dialog class="lightbox" aria-label="Photo viewer">
  <figure><img alt=""><figcaption></figcaption></figure>
  <button type="button" class="lb-btn lb-prev" aria-label="Previous photo">‹</button>
  <button type="button" class="lb-btn lb-next" aria-label="Next photo">›</button>
  <button type="button" class="lb-btn lb-close" aria-label="Close">×</button>
</dialog>
</body>
</html>
"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


PHOTO_HERO = """<section class="photo-hero" aria-label="Welcome">
  <img src="photos/hero-forest-hills.jpg" srcset="photos/hero-forest-hills-sm.jpg 1200w, photos/hero-forest-hills.jpg 2400w" sizes="100vw"
       alt="Forest Hills Station in Queens, New York, at dusk" fetchpriority="high">
  <div class="photo-hero-text">
    <h1>Welcome</h1>
    <p>Hospitality, events and business,<br>from Queens to Montréal.</p>
    <div class="btns"><a class="btn light" href="work-experience.html">Work experience</a><a class="btn ghost" href="contact.html">Get in touch</a></div>
  </div>
  <p class="photo-credit">Forest Hills, Queens</p>
</section>"""


def band(tone, inner):
    return f'<section class="band {tone}"><div class="wrap">{inner}</div></section>'


def grid(*cards, cols=3):
    return f'<div class="grid g{cols}">' + "".join(cards) + "</div>"


# ---------- Home ----------
home = (
    band("white", """
      <p class="eyebrow">About me</p>
      <div class="about">
        <div data-gallery>""" + photo("nina.jpg", "Nina Barshai", cls="portrait") + """</div>
        <div>
          <p class="big">I come from a big, close-knit family with Greek and Belarusian roots. My parents immigrated to New York, and I’ve lived in Queens my entire life. Family has always been at the centre of everything I do, and growing up between cultures (I understand some Greek and Russian) taught me to feel at home with all kinds of people.</p>
          <p>I went to boarding school at Kent School in Connecticut, which taught me an immense amount of independence. Now I’m studying internationally at McGill University in Montréal, where I’m seeing an entirely new world and a new economy, and I’m completely loving my university experience so far.</p>
          <p>Alongside school, I’ve spent the last several years working in New York hospitality, from hosting to leading a team as a maître d’. I love to travel, I do a lot of nonprofit and volunteer work, and sustainability is an important part of my life.</p>
          <p>I’m very open about where my career will take me. I’m interested in:</p>
          <ul class="tags"><li>Consulting</li><li>Event planning</li><li>Hotels &amp; restaurants</li><li>Hospitality</li><li>Project management</li><li>Teaching</li><li>And much more</li></ul>
          <p style="margin-top:1em">What I love most is gaining real-world experience outside my studies: hands-on work, making change happen, and shadowing people who are great at what they do.</p>
        </div>
      </div></div>""")
    + band("lav", f"""
      <p class="eyebrow">Current studies</p>
      <h2>{ext(L['mcgill'], 'McGill University')}, Faculty of Arts</h2>
      <p class="sub">B.A., first year (U0) · Intended major in Psychology, intended minor in Management · 2026–2030</p>
      {grid(
        '<article class="card white"><h3>Coursework</h3>' + "".join(
            f'<p class="term">{t}</p><ul class="courses">' + "".join(
                f"<li>{course_link(c)} {n}</li>" for c, n, tt, _ in COURSES if tt == t) + "</ul>"
            for t in ("Fall 2026", "Winter 2027")) + '<p class="visit"><a href="education.html#coursework">What I’m doing in each course →</a></p></article>',
        f'<article class="card white"><h3>Course projects</h3><ul><li><strong>Mccup</strong> ({course_link("BUSA 303")}): marketing team for our class venture</li><li><strong>Oura Ring in India</strong> ({course_link("BUSA 356")}): market-entry analysis; I wrote the product and service section</li><li><strong>Cyprus</strong> ({course_link("BUSA 356")}): PESTEL and business-climate analysis</li></ul></article>',
        f'<article class="card white"><h3>On campus</h3><ul><li>{ext(L["enactus"], "Enactus McGill")}, Director of the Marketing Team</li><li>{ext(L["mwil"], "McGill Women in Leadership")}</li><li>International Business Club</li><li>Girls Who Code McGill</li><li>Claude Builder Club</li></ul></article>')}""")
    + band("cream", f"""
      <p class="eyebrow">Snapshots</p><h2>Moments along the way</h2>
      <p class="sub">A few pictures from work, campus, travel and the causes I care about. Click any photo to see it bigger.</p>
      {chips(("all", "All"), ("work", "Hospitality &amp; work"), ("campus", "McGill"), ("travel", "Travel"), ("give", "Volunteering"))}
      <div class="gallery" data-gallery data-filterable>
        {photo("gallery-1.jpg", "Hospitality in New York", "work")}
        {photo("gallery-2.jpg", "Life at McGill", "campus")}
        {photo("gallery-3.jpg", "On the road", "travel")}
        {photo("gallery-4.jpg", "Giving back", "give")}
        {photo("gallery-5.jpg", "Events and nights out", "work")}
        {photo("gallery-6.jpg", "Montréal", "campus")}
        {photo("gallery-7.jpg", "Somewhere new", "travel")}
        {photo("gallery-8.jpg", "Community work", "give")}
      </div>""")
    + band("white", f"""
      <p class="eyebrow">Interests</p><h2>What I care about</h2>
      {grid(
        '<article class="card blush"><h3>Hospitality &amp; events</h3><p>Creating great guest experiences, from busy dining rooms to private events and nightlife.</p></article>',
        '<article class="card sun"><h3>Startups &amp; consulting</h3><p>Ventures, entrepreneurship and business strategy. I’m part of Enactus and hope to get more involved with McGill’s startup community.</p></article>',
        '<article class="card mint"><h3>Travel</h3><p>Seeing new places, meeting new people and learning how other cultures live and host.</p></article>',
        '<article class="card lav"><h3>Nonprofits &amp; volunteering</h3><p>I do a lot of work with nonprofits and volunteering, in school and in my community.</p></article>',
        '<article class="card mint"><h3>Sustainability</h3><p>An important part of my life and of how I think about building things.</p></article>',
        '<article class="card blush"><h3>Marketing &amp; storytelling</h3><p>Social media, content and campaigns that bring communities together.</p></article>')}""")
    + band("cream", '<h2>Explore my portfolio</h2><div class="btns">' + "".join(
        f'<a class="btn plum" href="{h}">{t}</a>' for h, t in NAV) + "</div>")
)
page("index.html", "Nina Barshai", home, "plum", "McGill University · Montréal &amp; New York", "Nina Barshai",
     "Hospitality, events &amp; business. Born and raised in Queens, New York, and now studying at McGill University in Montréal.",
     '<div class="btns"><a class="btn coral" href="work-experience.html">Work experience</a><a class="btn ghost" href="contact.html">Get in touch</a></div>',
     photo_hero=True)

# ---------- Work experience ----------
STATS = band("lav", '<div class="stats">' + "".join(
    f'<div class="stat reveal"><span class="num" data-count="{n}">{n}</span><span class="lbl">{t}</span></div>' for n, t in [
        ("2", "New York restaurants"), ("1", "summer to go from host to maître d’"),
        ("3", "summers at the West Side Tennis Club"), ("4", "client projects managed at once")]) + "</div>")
work = STATS + band("white", chips(("all", "All roles"), ("hosp", "Hospitality"), ("biz", "Business &amp; operations"))
    + '<div class="stack" data-filterable>' + "".join([
    role("Kyma Restaurants — Maître d’ &amp; Hospitality Specialist", "New York, NY · June 2026 – August 2026", [
        "Promoted from host to maître d’ within one summer at an upscale Greek restaurant in Hudson Yards, leading a team of hosts during peak service",
        "Managed guest arrivals, reservations on SevenRooms and phone lines for a high-volume dining room",
        "Coordinated large corporate lunches and prix fixe dinners, working directly with clients to tailor each experience",
        "Supported nightlife operations after 10:30 pm, including DJ setup and lighting, and opened and closed the restaurant three times a week"],
        L["kyma"], "kymarestaurants.com", "blush", tag="hosp",
        photos=(photo("kyma-1.jpg", "Kyma"), photo("kyma-2.jpg", "Kyma"))),
    role("Au Za’atar — Hostess", "New York, NY · December 2025 – August 2026", [
        "Managed reservations and wait times on Resy across indoor and outdoor dining areas",
        "Helped host private parties and multi-room buyouts, and led event decorating and setup",
        "Monitored Yelp and Google reviews daily and shared guest feedback in post-shift debriefs with management",
        "Closed the restaurant independently once a week, and waited tables when the floor was understaffed"],
        L["auz"], "auzaatar.com", "sun", tag="hosp",
        photos=(photo("auzaatar-1.jpg", "Au Za’atar"), photo("auzaatar-2.jpg", "Au Za’atar event setup"))),
    role("The West Side Tennis Club — Camp Counselor &amp; Pro Shop Associate", "Forest Hills, NY · Summers, June 2022 – August 2025", [
        "Led daily activities for children ages 4–14, five days a week",
        "Worked Friday pro shop shifts handling member retail sales, court bookings and court management"],
        L["wstc"], "thewestsidetennisclub.com", "mint", tag="hosp",
        photos=(photo("wstc-1.jpg", "The West Side Tennis Club"),)),
    role("RQ Partners, Inc. — Office Support Assistant", "Forest Hills, NY · January 2022 – September 2024", [
        "Managed four concurrent client projects, coordinating deliverables across internal teams and outside stakeholders to meet deadlines",
        "Led workspace transition logistics for a major financial services client, improving operational efficiency",
        "Tracked and resolved about 12 tickets per week on an internal software platform and helped shape its design",
        "Maintained financial records and budget documentation in QuickBooks across multiple active projects"],
        L["rq"], "rqpartners.com", "lav", tag="biz"),
]) + "</div>")
page("work-experience.html", "Work Experience · Nina Barshai", work, "plum", "Work experience", "Work experience",
     "Hospitality and operations roles in New York City, most recently as a maître d’ in Hudson Yards.")

# ---------- Leadership ----------
lead = band("white", "<h2>McGill University</h2>" + '<div class="stack">' + role(
    "Enactus McGill — Director, Marketing Team", "Montréal, QC · November 2026 – present",
    ["Lead social media, email campaigns and campus outreach for club events and recruitment"],
    L["enactus"], "Enactus McGill", "lav", photos=(photo("enactus-1.jpg", "Enactus McGill"), photo("enactus-2.jpg", "Enactus McGill"))) + "</div><h2>Campus involvement</h2>" + grid(
    role("McGill Women in Leadership", "Member", (), L["mwil"], "MWIL on SSMU", "blush"),
    role("International Business Club", "Member", tone="sun"),
    role("Girls Who Code McGill", "Member", tone="lav"),
    role("Claude Builder Club", "Member", tone="mint"), cols=2)
    + "<h2>High school</h2>" + '<div class="stack">'
    + role("DECA — Co-founder", "High school · Sophomore year – senior year", [
        "Co-founded my high school’s first DECA chapter (business and marketing competitions) in a school of about 520 students",
        "Grew the chapter to about 80 active members by senior year; it is still running today"], tone="sun",
        photos=(photo("deca-1.jpg", "DECA"),))
    + role(ext(L["kent"], "Kent School") + " — Social Media Marketing Team Lead", "Kent, CT · 2022–2025", [
        "Ran the school’s Instagram and TikTok, producing interviews, day-in-the-life videos, room tours, and event and sports coverage",
        "Tied fundraising to social media through donation links and event promotion"], tone="blush",
        photos=(photo("kent-1.jpg", "Kent School"),))
    + role(ext(L["kew"], "The Kew-Forest School") + " — Yearbook Team Lead", "Forest Hills, NY · Senior year, 2025–2026", [
        "Ran the yearbook team, from planning the book to coordinating photos and content"], tone="mint",
        photos=(photo("yearbook-1.jpg", "Yearbook"),))
    + role("Kent School — Student Leadership", "Kent, CT · 2022–2025", [
        "Twice-elected Form Representative",
        "Orientation leader and campus tour guide (grades 9–11)",
        "Writer and editor for <em>Kent News</em>, and writing and research peer tutor",
        "Varsity volleyball libero (grades 9–11)",
        "Captain of the girls’ volleyball team in high school"], tone="lav")
    + "</div>")
page("leadership.html", "Leadership · Nina Barshai", lead, "coral", "Leadership", "Leadership",
     "Leading teams, building communities and telling stories at McGill and beyond.")

# ---------- Volunteering ----------
vol = band("white", grid(
    role("Enactus McGill", "Montréal, QC · 2026 – present", [
        "Director of the Marketing Team at Enactus, a student organization that uses entrepreneurial action to create social impact in the Montréal community",
        "Lead social media, email campaigns and campus outreach"], L["enactus"], "Enactus McGill", "lav",
        photos=(photo("volunteering-1.jpg", "Volunteering"),)),
    role("REACH Community Service Club — Leader", "Kent School · Kent, CT", [
        "Led the school’s community service club, organizing volunteer projects for students"], tone="mint",
        photos=(photo("reach-1.jpg", "REACH community service"),)),
    role("Flushing Meadows Corona Park advocacy", "Queens, NY · 2021", [
        "Wrote an open letter to the Queens Borough President about chronic flooding and litter in the park",
        "Shared a petition and encouraged neighbors to get involved in local government"], tone="sun"),
    cols=2)) + band(
    "coral", '<h2>Let’s work together</h2><p class="big">Reach out if you’re working on a nonprofit or community project in Montréal or New York.</p><div class="btns"><a class="btn light" href="contact.html">Get in touch</a></div>')
page("volunteering.html", "Volunteering · Nina Barshai", vol, "mint", "Volunteering &amp; nonprofits", "Volunteering",
     "I do a lot of work with nonprofits and volunteering, and I’m always looking for new ways to give back in Montréal and New York.")

# ---------- Education ----------
tones = ["lav", "blush", "sun", "mint"]
coursework = band("cream", '<div id="coursework"></div><p class="eyebrow">McGill coursework</p><h2>My courses</h2>'
    '<p class="sub">Click a course code to see its official description in the McGill Course Catalogue.</p>'
    + chips(("all", "All courses"), ("fall", "Fall 2026"), ("winter", "Winter 2027"))
    + '<div class="grid g3" data-filterable>' + "".join(
        course_card(c, n, t, w, tones[i % 4]) for i, (c, n, t, w) in enumerate(COURSES)) + "</div>")

highschool = band("white", "<h2>High school</h2>" + '<div class="stack">'
    + role(ext(L["kew"], "The Kew-Forest School"), "Forest Hills, NY · 2025–2026 · Graduated 2026", [
        "Ran the yearbook team senior year, from planning the book to coordinating photos and content"], tone="sun",
        photos=(photo("kewforest-1.jpg", "The Kew-Forest School"), photo("yearbook-2.jpg", "Yearbook")))
    + role(ext(L["kent"], "Kent School"), "Kent, CT · Boarding school · 2022–2025 · High Honor Roll", [
        "<strong>Student government:</strong> twice-elected Form Representative",
        "<strong>Social media marketing team lead:</strong> ran the school’s Instagram and TikTok (interviews, day-in-the-life videos, room tours, event and sports coverage) and tied fundraising to social media",
        "<strong><em>Kent News</em>:</strong> writer and editor for the school newspaper",
        "<strong>Community service:</strong> led the REACH Community Service Club",
        "<strong>Student ambassador:</strong> orientation leader and campus tour guide (grades 9–11)",
        "<strong>Peer tutor:</strong> writing and research",
        "<strong>Athletics:</strong> varsity volleyball libero (grades 9–11)",
        "<strong>STEM and arts:</strong> NASA rover and Solar Car challenges, and theater"], tone="blush",
        photos=(photo("kent-2.jpg", "Kent School"), photo("kent-3.jpg", "Kent School"), photo("volleyball-1.jpg", "Volleyball")))
    + role("High school highlights", "DECA and athletics", [
        "<strong>DECA co-founder:</strong> started my high school’s first DECA chapter sophomore year in a school of about 520 students and grew it to about 80 active members by senior year; it is still running",
        "<strong>Volleyball captain:</strong> captain of the girls’ volleyball team"], tone="mint",
        photos=(photo("deca-2.jpg", "DECA"),))
    + "</div>")

edu = band("white", "<h2>Education</h2>" + '<div class="stack">'
           + role(ext(L["mcgill"], "McGill University") + ", Faculty of Arts", "Montréal, QC · 2026–2030",
                  ["B.A., first year (U0). Intended major in Psychology, intended minor in Management.",
                   'See <a href="#coursework">my courses</a> below.'], tone="lav") + "</div>") + coursework + highschool + band(
    "sun", """<div class="split"><div><h2>Skills</h2><ul>
      <li><strong>Hospitality:</strong> guest relations, front-of-house leadership, reservations, event coordination, private dining, nightlife operations</li>
      <li><strong>Systems:</strong> Resy, SevenRooms, Microsoft Office, QuickBooks, Canva</li>
      <li><strong>Marketing:</strong> social media strategy and content (Instagram, TikTok), email campaigns, campus outreach</li>
      <li><strong>Web:</strong> WordPress, and this site, built on GitHub Pages</li></ul></div>
      <div><h2>Certifications</h2><article class="card white cert"><h3>Bloomberg Market Concepts</h3><p class="meta">Bloomberg for Education · 2025</p>"""
    + f'<p><a class="btn plum" href="{L["bmc"]}" target="_blank" rel="noopener">View certificate</a></p></article>'
    + '<article class="card white cert"><h3>Lifeguard</h3><p class="meta">Certified lifeguard</p></article></div></div>')
page("education.html", "Education & Skills · Nina Barshai", edu, "mint", "Education &amp; skills", "Education &amp; skills")

# ---------- Contact ----------
con = band("cream", grid(
    f'<article class="card blush"><h3>Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p><button type="button" class="btn plum copy" data-copy="{EMAIL}">Copy email</button></article>',
    f'<article class="card lav"><h3>LinkedIn</h3><p>{ext(L["li"], "linkedin.com/in/ninabarshai")}</p></article>',
    '<article class="card mint"><h3>Based in</h3><p>Montréal, QC &amp; New York, NY</p></article>'))
page("contact.html", "Contact · Nina Barshai", con, "plum", "Contact", "Let’s connect",
     "I’m always happy to talk about hospitality and event roles in Montréal or New York, startups, consulting and nonprofit work.",
     f'<div class="btns"><a class="btn coral" href="mailto:{EMAIL}">Email me</a>{ext(L["li"], "Connect on LinkedIn", "btn ghost")}</div>')

print("built", sorted(os.listdir(OUT)))
