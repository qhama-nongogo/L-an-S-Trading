import React from "react";
import { Link } from "react-router-dom";
import { experiences } from "../data.js";

export default function Experiences() {
  return (
    <>
      <section className="page-hero">
        <label>EXPERIENCES</label>
        <h1>
          Experiences to <i>remember.</i>
        </h1>
        <p>
          Start with what interests you. Each interest has its own enquiry, so you
          can tell the operator exactly what you want to explore.
        </p>
      </section>
      <section className="band">
        <div className="wrap band-inner">
          <div className="tiles">
            {experiences.map(([title, description, image]) => (
              <article className="tile" key={title}>
                <img src={image} alt="" loading="lazy" />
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
