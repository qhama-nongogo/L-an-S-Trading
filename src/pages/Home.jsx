import React from "react";
import { Link } from "react-router-dom";
import { experiences, slogan } from "../data.js";

const paths = [
  ["/places", "Places", "Museums, memorials and the nature reserve."],
  ["/about", "About", "How a visit with L & S Tours is arranged."],
  ["/contact", "Contact", "Tell us the date, the group and what you want to see."],
];

export default function Home() {
  return (
    <>
      <section className="hero">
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
            <span className="hero-actions">
              <a className="btn gold" href="#experiences">
                Explore experiences <b>→</b>
              </a>
              <Link className="plain" to="/contact">
                Contact the tour operator ↗
              </Link>
            </span>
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
          <div className="home-links">
            {paths.map(([to, title, text]) => (
              <Link key={to} to={to}>
                <h3>{title}</h3>
                <p>{text}</p>
              </Link>
            ))}
          </div>
        </div>
      </section>

      <section className="band" id="experiences">
        <div className="wrap band-inner">
          <label>02 / FIND YOUR KIND OF JOURNEY</label>
          <h2>
            Experiences to <i>remember.</i>
          </h2>
          <p className="section-copy">
            Start with what interests you. Each interest has its own enquiry, so you
            can tell the operator exactly what you want to explore.
          </p>
          <div className="tiles">
            {experiences.map(([title, description, image]) => (
              <article className="tile" key={title}>
                <img src={image} alt="" />
                <div>
                  <small>TOUR INTEREST</small>
                  <h3>{title}</h3>
                  <p>{description}</p>
                  <Link to={`/contact?interest=${encodeURIComponent(title)}`}>
                    Enquire about this ↗
                  </Link>
                </div>
              </article>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
