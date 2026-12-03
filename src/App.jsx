import React, { useState } from "react";

// Replace these placeholders with the tour operator's real contact details.
// WhatsApp must use the international format with digits only (South Africa: 27...).
const CONTACT = {
  whatsapp: "27XXXXXXXXX",
  email: "hello@example.com",
  phoneDisplay: "+27 XX XXX XXXX",
};

const slogan = "Where Rain Nourishes the Land and Heritage Welcomes You";

const places = [
  {
    name: "Volkswagen AutoPavilion",
    kind: "Automotive heritage",
    tag: "Motoring",
    desc: "Discover automotive history through vehicle exhibitions and the story of motoring in Kariega.",
    img: "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Cuyler Manor Museum",
    kind: "History & heritage",
    tag: "Heritage",
    desc: "Explore a historic Cape Dutch homestead and learn about local history and period furnishings.",
    img: "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Drostdy Museum",
    kind: "Local history",
    tag: "Culture",
    desc: "Discover the historical development of Kariega and surrounding districts.",
    img: "https://images.unsplash.com/photo-1566127992631-137a642a90f4?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Old Railway Station Museum",
    kind: "Railway heritage",
    tag: "Heritage",
    desc: "Explore railway heritage centred on the historic station built in 1875.",
    img: "https://images.unsplash.com/photo-1474487548417-781cb71495f3?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Langa Memorial & Heritage Area",
    kind: "Liberation history",
    tag: "History",
    desc: "Learn about the history commemorated at the Langa Memorial and the events of 1985.",
    img: "https://images.unsplash.com/photo-1519608487953-e999c86e7455?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Nelson Mandela Bay Science & Technology Centre",
    kind: "Learning & discovery",
    tag: "Learning",
    desc: "Explore educational activities in science, technology and mathematics.",
    img: "https://images.unsplash.com/photo-1581092921461-eab62e97a780?auto=format&fit=crop&w=1000&q=85",
  },
  {
    name: "Groendal Nature Reserve",
    kind: "Nature & outdoors",
    tag: "Nature",
    desc: "Enjoy a nature-based outing in the Groot Winterhoek mountain range, around 19 km from Kariega.",
    img: "https://images.unsplash.com/photo-1472396961693-142e6e269027?auto=format&fit=crop&w=1000&q=85",
  },
];

const whatsappLink = (subject = "a Kariega tour") =>
  `https://wa.me/${CONTACT.whatsapp}?text=${encodeURIComponent(
    `Hello, I am interested in ${subject}. Please share information about arrangements and pricing.`,
  )}`;

export default function App() {
  const [menuOpen, setMenuOpen] = useState(false);
  const [selectedPlace, setSelectedPlace] = useState("");

  const sendEmail = (event) => {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    const body = [
      `Name: ${formData.get("name")}`,
      `Email: ${formData.get("email")}`,
      `Preferred date: ${formData.get("date") || "To discuss"}`,
      `Number of visitors: ${formData.get("people")}`,
      `Interested in: ${selectedPlace || "General enquiry"}`,
      `Message: ${formData.get("message") || "No additional message"}`,
    ].join("\n");

    window.location.href = `mailto:${CONTACT.email}?subject=${encodeURIComponent(
      "L & S Tours - Kariega tour enquiry",
    )}&body=${encodeURIComponent(body)}`;
  };

  const navigation = [
    ["Experiences", "#experiences"],
    ["Places to explore", "#places"],
    ["About", "#about"],
    ["Contact", "#contact"],
  ];

  return (
    <>
      <header className="header">
        <a className="logo" href="#home" aria-label="L and S Tours home">
          <b>LS</b>
          <span>
            L &amp; S TOURS
            <small>KARIEGA · EASTERN CAPE</small>
          </span>
        </a>
        <button
          className="hamb"
          type="button"
          onClick={() => setMenuOpen(!menuOpen)}
          aria-label={menuOpen ? "Close navigation" : "Open navigation"}
          aria-expanded={menuOpen}
        >
          {menuOpen ? "×" : "☰"}
        </button>
        <nav className={menuOpen ? "nav show" : "nav"} aria-label="Main navigation">
          {navigation.map(([label, href]) => (
            <a key={href} href={href} onClick={() => setMenuOpen(false)}>
              {label}
            </a>
          ))}
        </nav>
      </header>

      <main>
        <section className="hero" id="home">
          <div className="hero-bg" />
          <div className="hero-copy">
            <label>EXPLORE KARIEGA · EASTERN CAPE</label>
            <h1>
              Discover the land.
              <br />
              <i>Experience its heritage.</i>
            </h1>
            <p className="hero-slogan">{slogan}</p>
            <p>
              Explore local history, culture, motoring heritage and natural beauty.
              Tell us what interests you and let&apos;s start planning your visit.
            </p>
            <a className="btn gold" href="#experiences">
              Explore experiences <b>→</b>
            </a>
            <a className="plain" href="#contact">
              Contact the tour operator ↗
            </a>
          </div>
          <small className="vertical">NELSON MANDELA BAY · SOUTH AFRICA</small>
        </section>

        <section className="intro wrap">
          <label>01 / MORE THAN A VISIT</label>
          <div>
            <h2>
              See Kariega through
              <br />
              <i>a local perspective.</i>
            </h2>
            <p>
              Interested in local history, automotive heritage, learning or the outdoors?
              L &amp; S Tours helps you explore the options and plan a visit that suits
              your group and interests.
            </p>
            <p className="muted">
              Choose a place, tell us what you have in mind, and contact the operator
              to discuss arrangements before your visit.
            </p>
          </div>
        </section>

        <section className="band" id="experiences">
          <div className="wrap band-inner">
            <label>02 / FIND YOUR KIND OF JOURNEY</label>
            <h2>
              Experiences to <i>remember.</i>
            </h2>
            <p className="section-copy">
              Start with what interests you. We can help you explore the options and
              discuss a visit that suits your time, group and interests.
            </p>
            <div className="tiles">
              {[
                [
                  "Heritage & History",
                  "Discover the stories, places and people that have shaped Kariega.",
                  "https://images.unsplash.com/photo-1519608487953-e999c86e7455?auto=format&fit=crop&w=900&q=85",
                ],
                [
                  "Motoring & Innovation",
                  "Explore automotive heritage and opportunities for curious minds.",
                  "https://images.unsplash.com/photo-1503376780353-7e6692767b70?auto=format&fit=crop&w=900&q=85",
                ],
                [
                  "Nature & Outdoors",
                  "Plan an outdoor escape around the natural landscapes of Kariega.",
                  "https://images.unsplash.com/photo-1472396961693-142e6e269027?auto=format&fit=crop&w=900&q=85",
                ],
              ].map(([title, description, image]) => (
                <article className="tile" key={title}>
                  <img src={image} alt="" loading="lazy" />
                  <div>
                    <small>TOUR INTEREST</small>
                    <h3>{title}</h3>
                    <p>{description}</p>
                    <a href="#contact" onClick={() => setSelectedPlace(title)}>
                      Enquire about this ↗
                    </a>
                  </div>
                </article>
              ))}
            </div>
          </div>
        </section>

        <section className="wrap places-section" id="places">
          <label>03 / PLACES TO DISCOVER</label>
          <h2>
            Find a place that
            <br />
            <i>speaks to you.</i>
          </h2>
          <p className="section-copy">
            Browse some attractions and areas in and around Kariega. Contact us to
            discuss access, timings and possible arrangements.
          </p>
          <div className="places-grid">
            {places.map((place) => (
              <article className="place" key={place.name}>
                <div className="photo">
                  <img src={place.img} alt={place.name} loading="lazy" />
                </div>
                <small>
                  {place.tag} · {place.kind}
                </small>
                <h3>{place.name}</h3>
                <p>{place.desc}</p>
                <a href="#contact" onClick={() => setSelectedPlace(place.name)}>
                  Ask about visiting ↗
                </a>
              </article>
            ))}
          </div>
          <p className="fine">
            L &amp; S Tours is an independent tour organiser and is not the owner of the
            attractions listed. Images are illustrative. Venue access, opening times,
            admission fees and booking requirements must be confirmed with each
            attraction before a visit is arranged.
          </p>
        </section>

        <section className="about" id="about">
          <div className="about-img" role="img" aria-label="Natural landscape near Kariega" />
          <div>
            <label>04 / YOUR LOCAL TOUR CONNECTION</label>
            <h2>
              A simpler way
              <br />
              to <i>explore.</i>
            </h2>
            <p>
              Planning a visit should feel simple. Tell us what you would like to see,
              who is coming and when you are thinking of visiting. We will talk through
              the possibilities and arrangements with you.
            </p>
            <a className="btn outline" href="#contact">
              Let&apos;s plan your visit →
            </a>
          </div>
        </section>

        <section className="wrap how">
          <label>05 / YOUR VISIT, MADE SIMPLE</label>
          <h2>
            Three steps to get <i>started.</i>
          </h2>
          <div className="steps">
            {[
              ["01", "Choose your interest", "Browse the experiences and places featured on our website."],
              ["02", "Contact the operator", "Tell us your preferred date, group size and what you would like to explore."],
              ["03", "Confirm the details", "Discuss availability, pricing, access and arrangements before confirming."],
            ].map(([number, title, description]) => (
              <article key={number}>
                <b>{number}</b>
                <h3>{title}</h3>
                <p>{description}</p>
              </article>
            ))}
          </div>
        </section>

        <section className="contact" id="contact">
          <div className="contact-inner">
            <div>
              <label>06 / LET&apos;S START A CONVERSATION</label>
              <h2>
                Your Kariega story
                <br />
                <i>starts here.</i>
              </h2>
              <p>
                Have a place in mind or need help planning? Contact L &amp; S Tours and
                let&apos;s talk about your visit.
              </p>
              <small>PHONE / WHATSAPP</small>
              <a className="contact-link" href={whatsappLink()} target="_blank" rel="noreferrer">
                {CONTACT.phoneDisplay} ↗
              </a>
              <small>EMAIL</small>
              <a className="contact-link" href={`mailto:${CONTACT.email}`}>
                {CONTACT.email}
              </a>
            </div>

            <form onSubmit={sendEmail}>
              <h3>Send an enquiry</h3>
              <p>Share a few details and we will be in touch.</p>
              <label>
                Your name
                <input name="name" required placeholder="Enter your name" />
              </label>
              <label>
                Email address
                <input name="email" type="email" required placeholder="you@example.com" />
              </label>
              <div className="form-row">
                <label>
                  Preferred date
                  <input name="date" type="date" />
                </label>
                <label>
                  Number of visitors
                  <select name="people" defaultValue="2">
                    <option>1</option>
                    <option>2</option>
                    <option>3–5</option>
                    <option>6–10</option>
                    <option>More than 10</option>
                  </select>
                </label>
              </div>
              <label>
                What would you like to visit?
                <select
                  value={selectedPlace}
                  onChange={(event) => setSelectedPlace(event.target.value)}
                >
                  <option value="">I&apos;m open to suggestions</option>
                  {[...places.map((place) => place.name), "Heritage & History", "Motoring & Innovation", "Nature & Outdoors"].map((name) => (
                    <option key={name} value={name}>
                      {name}
                    </option>
                  ))}
                </select>
              </label>
              <label>
                Message
                <textarea name="message" rows="3" placeholder="Tell us about the visit you have in mind" />
              </label>
              <button className="btn gold" type="submit">
                Send enquiry by email →
              </button>
              <small className="disclaimer">
                This opens your email application. It does not store an enquiry or
                confirm a booking.
              </small>
            </form>
          </div>
        </section>
      </main>

      <footer>
        <a className="logo footer-logo" href="#home">
          <b>LS</b>
          <span>
            L &amp; S TOURS
            <small>KARIEGA · EASTERN CAPE</small>
          </span>
        </a>
        <p className="footer-slogan">{slogan}</p>
        <small>© {new Date().getFullYear()} L &amp; S Tours</small>
      </footer>

      <a
        className="whatsapp"
        href={whatsappLink()}
        target="_blank"
        rel="noreferrer"
        aria-label="Contact L and S Tours on WhatsApp"
      >
        ✆
      </a>
    </>
  );
}
