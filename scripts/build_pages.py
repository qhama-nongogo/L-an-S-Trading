from pathlib import Path

ROOT = Path("/workspace")

NAV = [
    ("home", "index.html", "Home"),
    ("about", "about.html", "About"),
    ("services", "services.html", "Services"),
    ("team", "team.html", "Team"),
    ("contact", "contact.html", "Contact"),
]

SERVICE_LINKS = [
    ("services.html", "All services"),
    ("customs-clearing.html", "Customs clearing"),
    ("freight-forwarding.html", "Freight forwarding"),
    ("road-transport.html", "Road transport"),
    ("project-logistics.html", "Project logistics"),
    ("marine-insurance.html", "Marine & GIT insurance"),
    ("value-added.html", "Value added services"),
]


def prefix(depth: int) -> str:
    return "../" * depth


def header(current: str, depth: int) -> str:
    p = prefix(depth)
    items = []
    for key, href, label in NAV:
        if key == "services":
            links = "\n".join(
                f'            <a href="{p}{h}">{text}</a>' for h, text in SERVICE_LINKS
            )
            current_attr = ' aria-current="page"' if current.startswith("service") or current in {
                "customs",
                "freight",
                "road",
                "project",
                "marine",
                "value",
            } else ""
            items.append(
                f"""        <details class="nav-drop">
          <summary{current_attr}>Services</summary>
          <div class="nav-panel">
{links}
          </div>
        </details>"""
            )
        else:
            attr = ' aria-current="page"' if current == key else ""
            items.append(f'        <a href="{p}{href}"{attr}>{label}</a>')
    nav = "\n".join(items)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{p}index.html">
      <span class="mark">LS</span>
      <span>
        <span class="brand-name">LS Trading Group</span>
        <span class="brand-sub">Supply chain</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav">
      <span></span>
      <span class="visually-hidden">Menu</span>
    </button>
    <nav class="nav" id="site-nav" aria-label="Primary">
{nav}
      <a class="btn" href="{p}quote.html">Get a quote</a>
    </nav>
  </div>
</header>"""


def footer(depth: int) -> str:
    p = prefix(depth)
    services = "\n".join(
        f'          <li><a href="{p}{h}">{text}</a></li>'
        for h, text in SERVICE_LINKS
        if h != "services.html"
    )
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="footer-brand">LS Trading Group</p>
      <p>Precision logistics and supply chain solutions across South Africa and the SADC region.</p>
    </div>
    <div>
      <h2>Services</h2>
      <ul>
{services}
      </ul>
    </div>
    <div>
      <h2>Company</h2>
      <ul>
        <li><a href="{p}about.html">About</a></li>
        <li><a href="{p}team.html">Team</a></li>
        <li><a href="{p}contact.html">Contact</a></li>
        <li><a href="{p}quote.html">Get a quote</a></li>
      </ul>
    </div>
    <div>
      <h2>Contact</h2>
      <ul>
        <li><a href="mailto:info@lstrading.co.za">info@lstrading.co.za</a></li>
        <li>Lonwabo Semane<br><a href="tel:+27728953084">072 895 3084</a></li>
        <li>Somthemba Makinana<br><a href="tel:+27731379143">073 137 9143</a></li>
        <li>Johannesburg, South Africa</li>
        <li>Mon–Fri, 08:00–17:00</li>
      </ul>
    </div>
  </div>
  <div class="wrap legal">
    <span>© 2026 LS Trading Group</span>
    <span>Level 1 B-BBEE · 100% black owned</span>
  </div>
</footer>"""


def cta(depth: int) -> str:
    p = prefix(depth)
    return f"""<section class="cta">
  <div class="wrap cta-inner">
    <div>
      <p class="eyebrow">Next step</p>
      <h2>Request a tailored quote</h2>
      <p>No obligation. A member of the team responds within one business day.</p>
    </div>
    <a class="btn gold" href="{p}quote.html">Get a quote</a>
  </div>
</section>"""


def page(title, description, body, current, depth=0):
    p = prefix(depth)
    return f"""<!doctype html>
<html lang="en-ZA">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,600;0,700;1,400&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{p}css/styles.css">
</head>
<body>
{header(current, depth)}
<main id="main">
{body}
</main>
{cta(depth) if current != "quote" else ""}
{footer(depth)}
<script src="{p}js/main.js"></script>
</body>
</html>
"""


pages = {}

pages[("index.html", 0, "home")] = page(
    "LS Trading Group — Supply chain solutions",
    "LS Trading Group delivers customs clearing, freight forwarding and road transport across South Africa and the SADC region.",
    """
<section class="hero">
  <div class="wrap hero-grid">
    <div>
      <p class="eyebrow">Level 1 B-BBEE · 100% black owned</p>
      <h1>Precision logistics for a connected world</h1>
      <p class="lede">LS Trading Group moves cargo by air, sea and road, from customs clearance through final delivery across South Africa and neighbouring markets.</p>
      <div class="hero-actions">
        <a class="btn gold" href="quote.html">Request a quote</a>
        <a class="btn ghost" href="services.html">View services</a>
      </div>
    </div>
    <div class="route" aria-label="Coverage">
      <ol>
        <li><i></i> Johannesburg</li>
        <li><i></i> Durban, Cape Town, Gqeberha</li>
        <li><i></i> Richards Bay</li>
        <li><i></i> SADC cross-border</li>
      </ol>
    </div>
  </div>
</section>
<section class="stats" aria-label="Credentials">
  <div class="stat"><strong>L1</strong><span>B-BBEE rating</span></div>
  <div class="stat"><strong>20+</strong><span>Years of leadership</span></div>
  <div class="stat"><strong>SA+</strong><span>SADC coverage</span></div>
</section>
<section class="section">
  <div class="wrap">
    <div class="section-head">
      <div>
        <p class="eyebrow">Services</p>
        <h2>Choose a lane</h2>
      </div>
      <a href="services.html">All services</a>
    </div>
    <div class="cards">
      <a class="card" href="customs-clearing.html"><h3>Customs clearing</h3><p>Import and export entries by air, sea and road, with the paperwork handled.</p><span>Open page</span></a>
      <a class="card" href="freight-forwarding.html"><h3>Freight forwarding</h3><p>Carrier booking, documents and handover for air, sea and multi-modal moves.</p><span>Open page</span></a>
      <a class="card" href="road-transport.html"><h3>Road transport</h3><p>Full and part loads across South Africa and into the SADC region.</p><span>Open page</span></a>
      <a class="card" href="project-logistics.html"><h3>Project logistics</h3><p>Heavy, oversized and specialised cargo planned as a single operation.</p><span>Open page</span></a>
      <a class="card" href="marine-insurance.html"><h3>Cargo insurance</h3><p>Marine and goods-in-transit cover arranged through trusted partners.</p><span>Open page</span></a>
      <a class="card" href="value-added.html"><h3>Value added</h3><p>Warehousing coordination, consolidation and supply chain support.</p><span>Open page</span></a>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap split">
    <div>
      <p class="eyebrow">The company</p>
      <h2>A South African logistics practice</h2>
    </div>
    <div class="prose">
      <p class="lede">The directors have operated since 2015 across mining, timber, transport and financial services. LS Trading Group exists to focus that experience on logistics.</p>
      <p><a class="btn line" href="about.html">Read the company story</a></p>
    </div>
  </div>
</section>
""",
    "home",
)

pages[("about.html", 0, "about")] = page(
    "About — LS Trading Group",
    "LS Trading Group is a Level 1 B-BBEE, 100% black-owned supply chain business based in South Africa.",
    """
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / About</p>
    <p class="eyebrow">Who we are</p>
    <h1>Supply chain work built on operating experience</h1>
    <p class="lede">LS Trading Group was set up to deliver logistics for South African and international businesses, with solutions shaped around the cargo rather than a fixed menu.</p>
  </div>
</section>
<section class="section" style="padding-top:10px">
  <div class="wrap split">
    <div class="prose">
      <h2>The practice</h2>
      <p>The owners have been in business since 2015, with work across mining, timber, transport, financial services and domestic freight forwarding. LS Trading Group was formed so that experience could sit in one logistics business.</p>
      <p>The company is Level 1 B-BBEE and 100% black owned. It is privately held, and each engagement is scoped to the client’s cargo, route and timing.</p>
    </div>
    <div class="stack">
      <article class="panel">
        <p class="eyebrow">Mission</p>
        <p>Provide tailored logistics and simplify supply chain services so they work better for the business using them.</p>
      </article>
      <article class="panel">
        <p class="eyebrow">Vision</p>
        <p>Change the flow of goods and materials that sustain people, businesses and economies.</p>
      </article>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Timeline</p>
      <h2>How the company got here</h2>
    </div>
    <ol class="timeline">
      <li><strong>2015</strong><span>The owners begin operating, building experience in mining, timber, transport and financial services.</span></li>
      <li><strong>2018</strong><span>The work expands into domestic freight forwarding and the South African logistics landscape.</span></li>
      <li><strong>2021</strong><span>LS Trading Group is established with a mandate to deliver logistics solutions.</span></li>
      <li><strong>Now</strong><span>Level 1 B-BBEE, 100% black owned, serving clients in South Africa and the SADC region.</span></li>
    </ol>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <p class="eyebrow">Values</p>
    <h2>Innovation, integrity, excellence</h2>
    <div class="values" style="margin-top:24px">
      <article class="panel"><h3>Innovation</h3><p>New approaches as client needs and the industry change.</p></article>
      <article class="panel"><h3>Integrity</h3><p>Honest dealing with clients, partners and the communities the cargo moves through.</p></article>
      <article class="panel"><h3>Excellence</h3><p>The same standard from the first call through to delivery.</p></article>
    </div>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap panel">
    <p class="eyebrow">Transformation</p>
    <h2>Level 1 contributor</h2>
    <p class="lede" style="margin-top:12px">A Level 1 B-BBEE certificate and 100% black ownership make the company a fit for supplier development and preferential procurement. Ask the team for the current certificate.</p>
    <p style="margin-top:18px"><a class="btn line" href="contact.html">Request the certificate</a></p>
  </div>
</section>
""",
    "about",
)

pages[("services.html", 0, "services")] = page(
    "Services — LS Trading Group",
    "Customs clearing, freight forwarding, road transport, project logistics, cargo insurance and value added supply chain services.",
    """
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Services</p>
    <p class="eyebrow">What we offer</p>
    <h1>Logistics services by air, sea and road</h1>
    <p class="lede">Each service is its own page. Open the one that matches the cargo, or send a quote request and the team will recommend a route.</p>
  </div>
</section>
<section class="section" style="padding-top:10px">
  <div class="wrap cards">
    <a class="card" href="customs-clearing.html"><h3>Customs clearing</h3><p>Import and export clearing and forwarding, including documents and compliance.</p><span>Customs page</span></a>
    <a class="card" href="freight-forwarding.html"><h3>Freight forwarding</h3><p>Booking, trade documents and arrival coordination for air and sea freight.</p><span>Forwarding page</span></a>
    <a class="card" href="road-transport.html"><h3>Road transport</h3><p>FTL, LTL and cross-border routes with vetted operators.</p><span>Road page</span></a>
    <a class="card" href="project-logistics.html"><h3>Project logistics</h3><p>Heavy, oversized and project cargo managed as one movement.</p><span>Projects page</span></a>
    <a class="card" href="marine-insurance.html"><h3>Marine &amp; GIT insurance</h3><p>Cover for loss or damage while goods are in transit, via partners.</p><span>Insurance page</span></a>
    <a class="card" href="value-added.html"><h3>Value added services</h3><p>Warehousing coordination, consolidation, documents and advisory.</p><span>Value added page</span></a>
  </div>
</section>
""",
    "services",
)

def service_page(crumb, eyebrow, h1, lede, left, right):
    return f"""
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / <a href="services.html">Services</a> / {crumb}</p>
    <p class="eyebrow">{eyebrow}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
  </div>
</section>
<section class="section" style="padding-top:12px">
  <div class="wrap split">
    <div class="prose">{left}</div>
    <div>{right}</div>
  </div>
</section>
"""

pages[("customs-clearing.html", 0, "customs")] = page(
    "Customs clearing — LS Trading Group",
    "Import and export customs clearing and forwarding by air, sea and road.",
    service_page(
        "Customs clearing",
        "Borders",
        "Customs clearing and forwarding",
        "Import and export entries by air, sea and road, so the compliance work is not left on the shipper’s desk.",
        """
      <p>The team handles the documentation, compliance and logistics around the entry. That covers the papers a shipment needs to move, the declarations, and coordination with the forwarder and the road carrier after release.</p>
      <p>Clearing sits next to freight forwarding and road transport, so a shipment can be quoted as one movement rather than three separate handovers.</p>
      <div class="tags"><span>Air</span><span>Sea</span><span>Road</span><span>Import</span><span>Export</span></div>
""",
        """
      <h2>What is included</h2>
      <ul class="steps">
        <li><span>Document check before the cargo arrives, including the commercial invoice, packing list and permits the commodity needs.</span></li>
        <li><span>Customs entry and compliance follow-up until the goods are released.</span></li>
        <li><span>Handover into local transport or a bonded move when the client needs it.</span></li>
      </ul>
""",
    ),
    "customs",
)

pages[("freight-forwarding.html", 0, "freight")] = page(
    "Freight forwarding — LS Trading Group",
    "Air, sea and multi-modal freight forwarding with booking, documents and arrival coordination.",
    service_page(
        "Freight forwarding",
        "Carriers",
        "Freight forwarding",
        "Routing, booking and trade documents for cargo that starts outside the country or leaves it.",
        """
      <p>A forwarding file starts with the cargo itself: dimensions, weight, commodity, destination and the date it has to arrive. From that, the team presents routing and pricing, books the carrier, and manages the bill of lading or airway bill, invoice review and certificates the lane requires.</p>
      <p>On arrival, pre-alerts go to clearing and, where needed, to road transport for the last leg.</p>
""",
        """
      <h2>How a file runs</h2>
      <ul class="steps">
        <li><span>Cargo assessment and a quotation with the routing options.</span></li>
        <li><span>Booking, packing instructions to the supplier, and vessel or flight confirmation.</span></li>
        <li><span>Trade documents prepared and checked.</span></li>
        <li><span>Arrival, customs coordination and handover.</span></li>
      </ul>
      <div class="stack" style="margin-top:18px">
        <article class="panel"><h3>Sea</h3><p>FCL and LCL when the cargo can take a longer transit, often 18–35 days depending on origin.</p></article>
        <article class="panel"><h3>Air</h3><p>Time-sensitive, high-value or smaller shipments, typically a few days in transit.</p></article>
        <article class="panel"><h3>Multi-modal</h3><p>Sea plus road, or air plus road, when cost and the deadline have to be balanced.</p></article>
      </div>
""",
    ),
    "freight",
)

pages[("road-transport.html", 0, "road")] = page(
    "Road transport — LS Trading Group",
    "Road freight across South Africa and into SADC, including FTL, LTL, bonded and specialised loads.",
    service_page(
        "Road transport",
        "Road freight",
        "Road transport",
        "Routes built around the cargo and the deadline, using vetted operators in South Africa and across SADC.",
        """
      <p>Full truck loads and groupage both sit in the same desk. Cross-border work includes Zimbabwe, Zambia, Mozambique, Botswana, Namibia, Lesotho and Eswatini, with border facilitation as part of the move.</p>
      <p>Special cargo covers abnormal loads, refrigerated freight and hazardous goods, each with the permits and equipment that commodity requires. Bonded transport runs from port to warehouse.</p>
      <div class="tags"><span>FTL</span><span>LTL</span><span>SADC</span><span>Bonded</span><span>Reefer</span></div>
""",
        """
      <h2>Coverage</h2>
      <ul class="steps">
        <li><span>Domestic routes through Gauteng, Western Cape, KwaZulu-Natal, Eastern Cape, Limpopo and beyond.</span></li>
        <li><span>Cross-border SADC with the border process included.</span></li>
        <li><span>Port legs from Durban, Cape Town, Gqeberha and Richards Bay.</span></li>
        <li><span>Tracking while the truck is moving, and a signed proof of delivery on the file.</span></li>
      </ul>
""",
    ),
    "road",
)

pages[("project-logistics.html", 0, "project")] = page(
    "Project logistics — LS Trading Group",
    "Project cargo, heavy and oversized freight planned and moved as one operation.",
    service_page(
        "Project logistics",
        "Special cargo",
        "Project logistics",
        "Planning for cargo that does not fit a standard container or a standard truck.",
        """
      <p>Project work covers heavy, oversized and specialised freight. The desk looks at dimensions, permits, lifting, the route and the sequence of carriers before a date is promised.</p>
      <p>It is quoted with the other services on the same file when clearing, forwarding or insurance has to travel with the piece.</p>
      <div class="tags"><span>Heavy</span><span>Oversized</span><span>Project cargo</span></div>
""",
        """
      <h2>Planned as one job</h2>
      <ul class="steps">
        <li><span>Survey of the piece, the collection point and the constraints on the route.</span></li>
        <li><span>Method, permits and the carrier combination.</span></li>
        <li><span>Execution with one point of contact through to delivery.</span></li>
      </ul>
""",
    ),
    "project",
)

pages[("marine-insurance.html", 0, "marine")] = page(
    "Marine and GIT insurance — LS Trading Group",
    "Marine and goods-in-transit insurance for cargo, arranged with trusted partners.",
    service_page(
        "Marine & GIT insurance",
        "Cover",
        "Marine and goods-in-transit insurance",
        "Insurance placed with partners so loss or damage in transit is not left unaddressed.",
        """
      <p>LS Trading Group does not replace an insurer. Through partners, the team assists with marine and goods-in-transit cover, including all-risk placements where that is the right fit for the commodity and the lane.</p>
      <p>Ask for it on the same quote as the freight. The cargo description, value and route are what the placement needs.</p>
      <div class="tags"><span>Marine</span><span>GIT</span><span>All-risk</span></div>
""",
        """
      <article class="panel">
        <h2>What to send</h2>
        <p>Commodity, cargo value, origin, destination and the mode. If a lender or a letter of credit requires a certificate, say so on the quote form.</p>
      </article>
""",
    ),
    "marine",
)

pages[("value-added.html", 0, "value")] = page(
    "Value added services — LS Trading Group",
    "Warehousing coordination, cargo consolidation, documentation and supply chain advisory.",
    service_page(
        "Value added",
        "Alongside the freight",
        "Value added services",
        "The work around the shipment: storage, consolidation, documents and a look at how the lane is running.",
        """
      <p>These services sit next to clearing and forwarding. They are for importers scaling volume, exporters who need origin support, and supply chains with more than one supplier.</p>
      <p>Warehousing is coordinated at bonded and commercial facilities in Johannesburg, Durban and Cape Town. Intake, inventory reporting and release stay on instruction.</p>
""",
        """
      <h2>In detail</h2>
      <ul class="steps">
        <li><span>Cargo consolidation at origin when several suppliers should travel as one shipment.</span></li>
        <li><span>A document file: invoices, packing lists, certificates of origin, phytosanitary certificates and permits.</span></li>
        <li><span>Advisory on cost, speed and compliance for an existing import or export flow.</span></li>
        <li><span>Distribution coordination and status reporting.</span></li>
      </ul>
""",
    ),
    "value",
)

pages[("team.html", 0, "team")] = page(
    "Team — LS Trading Group",
    "LS Trading Group is led by co-founders Lonwabo Semane and Somthemba Makinana.",
    """
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Team</p>
    <p class="eyebrow">Leadership</p>
    <h1>The directors</h1>
    <p class="lede">Two executives with combined experience across mining, timber, transport, finance and logistics. The company is owned and led by them.</p>
  </div>
</section>
<section class="section" style="padding-top:8px">
  <div class="wrap people">
    <article class="panel person">
      <header>
        <div class="avatar">LS</div>
        <div>
          <h3>Lonwabo Semane</h3>
          <p>Co-founder and director</p>
        </div>
      </header>
      <p>Executive leadership across several industries, with a background in financial accounting and strategic management. That is the analytical side of how files are priced and run.</p>
      <div class="tags"><span>Mining</span><span>Transport</span><span>Financial services</span></div>
      <p class="tel"><a href="tel:+27728953084">072 895 3084</a></p>
    </article>
    <article class="panel person">
      <header>
        <div class="avatar">SM</div>
        <div>
          <h3>Somthemba Makinana</h3>
          <p>Co-founder and director</p>
        </div>
      </header>
      <p>A decision-maker who has helped grow businesses in more than one sector. His background is financial information systems, paired with hands-on executive work.</p>
      <div class="tags"><span>Timber</span><span>Logistics</span><span>Information systems</span></div>
      <p class="tel"><a href="tel:+27731379143">073 137 9143</a></p>
    </article>
  </div>
</section>
<section class="section" style="padding-top:0">
  <div class="wrap">
    <p class="eyebrow">Sectors</p>
    <h2>Where the experience sits</h2>
    <div class="values" style="margin-top:24px">
      <article class="panel"><h3>Mining</h3><p>Executive work in resource operations.</p></article>
      <article class="panel"><h3>Timber</h3><p>Supply chain in processing and distribution.</p></article>
      <article class="panel"><h3>Transport</h3><p>Domestic freight and logistics management.</p></article>
      <article class="panel"><h3>Financial services</h3><p>Financial management and advisory.</p></article>
      <article class="panel"><h3>International logistics</h3><p>Import, export and freight forwarding.</p></article>
      <article class="panel"><h3>Business building</h3><p>Growing entities across those sectors.</p></article>
    </div>
  </div>
</section>
""",
    "team",
)

pages[("contact.html", 0, "contact")] = page(
    "Contact — LS Trading Group",
    "Contact LS Trading Group in Johannesburg for logistics enquiries, weekdays 08:00 to 17:00.",
    """
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Contact</p>
    <p class="eyebrow">Get in touch</p>
    <h1>Talk to the team</h1>
    <p class="lede">Weekdays 08:00–17:00, weekends by appointment. For a structured freight request, use the quote page.</p>
  </div>
</section>
<section class="section" style="padding-top:8px">
  <div class="wrap split">
    <div class="stack">
      <article class="panel">
        <h2>Direct</h2>
        <p style="margin-top:12px"><a href="mailto:info@lstrading.co.za">info@lstrading.co.za</a></p>
        <p style="margin-top:8px"><a href="tel:+27728953084">Lonwabo Semane · 072 895 3084</a></p>
        <p style="margin-top:8px"><a href="tel:+27731379143">Somthemba Makinana · 073 137 9143</a></p>
        <p style="margin-top:8px"><a href="https://wa.me/27724994013" target="_blank" rel="noopener">WhatsApp · 072 499 4013</a></p>
        <p style="margin-top:8px">Johannesburg, South Africa · SA and SADC</p>
      </article>
      <p><a class="btn line" href="quote.html">Go to the quote form</a></p>
    </div>
    <div>
      <form data-mail data-subject="Website contact">
        <fieldset>
          <legend>Message</legend>
          <div class="form-row">
            <label>First name <input name="First name" required autocomplete="given-name"></label>
            <label>Last name <input name="Last name" required autocomplete="family-name"></label>
          </div>
          <div class="form-row">
            <label>Email <input type="email" name="Email" required autocomplete="email"></label>
            <label>Phone <input type="tel" name="Phone" autocomplete="tel"></label>
          </div>
          <label>Company <input name="Company" autocomplete="organization"></label>
          <label>Service
            <select name="Service">
              <option>General enquiry</option>
              <option>Customs clearing</option>
              <option>Freight forwarding</option>
              <option>Road transport</option>
              <option>Project logistics</option>
              <option>Marine and GIT insurance</option>
              <option>Value added services</option>
              <option>B-BBEE certificate</option>
            </select>
          </label>
          <label>Message <textarea name="Message" required></textarea></label>
          <button class="btn" type="submit">Open email draft</button>
        </fieldset>
      </form>
      <div class="notice" hidden>
        <h2>Email draft</h2>
        <p>Your email app should open with this message addressed to info@lstrading.co.za. If it does not, copy the details below.</p>
        <pre></pre>
      </div>
    </div>
  </div>
</section>
""",
    "contact",
)

pages[("quote.html", 0, "quote")] = page(
    "Get a quote — LS Trading Group",
    "Request a logistics quote from LS Trading Group. The team replies within one business day.",
    """
<section class="page-hero">
  <div class="wrap">
    <p class="crumbs"><a href="index.html">Home</a> / Quote</p>
    <p class="eyebrow">Free quote</p>
    <h1>Tell us what has to move</h1>
    <p class="lede">The form opens an email to the team. You get a proposal scoped to the cargo and the route, within one business day, with no obligation.</p>
  </div>
</section>
<section class="section" style="padding-top:8px">
  <div class="wrap split">
    <form data-mail data-subject="Logistics quote request">
      <fieldset>
        <legend>Services</legend>
        <div class="checks">
          <label><input type="checkbox" name="Services" value="Customs clearing"> Customs clearing</label>
          <label><input type="checkbox" name="Services" value="Freight forwarding"> Freight forwarding</label>
          <label><input type="checkbox" name="Services" value="Road transport"> Road transport</label>
          <label><input type="checkbox" name="Services" value="Project logistics"> Project logistics</label>
          <label><input type="checkbox" name="Services" value="Marine and GIT insurance"> Marine and GIT insurance</label>
          <label><input type="checkbox" name="Services" value="Value added"> Value added services</label>
        </div>
      </fieldset>
      <fieldset>
        <legend>Shipment</legend>
        <div class="form-row">
          <label>Origin <input name="Origin" required></label>
          <label>Destination <input name="Destination" required></label>
        </div>
        <div class="form-row">
          <label>Freight type
            <select name="Freight type">
              <option>Not sure yet</option>
              <option>Full container load (FCL)</option>
              <option>Less than container load (LCL)</option>
              <option>Air freight</option>
              <option>Break bulk</option>
              <option>Project cargo</option>
              <option>Hazardous goods</option>
              <option>Road only</option>
            </select>
          </label>
          <label>Weight or volume <input name="Weight or volume" placeholder="e.g. 12 tonnes or 1 x 40ft"></label>
        </div>
        <label>Cargo description <textarea name="Cargo description" required></textarea></label>
      </fieldset>
      <fieldset>
        <legend>Contact</legend>
        <div class="form-row">
          <label>Full name <input name="Name" required autocomplete="name"></label>
          <label>Company <input name="Company" autocomplete="organization"></label>
        </div>
        <div class="form-row">
          <label>Email <input type="email" name="Email" required autocomplete="email"></label>
          <label>Phone <input type="tel" name="Phone" required autocomplete="tel"></label>
        </div>
        <button class="btn" type="submit">Open email draft</button>
      </fieldset>
    </form>
    <div>
      <div class="notice" hidden>
        <h2>Email draft</h2>
        <p>Your email app should open with this request addressed to info@lstrading.co.za. If it does not, copy the details below and send them to that address.</p>
        <pre style="white-space:pre-wrap"></pre>
      </div>
      <div class="stack">
        <article class="panel"><h3>One business day</h3><p>Quote requests are answered within one business day.</p></article>
        <article class="panel"><h3>Specific to the cargo</h3><p>Pricing follows the commodity, the mode and the lane. There is no generic rate card on this form.</p></article>
        <article class="panel"><h3>No obligation</h3><p>A quote does not commit you to the move.</p></article>
      </div>
    </div>
  </div>
</section>
""",
    "quote",
)

# visually-hidden utility was referenced
css_extra = """
.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  border: 0;
}

pre {
  white-space: pre-wrap;
  font-family: var(--body);
  font-size: 14px;
}
"""

css_path = ROOT / "css" / "styles.css"
text = css_path.read_text()
if ".visually-hidden" not in text:
    css_path.write_text(text + css_extra)

for (name, depth, _key), html in pages.items():
    path = ROOT / name
    path.write_text(html)
    print("wrote", path)

favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">
  <rect width="32" height="32" fill="#1c120c"/>
  <text x="16" y="21" text-anchor="middle" font-family="Montserrat, sans-serif" font-size="12" fill="#c9a96e">LS</text>
</svg>
"""
(ROOT / "favicon.svg").write_text(favicon)
print("done", len(pages))
