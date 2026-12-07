// Replace these placeholders with the tour operator's real contact details.
// WhatsApp must use the international format with digits only (South Africa: 27...).
export const CONTACT = {
  whatsapp: "27724994013",
  email: "hello@example.com",
  phoneDisplay: "072 499 4013",
};

export const slogan = "Where Rain Nourishes the Land and Heritage Welcomes You";

export const places = [
  {
    name: "Volkswagen AutoPavilion",
    kind: "Automotive heritage",
    tag: "Motoring",
    desc: "Discover automotive history through vehicle exhibitions and the story of motoring in Kariega.",
    img: "/images/autopavilion.jpg",
  },
  {
    name: "Cuyler Manor Museum",
    kind: "History & heritage",
    tag: "Heritage",
    desc: "Explore a historic Cape Dutch homestead and learn about local history and period furnishings.",
    img: "/images/cuyler-manor.jpg",
  },
  {
    name: "Drostdy Museum",
    kind: "Local history",
    tag: "Culture",
    desc: "Discover the historical development of Kariega and surrounding districts.",
    img: "/images/drostdy-museum.jpg",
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
    img: "/images/langa-memorial.jpg",
  },
  {
    name: "Nelson Mandela Bay Science & Technology Centre",
    kind: "Learning & discovery",
    tag: "Learning",
    desc: "Explore educational activities in science, technology and mathematics.",
    img: "/images/science-centre.jpg",
  },
  {
    name: "Groendal Nature Reserve",
    kind: "Nature & outdoors",
    tag: "Nature",
    desc: "Enjoy a nature-based outing in the Groot Winterhoek mountain range, around 19 km from Kariega.",
    img: "/images/groendal.jpg",
  },
];

export const experiences = [
  [
    "Heritage & History",
    "Discover the stories, places and people that have shaped Kariega.",
    "/images/heritage.jpg",
  ],
  [
    "Motoring & Innovation",
    "Explore automotive heritage and opportunities for curious minds.",
    "/images/motoring.jpg",
  ],
  [
    "Nature & Outdoors",
    "Plan an outdoor escape around the natural landscapes of Kariega.",
    "/images/groendal.jpg",
  ],
];

export const whatsappLink = (subject = "a Kariega tour") =>
  `https://wa.me/${CONTACT.whatsapp}?text=${encodeURIComponent(
    `Hello, I am interested in ${subject}. Please share information about arrangements and pricing.`,
  )}`;

export const enquiryOptions = [
  ...places.map((place) => place.name),
  ...experiences.map(([title]) => title),
];
