#!/usr/bin/env python3
"""Builds every page of the site. Run `python3 tools/build.py` from anywhere.

Images and their captions are listed in tools/content.json.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = json.loads((ROOT / "tools" / "content.json").read_text())


def stamped(url):
    """Adds a fingerprint of the file's contents to its address, so a browser
    never pairs a freshly built page with an old copy of the stylesheet or script."""
    digest = hashlib.sha256((ROOT / url.lstrip("/")).read_bytes()).hexdigest()[:10]
    return f"{url}?v={digest}"


EMAIL = "nouryasseramer1@gmail.com"
PHONE = "+1 (412) 868-8553"
LINKEDIN = "https://www.linkedin.com/in/nouramerr/"
TEL = "+14128688553"
MAILTO = f"mailto:{EMAIL}?subject=Technical%20drawings%20access"
LOCK = (
    '<svg class="lock" viewBox="0 0 12 14" aria-hidden="true">'
    '<rect x="1.5" y="6" width="9" height="7" rx="1" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    '<path d="M3.5 6V4.2a2.5 2.5 0 0 1 5 0V6" fill="none" stroke="currentColor" stroke-width="1.2"/>'
    "</svg>"
)

PROJECTS = [
    {
        "slug": "m33",
        "num": "01",
        "title": "M33",
        "programme": "Marine Research Facility",
        "location": "Marsa Alam, Egypt",
        "type": "Research",
        "key": "research",
        "year": "2024",
        "kind": "Academic",
        "software": "Rhino, Revit, AutoCAD, Enscape, Lumion, Photoshop, V-Ray, D5",
        "lead": "An architecture that moves.",
        "description": [
            "Inspired by the effortless agility of the manta ray, the design translates its fluid movement "
            "into architecture through sweeping curves, aerodynamic forms, and a continuous sense of motion. "
            "The structure is conceived as if caught between two states — gliding above the land and diving "
            "toward the water.",
            "The project’s name is rooted in its location and typology, while the number “33” captures a "
            "defining gesture of the architecture: the angle at which the structure meets the road. This "
            "deliberate inclination becomes a symbolic threshold, expressing the moment of departure — where "
            "architecture leaves the ground to dive, glide, and soar freely into the water. The result is an "
            "architecture that does not simply occupy its surroundings, but moves with them.",
        ],
        "sheets": "Plans · Sections · Details · 8 sheets",
    },
    {
        "slug": "the-shipwreck",
        "num": "02",
        "title": "The Shipwreck",
        "programme": "Cinema Complex",
        "location": "Al Alamain, Egypt",
        "type": "Cultural",
        "key": "cultural",
        "year": "2023",
        "kind": "Academic",
        "software": "Rhino, Lumion, Photoshop, InDesign, AutoCAD, SketchUp, V-Ray, D5, Revit",
        "lead": "Juxtaposition of masses, material and light.",
        "description": [
            "Rooted in the philosophy of light versus darkness, the design explores the transformative "
            "power of light as it penetrates the deepest shadows, symbolizing revival, hope, and rebirth.",
            "Set against the sea, the cinema draws inspiration from the iconic imagery of Titanic, "
            "translating the dramatic encounter between the ship and the iceberg into a bold architectural "
            "gesture. The form emerges as a sculptural dialogue between solid and void, darkness and light, "
            "land and sea — creating an experience where architecture becomes a story of transformation.",
        ],
        "sheets": "Plans · Sections · Details",
    },
    {
        "slug": "performing-arts-centre",
        "num": "03",
        "title": "Performing Arts Centre",
        "programme": "Cultural Centre",
        "location": "Port Said, Egypt",
        "type": "Cultural",
        "key": "cultural",
        "year": "2022",
        "kind": "Academic",
        "software": "Rhino, Lumion, Photoshop, InDesign, AutoCAD, SketchUp, V-Ray, Revit",
        "lead": "A response to site.",
        "description": [
            "Born from the restless movement of ships navigating the waters of Port Said, the design draws "
            "from the poetic tension of sails caught by the wind — where force becomes form, and movement "
            "is frozen in space.",
            "The sail becomes an architectural gesture: a fluid, concave triangular geometry shaped by wind, "
            "repeated, rotated, and transformed to generate the building’s clustered form. Each iteration "
            "shifts in orientation, creating a composition that appears to unfold and move across the site.",
            "The architecture becomes a still image of motion — an interplay of tension, rhythm, and "
            "transformation — translating the spirit of the sea and the identity of Port Said into a "
            "contemporary architectural language.",
        ],
        "sheets": "Plans · Sections · Details",
    },
    {
        "slug": "the-green-everest",
        "num": "04",
        "title": "The Green Everest",
        "programme": "Spec HQ &amp; Mall",
        "location": "New Capital, Egypt",
        "type": "High-rise",
        "key": "high-rise",
        "year": "2023",
        "kind": "Academic",
        "software": "Rhino, Lumion, V-Ray, Photoshop, AutoCAD, InDesign, SketchUp, Revit",
        "lead": "A different approach to a vertical green garden.",
        "description": [
            "Inspired by Zaha Hadid Architects’s Leeza SOHO Tower in Beijing, the design explores the "
            "relationship between aerodynamics, movement, and sustainable architecture. The form is shaped "
            "to work with the wind, allowing air to glide along the façade as the tower rotates through "
            "90 degrees, reducing wind impact and creating a dynamic architectural expression.",
            "At its core, the design integrates sustainability through a central atrium of cascading sky "
            "gardens, bringing natural light, greenery, and ventilation deep into the building. The result "
            "is a tower that moves with the forces of nature while creating its own internal ecosystem.",
        ],
        "sheets": "Plans · Sections · Details",
    },
    {
        "slug": "student-housing",
        "num": "05",
        "title": "Student Housing",
        "programme": "Dormitory Complex",
        "location": "Cairo, Egypt",
        "type": "Residential",
        "key": "residential",
        "year": "2022",
        "kind": "Academic",
        "software": "SketchUp, Lumion, V-Ray, AutoCAD, Revit",
        "lead": "Cultural impact on modernism.",
        "description": [
            "The concept explores a dialogue between heritage and futurism, blending with the historical "
            "context while introducing a contemporary architectural identity. A modern interpretation of the "
            "traditional Mashrabiya graces the main façades, creating a subtle connection to the site’s "
            "cultural heritage.",
            "This dialogue is contrasted through the interplay of linear and fragmented forms, complemented "
            "by a bold contemporary palette. Together, these elements create a dynamic tension between past "
            "and future, reflecting a forward-thinking approach to architectural design.",
        ],
        "sheets": "Plans · Sections · Details",
    },
    {
        "slug": "the-all-views-restaurant",
        "num": "06",
        "title": "The All Views Restaurant",
        "programme": "Restaurant",
        "location": "Ain El Sira, Egypt",
        "type": "Hospitality",
        "key": "hospitality",
        "year": "2021",
        "kind": "Academic",
        "software": "Revit, Lumion, AutoCAD, Photoshop, InDesign, SketchUp",
        "lead": "Segmentation as a design intent.",
        "description": [
            "The concept was initiated to provide a full view of the lake in Ain El Sira, "
            "aiming to create a comfortable and luxurious experience for the guests. The "
            "design was created through five 20-degree rotations.",
        ],
        "sheets": "Plans · Sections · Details",
    },
]


def img(item, alt, eager=False):
    """An <img> tag for an entry from content.json."""
    loading = 'loading="eager" fetchpriority="high"' if eager else 'loading="lazy"'
    return (
        f'<img src="{item["src"]}" width="{item["w"]}" height="{item["h"]}" '
        f'alt="{alt}" {loading} decoding="async">'
    )


def images(slug):
    return CONTENT["projects"][slug]


def film(slug, preload="auto"):
    """A silent <video> for a project's film on the home splash, or nothing if it has none.

    site.js starts it; nothing plays for visitors who ask for reduced motion.
    """
    clip = images(slug).get("film")
    if not clip:
        return ""
    return (
        f'<video muted playsinline preload="{preload}" aria-hidden="true" tabindex="-1">'
        f'<source src="{clip["src"]}" type="video/mp4"></video>'
    )


def sketch(name):
    for item in CONTENT["sketches"]:
        if item["src"].endswith(f"/{name}.webp"):
            return item
    raise KeyError(name)


def page(title, description, body_class, current, main):
    preview = {
        "design": images("m33")["thumb"]["src"],
        "client": CONTENT["client"]["residential"][0]["src"],
        "residential": CONTENT["client"]["residential"][0]["src"],
        "healthcare": CONTENT["client"]["healthcare"][0]["src"],
        "sketches": sketch("colosseum")["src"],
    }
    nav = [
        ("design", "/design/", "Design"),
        ("client", "/client-work/", "Client Work"),
        ("technical", "/technical-drawings/", f"Technical Drawings{LOCK}"),
        ("sketches", "/sketches/", "Sketches"),
        ("about", "/about/", "About"),
        ("contact", "/contact/", "Contact"),
    ]
    links = []
    for key, href, label in nav:
        current_attr = ' aria-current="page"' if key == current else ""
        klass = ' class="nav-gated"' if key == "technical" else ""
        links.append(f'<a href="{href}" data-nav="{key}"{klass}{current_attr}>{label}</a>')
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#0B0B0B">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&amp;display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{stamped('/css/site.css')}">
  <script>try{{if(sessionStorage.getItem("nouramer-gate")==="open")document.documentElement.classList.add("is-unlocked");}}catch(e){{}}</script>
</head>
<body class="{body_class}">
  <a class="skip" href="#content">Skip to content</a>
  <header class="site-header">
    <div class="wrap header-bar">
      <a class="wordmark" href="/">Nour Amer</a>
      <nav class="primary-nav" aria-label="Primary">{''.join(links)}</nav>
      <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-menu">Menu</button>
    </div>
  </header>
  <div id="site-menu" class="menu" hidden>
    <nav class="menu-list" aria-label="Sections">
      <a class="menu-link" href="/design/" data-preview="Design — academic projects" data-preview-img="{preview['design']}">Design</a>
      <div class="menu-client">
        <a class="menu-link" href="/client-work/" data-preview="Client Work — residential and healthcare" data-preview-img="{preview['client']}">Client Work</a>
        <button class="menu-expand" type="button" aria-expanded="false" aria-controls="menu-client-sub">Client Work</button>
        <div id="menu-client-sub" class="menu-sub">
          <a href="/client-work/#residential" data-preview="Residential interiors" data-preview-img="{preview['residential']}">Residential</a>
          <a href="/client-work/#healthcare" data-preview="Healthcare interiors" data-preview-img="{preview['healthcare']}">Healthcare</a>
        </div>
      </div>
      <a class="menu-link is-gated" href="/technical-drawings/" data-preview="Technical Drawings — available to reviewers" data-preview-img="">Technical Drawings {LOCK}</a>
      <a class="menu-link" href="/sketches/" data-preview="Sketches — personal studies" data-preview-img="{preview['sketches']}">Sketches</a>
      <a class="menu-link" href="/about/" data-preview="About — practice and resume" data-preview-img="">About</a>
      <a class="menu-link" href="/contact/" data-preview="Contact — email, phone, LinkedIn" data-preview-img="">Contact</a>
    </nav>
    <figure class="menu-preview">
      <div class="preview-frame"><img src="{preview['design']}" alt="" data-preview-image loading="lazy" decoding="async"></div>
      <figcaption data-preview-caption>Design — academic projects</figcaption>
    </figure>
    <div class="menu-contact">
      <p>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
        <a href="tel:{TEL}">{PHONE}</a>
        <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a>
      </p>
      <a href="/files/nour-amer-resume.pdf">Resume PDF</a>
    </div>
  </div>
  <main id="content">
{main}
  </main>
  <footer class="site-footer">
    <div class="wrap footer-grid">
      <div>
        <p class="wordmark">Nour Amer</p>
        <p class="footer-cred">Architect<br>LEED Green Associate<br>Master’s candidate in Architecture<br>Based in New York, NY</p>
      </div>
      <div>
        <p class="label footer-label">Index</p>
        <a href="/design/">Design</a>
        <a href="/client-work/">Client Work</a>
        <a href="/technical-drawings/">Technical Drawings</a>
        <a href="/sketches/">Sketches</a>
      </div>
      <div>
        <p class="label footer-label">About</p>
        <a href="/about/">About</a>
        <a href="/contact/">Contact</a>
      </div>
    </div>
  </footer>
  <script src="{stamped('/js/site.js')}"></script>
</body>
</html>
"""


FLOORS = ["ground", "typical", "first", "second", "third", "fourth", "fifth",
          "sixth", "seventh", "eighth", "ninth", "tenth"]


def plan_order(item):
    """Where a plan sits in a project's Plans tab, judged by its caption: the master
    plan first, then floor plans from the ground up, then parking, then site layout.
    Floor plans without a numbered floor (such as tower floors) follow the numbered ones."""
    caption = item["caption"].lower()
    if "master" in caption:
        return (0, 0)
    if "parking" in caption:
        return (2, 0)
    if "site" in caption:
        return (3, 0)
    for level, word in enumerate(FLOORS):
        if caption.startswith(word):
            return (1, level)
    return (1, len(FLOORS))


def rail_arrows(what):
    """The pair of small arrows at the top right of every sideways-scrolling row."""
    return (
        '<div class="rail-nav">'
        f'<button type="button" data-dir="-1" aria-label="Previous {what}" disabled>←</button>'
        f'<button type="button" data-dir="1" aria-label="Next {what}">→</button>'
        "</div>"
    )


# The thin line under a sideways-scrolling row that shows how far along it is.
RAIL_PROGRESS = '<div class="rail-progress" aria-hidden="true"><span></span></div>'


def programme_and_place(project):
    """"Programme, Location", or just the programme while a project has no location yet."""
    return ", ".join(part for part in (project["programme"], project["location"]) if part)


def thumb_pair(project):
    """Project thumbnail, with a second render that shows on hover when there is one."""
    pics = images(project["slug"])
    out = f'<span class="ph">{img(pics["thumb"], project["title"])}</span>'
    if pics["alt"]:
        out += f'<span class="ph ph-alt" aria-hidden="true">{img(pics["alt"], "")}</span>'
    return out


def write(rel, html):
    path = ROOT / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(html)
    print(rel)


def home():
    cards = []
    # Every project, in one row that scrolls sideways.
    for project in PROJECTS:
        cards.append(
            f"""<a class="feature rail-item" href="/design/{project['slug']}/">
          <span class="media">{thumb_pair(project)}</span>
          <span class="feature-meta"><span class="num">{project['num']}</span><span><strong>{project['title']}</strong><em>{programme_and_place(project)}</em></span></span>
        </a>"""
        )
    # Each splash scene is a short film with a still render underneath. The still
    # shows until the film starts, and stays if the film cannot play.
    scenes = [
        ("m33", "M33, Marsa Alam", "center 55%"),
        ("student-housing", "Student Housing, Cairo", "center"),
        ("performing-arts-centre", "Performing Arts Centre, Port Said", "center 62%"),
        ("the-shipwreck", "The Shipwreck, Al Alamain", "center 60%"),
    ]
    stills = []
    for n, (slug, label, position) in enumerate(scenes):
        active = " is-active" if n == 0 else ""
        still = img(images(slug)["hero"], label, eager=n == 0)
        preload = "auto" if n == 0 else "none"
        stills.append(
            f'<div class="scene{active}" data-caption="{label}" style="--focus: {position}">'
            f'{still}{film(slug, preload=preload)}</div>'
        )
    # One small bar per scene; site.js fills each as its film plays.
    scene_tabs = "".join(
        '<button type="button" class="bar" data-scene-tab="{0}" aria-label="Show {1}"{2}>'
        '<span class="bar-track"><span class="bar-fill"></span></span></button>'.format(
            n, label, ' aria-current="true"' if n == 0 else ""
        )
        for n, (_slug, label, _position) in enumerate(scenes)
    )
    # Each tile shows its first image and flips to a second one on hover, the same
    # way the project cards do.
    client_shots = [CONTENT["client"]["residential"][0], CONTENT["client"]["healthcare"][0]]
    sketch_shots = [sketch("colosseum"), sketch("sultan-hassan-mosque")]

    def door_shots(shots, alt):
        return img(shots[0], alt) + img(shots[1], "")

    main = f"""
    <section class="splash" aria-label="Selected scenes">
      <div class="scenes">
        {''.join(stills)}
        <div class="splash-dim" aria-hidden="true"></div>
      </div>
      <div class="splash-ui wrap">
        <div class="splash-copy">
          <p class="label" id="scene-caption">{scenes[0][1]}</p>
          <h1><span>Design with presence.</span> <span>Spaces with purpose.</span></h1>
        </div>
        <div class="scene-controls">
          {scene_tabs}
        </div>
      </div>
      <div class="splash-fade" aria-hidden="true"></div>
    </section>
    <div class="home-body">
    <section class="practice wrap" id="practice">
      <p class="label">Practice</p>
      <p class="statement">For me, a building succeeds when it captivates people and moves them. I create sculptural, climate-driven spaces that are visually intriguing and remarkably striking, the kind of architecture people stop to look at. Underneath that visual presence is a deeper purpose: to stir emotion, inspire, and care for the well-being of the people who use each space.</p>
      <p class="inline-links"><a href="/about/">About</a><a href="/files/nour-amer-resume.pdf">Resume</a><a href="/contact/">Contact</a></p>
    </section>
    <section class="section wrap" data-rail>
      <div class="section-head">
        <h2>Selected Design</h2>
        <div class="rail-tools">
          <a class="more" href="/design/">View all</a>
          {rail_arrows("projects")}
        </div>
      </div>
      <div class="rail" data-rail-track>
        {''.join(cards)}
      </div>
      {RAIL_PROGRESS}
    </section>
    <section class="section wrap">
      <div class="doors">
        <a class="door" href="/client-work/">
          <div class="door-media">{door_shots(client_shots, "Residential interior")}</div>
          <div class="door-copy"><h2>Client Work</h2><p>Residential / Healthcare</p></div>
        </a>
        <a class="door" href="/sketches/">
          <div class="door-media">{door_shots(sketch_shots, "Sketch of the Colosseum")}</div>
          <div class="door-copy"><h2>Sketches</h2><p>Studies and observations</p></div>
        </a>
      </div>
    </section>
    <section class="section wrap">
      <div class="teaser-card">
        <p class="label">Technical Drawings {LOCK}</p>
        <p>Construction-level plans, sections and details are available to reviewers on request.</p>
        <div class="teaser-actions">
          <a href="/technical-drawings/">Enter password</a>
        </div>
      </div>
    </section>
    </div>
"""
    write("index.html", page(
        "Nour Amer",
        "Nour Amer is an architect whose work moves between sculptural, climate-driven form and the precise needs of the people who use a building.",
        "home",
        "home",
        main,
    ))


def design_index():
    rows = []
    for project in PROJECTS:
        rows.append(
            f"""<a class="row" href="/design/{project['slug']}/" data-type="{project['key']}">
          <span class="num">{project['num']}</span>
          <span class="thumb">{thumb_pair(project)}</span>
          <span class="name"><strong>{project['title']}</strong></span>
          <span class="meta programme">{project['programme']}</span>
          <span class="meta where">{project['location'] or "—"}</span>
          <span class="meta kind">{project['type']}</span>
          <span class="arrow" aria-hidden="true">→</span>
        </a>"""
        )
    main = f"""
    <section class="page-intro wrap">
      <p class="label">Index / Design</p>
      <h1 class="page-title">Design</h1>
      <p class="lede">Academic projects — research, cultural, high-rise, residential and hospitality — each documented from concept to drawing set.</p>
    </section>
    <section class="wrap" data-filter-group>
      <div class="filters" role="group" aria-label="Filter projects">
        <button type="button" class="is-active" data-filter="all" aria-pressed="true">All</button>
        <button type="button" data-filter="research" aria-pressed="false">Research</button>
        <button type="button" data-filter="cultural" aria-pressed="false">Cultural</button>
        <button type="button" data-filter="high-rise" aria-pressed="false">High-rise</button>
        <button type="button" data-filter="residential" aria-pressed="false">Residential</button>
        <button type="button" data-filter="hospitality" aria-pressed="false">Hospitality</button>
      </div>
      <div class="sheet-head"><span>No.</span><span></span><span>Project</span><span>Programme</span><span>Location</span><span>Type</span><span></span></div>
      <div class="sheet">
        {''.join(rows)}
      </div>
    </section>
"""
    write("design/index.html", page(
        "Design — Nour Amer",
        "Academic projects by Nour Amer, from research and cultural work to high-rise, residential and hospitality.",
        "page",
        "design",
        main,
    ))


def project_page(index):
    project = PROJECTS[index]
    prev = PROJECTS[(index - 1) % len(PROJECTS)]
    nxt = PROJECTS[(index + 1) % len(PROJECTS)]
    pics = images(project["slug"])
    title = project["title"]

    # Gallery: one large lead image, then the rest in rows sized by how many there are.
    gallery = pics["gallery"]
    count = len(gallery)
    shapes = {
        1: ["is-full"],
        2: ["is-half", "is-half"],
        3: ["is-lead", "", ""],
        4: ["is-lead", "", "", "is-full"],
        5: ["is-lead", "", "", "is-half", "is-half"],
        6: ["is-lead", "", "", "", "", ""],
    }.get(count, [""] * count)
    ratios = sorted(item["w"] / item["h"] for item in gallery)
    middle = ratios[len(ratios) // 2] if ratios else 1.5
    ratio = "1 / 1" if middle < 1.15 else "4 / 3" if middle < 1.42 else "3 / 2"
    renders = "".join(
        f'<figure class="render {shape}">{img(item, f"{title} render {i + 1}")}</figure>'
        for i, (item, shape) in enumerate(zip(gallery, shapes))
    )
    gallery_section = f"""
    <section class="block wrap" id="gallery" data-rail>
      <div class="gallery-head">
        <h2>Gallery</h2>
        {rail_arrows(title + " renders")}
      </div>
      <div class="gallery" style="--ratio: {ratio}" data-rail-track>{renders}</div>
      {RAIL_PROGRESS}
    </section>""" if gallery else ""
    gallery_link = '<a href="#gallery">Gallery</a>' if gallery else ""

    diagram_class = "diagrams" + (f" n{len(pics['diagrams'])}" if len(pics["diagrams"]) <= 3 else "")
    diagrams = "".join(
        '<figure class="diagram">{}<figcaption>{}</figcaption></figure>'.format(
            img(item, title + ": " + item["caption"]), item["caption"]
        )
        for item in pics["diagrams"]
    )

    def panel(name):
        items = pics["drawings"][name]
        if name == "plans":
            items = sorted(items, key=plan_order)
        shapes = sorted(item["w"] / item["h"] for item in items)
        typical = shapes[len(shapes) // 2]
        # Long elevations run full width; tall sheets sit four across; the rest two across.
        layout = " is-wide" if typical > 2.2 else " is-tall" if typical < 0.85 else ""
        buttons = "".join(
            """<button class="drawing" type="button">
            <span class="plate">{}</span>
            <span class="caption">{}</span>
          </button>""".format(img(item, title + ": " + item["caption"]), item["caption"])
            for item in items
        )
        active = " is-active" if name == "elevations" else ""
        return f'<div class="draw-panel{layout}{active}" data-panel="{name}">{buttons}</div>'

    # A project's written description shows under its lead line once it has one:
    # add "description": ["first paragraph", "second paragraph"] to its entry in PROJECTS.
    paragraphs = project.get("description", [])
    # Three paragraphs sit three across on wide screens rather than leaving one alone on a second row.
    cols_class = "cols n3" if len(paragraphs) == 3 else "cols"
    description = (
        '\n        <div class="{}">{}</div>'.format(cols_class, "".join(f"<p>{text}</p>" for text in paragraphs))
        if paragraphs
        else ""
    )

    lead = f'<p class="lead">{project["lead"]}</p>' if project["lead"] else ""
    where = f" in {project['location']}" if project["location"] else ""

    main = f"""
    <section class="hero">
      <div class="hero-still">{img(pics["hero"], f"{title} render", eager=True)}</div>
      <div class="hero-copy wrap">
        <p class="label">{project['num']} / {len(PROJECTS):02d}</p>
        <h1>{project['title']}</h1>
        <p class="sub">{project['programme']}</p>
      </div>
    </section>
    <div class="project-body wrap">
      <aside class="facts">
        <p class="fact"><span class="label">Location</span>{project['location'] or "—"}</p>
        <p class="fact"><span class="label">Type</span>{project['type']}</p>
        <p class="fact"><span class="label">Year</span>{project['year']}</p>
        <p class="fact"><span class="label">Status</span>{project['kind']}</p>
        <p class="fact"><span class="label">Software</span>{project['software']}</p>
        <nav aria-label="On this page">
          <span class="label">On this page</span>
          {gallery_link}
          <a href="#concept">Concept</a>
          <a href="#drawings">Drawings</a>
        </nav>
      </aside>
      <div>
        {lead}{description}
      </div>
    </div>{gallery_section}
    <section class="block wrap" id="concept">
      <h2>Concept &amp; process</h2>
      <div class="{diagram_class}">{diagrams}</div>
    </section>
    <section class="drawings" id="drawings" data-tabs>
      <div class="wrap">
        <div class="section-head">
          <h2>Drawings</h2>
          <div class="tabs" role="tablist" aria-label="Drawing type">
            <button type="button" class="is-active" role="tab" aria-selected="true" data-tab="elevations">Elevations</button>
            <button type="button" role="tab" aria-selected="false" data-tab="sections">Sections</button>
            <button type="button" role="tab" aria-selected="false" data-tab="plans">Plans</button>
          </div>
        </div>
        {panel("elevations")}
        {panel("sections")}
        {panel("plans")}
      </div>
    </section>
    <nav class="pager wrap" aria-label="Projects">
      <a href="/design/{prev['slug']}/"><span class="ph" aria-hidden="true">{img(images(prev['slug'])['thumb'], "")}</span><span><span class="label">Previous</span><strong>← {prev['title']}</strong></span></a>
      <a href="/design/{nxt['slug']}/"><span><span class="label">Next</span><strong>{nxt['title']} →</strong></span><span class="ph" aria-hidden="true">{img(images(nxt['slug'])['thumb'], "")}</span></a>
    </nav>
"""
    write(f"design/{project['slug']}/index.html", page(
        f"{project['title']} — Nour Amer",
        f"{project['title']}, {project['programme']}{where}.",
        "page",
        "design",
        main,
    ))


def client_work():
    residential = CONTENT["client"]["residential"]
    healthcare = CONTENT["client"]["healthcare"]

    def gallery(anchor, title, captions):
        items = "".join(
            '<article class="rail-item"><div class="ph">{}</div><p class="caption">{}</p></article>'.format(
                img(item, title + " interior: " + item["caption"].lower()), item["caption"]
            )
            for item in captions
        )
        return f"""
    <section class="rail-block wrap" id="{anchor}" data-rail>
      <div class="rail-head">
        <h2>{title}</h2>
        {rail_arrows(title + " renders")}
      </div>
      <div class="rail" data-rail-track>{items}</div>
      {RAIL_PROGRESS}
    </section>"""

    main = f"""
    <section class="page-intro wrap">
      <p class="label">Index / Client work</p>
      <h1 class="page-title">Client Work</h1>
      <p class="lede">Interiors delivered for private clients since 2022 — homes shaped by their stories, and clinics organized for care.</p>
    </section>
    {gallery("residential", "Residential", residential)}
    {gallery("healthcare", "Healthcare", healthcare)}
"""
    write("client-work/index.html", page(
        "Client Work — Nour Amer",
        "Residential and healthcare interiors by Nour Amer.",
        "page",
        "client",
        main,
    ))


def technical_drawings():
    sets = []
    for project in PROJECTS:
        thumbs = "".join(
            f'<figure><span class="ph" role="img" aria-label="{label}"></span><span class="sheet-label">{label}</span></figure>'
            for label in ("Master plan", "Typical plan", "Section", "Detail")
        )
        sets.append(
            f"""<article class="set">
        <div>
          <p class="num">{project['num']}</p>
          <h3>{project['title']}</h3>
          <p>{project['programme']}</p>
          <p class="meta">{project['sheets']}</p>
          <a href="/files/technical-drawings/{project['slug']}.pdf">Download set PDF</a>
        </div>
        <div class="sheets">{thumbs}</div>
      </article>"""
        )
    groups = []
    for key, label in (("plans", "Plans"), ("sections", "Sections"), ("details", "Details")):
        cards = "".join(
            f'<figure><span class="ph" role="img" aria-label="{project["title"]} {label[:-1].lower()}"></span><figcaption class="caption">{project["title"]}</figcaption></figure>'
            for project in PROJECTS
        )
        groups.append(f'<div class="type-grid" data-view-panel="{key}" hidden>{cards}</div>')
    # Already-blurred sheets that fade into one another behind the password card.
    # The first is repeated at the end so the loop can restart without a jump.
    slides = "".join(
        f'<span style="background-image: url(/assets/technical-drawings/blurred-{n}.webp)"></span>'
        for n in (1, 2, 3, 1)
    )
    main = f"""
    <div class="gate" data-gate>
      <div class="gate-bg" aria-hidden="true">{slides}</div>
      <div class="gate-card">
        <p class="label">Reviewers</p>
        <h1>Technical Drawings</h1>
        <p class="note">Detailed plans, sections and construction drawings are shared with firms and reviewers. Enter the password from your invitation.</p>
        <form>
          <label class="label" for="gate-password">Password</label>
          <input class="field" id="gate-password" name="password" type="password" autocomplete="off" required>
          <p class="gate-error" role="status"></p>
          <button class="btn btn-block" type="submit">Unlock</button>
        </form>
        <a class="request" href="{MAILTO}">Request Access →</a>
      </div>
    </div>
    <div class="library" id="library">
      <section class="page-intro wrap">
        <p class="label">Index / Technical drawings</p>
        <h1 class="page-title">Technical Drawings</h1>
        <p class="lede">Construction sets for the academic projects. Download a full PDF, or browse sheets by project and by drawing type.</p>
      </section>
      <div class="wrap" data-view-group>
        <div class="view-bar">
          <div class="filters" role="group" aria-label="Browse drawings">
            <button type="button" class="is-active" data-view="project" aria-pressed="true">By project</button>
            <button type="button" data-view="plans" aria-pressed="false">Plans</button>
            <button type="button" data-view="sections" aria-pressed="false">Sections</button>
            <button type="button" data-view="details" aria-pressed="false">Details</button>
          </div>
          <button class="lock-session" type="button" data-lock>Lock this session</button>
        </div>
        <div data-view-panel="project">{''.join(sets)}</div>
        {''.join(groups)}
      </div>
    </div>
"""
    write("technical-drawings/index.html", page(
        "Technical Drawings — Nour Amer",
        "Technical drawings by Nour Amer, available to reviewers on request.",
        "page",
        "technical",
        main,
    ))


def sketches():
    cards = "".join(
        '<figure class="sketch">{}<figcaption class="caption">{}</figcaption></figure>'.format(
            img(item, "Sketch: " + item["caption"]), item["caption"]
        )
        for item in CONTENT["sketches"]
    )
    main = f"""
    <section class="page-intro sketch-intro wrap">
      <p class="label">Index / Sketches</p>
      <h1 class="page-title">Sketches</h1>
      <p class="lede">“Perspective is more than how we see a space — it is how we perceive, interpret, experience, and ultimately shape it through design.”</p>
    </section>
    <section class="wrap">
      <div class="masonry">{cards}</div>
    </section>
"""
    write("sketches/index.html", page(
        "Sketches — Nour Amer",
        "Personal sketches by Nour Amer.",
        "page",
        "sketches",
        main,
    ))


def dots(level):
    marks = "".join('<i class="on"></i>' if i < level else "<i></i>" for i in range(5))
    names = {5: "Advanced", 4: "Proficient", 3: "Familiar"}
    return f'<span class="dots" role="img" aria-label="{names.get(level, "Level")}">{marks}</span>'


def skill(name, level):
    return f'<p class="skill"><span>{name}</span>{dots(level)}</p>'


def about():
    skills = f"""
      <div>
        <p class="label">Modeling &amp; BIM</p>
        {skill("Rhino", 5)}
        {skill("Revit", 5)}
        {skill("AutoCAD", 4)}
        {skill("SketchUp", 4)}
        {skill("3ds Max", 3)}
      </div>
      <div>
        <p class="label">Visualization</p>
        {skill("Lumion", 4)}
        {skill("Enscape", 4)}
        {skill("V-Ray", 4)}
        {skill("Corona", 3)}
      </div>
      <div>
        <p class="label">Graphics</p>
        {skill("Photoshop", 5)}
        {skill("InDesign", 4)}
        {skill("Illustrator", 4)}
      </div>
      <div>
        <p class="label">Languages</p>
        <p class="skill"><span>English</span><span class="lang">Full command</span></p>
        <p class="skill"><span>French</span><span class="lang">Second language</span></p>
        <p class="skill"><span>Arabic</span><span class="lang">Mother tongue</span></p>
      </div>
"""
    # The resume section follows the resume PDF, in the same order and wording.
    resume = [
        ("Experience", [
            ("Apr 2024 – Jul 2026", "Architect", "Dar Al-Handasah Shair &amp; Partners", [
                "Lead technical design, project management, and multidisciplinary coordination of a large-scale "
                "educational and cultural development for high-profile international client DIFC in Dubai, comprising "
                "4 parcels ranging from 46,857 m² to 206,525 m² GFA each, with a total of 6 office towers, "
                "3 educational towers, 1 hotel, 1 museum, and 2 residential towers.",
                "Progressed the project through all RIBA stages from concept design through detailed design, "
                "coordinating with international consultants including structural, MEP, and landscape disciplines.",
                "Responsible for area calculations across the development and the production of large drawing "
                "packages including miscellaneous details.",
            ]),
            ("Aug 2023 – Present", "Designer and Technical Engineer", "Freelancer", [
                "Designed residential, healthcare, and office spaces from scratch in response to individual client "
                "briefs, ensuring all designs met relevant standards including healthcare requirements.",
                "Engaged in a high-profile urban-scale renovation and redesign project in Saudi Arabia, focusing on "
                "the dormitory neighborhood at King Fahad University of Petroleum and Minerals.",
            ]),
            ("Sep 2023 – Apr 2024", "Teaching Assistant", "The British University in Egypt", [
                "Supported students in conceptualizing and developing architectural designs, structures, and thesis "
                "projects, with a focus on final-year students.",
                "Constructed large-scale 3D physical models using fabrication techniques including 3D printing and "
                "laser cutting.",
            ]),
            ("Jul 2023 – Sep 2023", "Designer", "Squad Production and Duces", []),
            ("2021 – 2023", "Architecture Intern", "", [
                "EHAF Consulting Engineers, May 2023 – July 2023",
                "MB Designs, August 2022 – October 2022",
                "Land Consultants, August 2021 – October 2021",
            ]),
        ]),
        ("Published Papers", [
            ("2024", "Smart Materials for Modern Facades: An AI-Powered Selection Process", "Amer, N., &amp; Nagy, G.", [
                "In IOP Conference Series: Earth and Environmental Science (Vol. 1396, No. 1, p. 012014). "
                "IOP Publishing.",
            ]),
        ]),
        ("Workshops and Courses", [
            ("Jul 2022", "Parametric and Kinetic Facade Design Workshop",
             "Accademia delle Arti e Nuove Tecnologie (AANT University), Rome, Italy", [
                "Mastered Grasshopper, Rhino, and Arduino; led a team to first place in a competition for kinetic "
                "facade design.",
            ]),
            ("Jun 2022", "City Information Modelling Course", "DigitalFUTURES", []),
        ]),
        ("Awards &amp; Honors", [
            ("2024", "Best Paper Award", "ICCAE-15 Conference", [
                "Recognized for submitting and presenting the best paper among Ph.D. holders, master’s-level "
                "engineers, and doctors at the conference.",
            ]),
            ("2023, 2025", "Competitions", "", [
                "Young Visionary Architecture Competition YVAC2023 (2023)",
                "TerraViva La Juanita Competition (2025)",
            ]),
            ("All semesters", "Dean’s List", "Ranked #1 in undergraduate architecture class across all semesters", []),
        ]),
        ("Education", [
            ("Sep 2026 – Present", "Master of Architecture", "New York Institute of Technology", []),
            ("Feb 2026", "LEED Green Associate", "LEED Accreditation", []),
            ("Jun 2024", "Bachelor of Architectural Engineering (RIBA Part 1)",
             "The British University in Egypt, accredited by London South Bank University", [
                "GPA: 4.0 / 4.0, Distinction with Honours.",
            ]),
        ]),
    ]
    groups = []
    for heading, entries in resume:
        items = []
        for when, role, org, details in entries:
            org_line = '<p class="org">{0}</p>'.format(org) if org else ""
            detail_lines = "".join('<p class="detail">{0}</p>'.format(line) for line in details)
            items.append(
                f"""<li>
        <p class="label">{when}</p>
        <div>
          <h4>{role}</h4>
          {org_line}{detail_lines}
        </div>
      </li>"""
            )
        groups.append(
            f"""
      <h3 class="resume-heading">{heading}</h3>
      <ol class="timeline">{''.join(items)}</ol>"""
        )
    headshot = {"src": "/assets/about/headshot-full.webp", "w": 1024, "h": 768}
    main = f"""
    <section class="about-hero wrap">
      <div>
        <p class="label">About</p>
        <h1>Nour Amer</h1>
        <ul class="statement lines">
          <li>Architect</li>
          <li>LEED Green Associate</li>
          <li>Master’s candidate in Architecture</li>
          <li>I believe architecture and art are welded together to change how people feel in a place.</li>
        </ul>
      </div>
      <div class="ph portrait">{img(headshot, "Nour Amer in front of the Colosseum in Rome", eager=True)}</div>
    </section>
    <section class="block wrap" id="resume">
      <div class="section-head">
        <h2>Resume</h2>
        <a class="more" href="/files/nour-amer-resume.pdf" target="_blank" rel="noopener">Download PDF</a>
      </div>
      {''.join(groups)}
    </section>
    <section class="block wrap" id="skillset">
      <h2>Skillset</h2>
      <div class="skill-grid">{skills}</div>
    </section>
    <section class="close-band wrap">
      <h2><a href="/contact/">Get in touch</a></h2>
      <p><a class="close-arrow" href="/contact/" aria-label="Get in touch">→</a></p>
    </section>
"""
    write("about/index.html", page(
        "About — Nour Amer",
        "Nour Amer is an architect, LEED Green Associate and master’s candidate based in New York.",
        "page",
        "about",
        main,
    ))


def contact():
    main = f"""
    <section class="contact wrap">
      <p class="label">Contact</p>
      <h1>Get in touch.</h1>
      <dl class="contact-rows">
        <div><dt class="label">Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div>
        <div><dt class="label">Phone</dt><dd><a href="tel:{TEL}">{PHONE}</a></dd></div>
        <div><dt class="label">LinkedIn</dt><dd><a href="{LINKEDIN}" target="_blank" rel="noopener">linkedin.com/in/nouramerr</a></dd></div>
        <div><dt class="label">Based in</dt><dd>New York, NY</dd></div>
      </dl>
    </section>
"""
    write("contact/index.html", page(
        "Contact — Nour Amer",
        "Contact Nour Amer, architect based in New York, NY.",
        "page",
        "contact",
        main,
    ))


if __name__ == "__main__":
    home()
    design_index()
    for i in range(len(PROJECTS)):
        project_page(i)
    client_work()
    technical_drawings()
    sketches()
    about()
    contact()
