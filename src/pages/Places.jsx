import React from "react";
import { Link } from "react-router-dom";
import { places } from "../data.js";

export default function Places() {
  return (
    <>
      <section className="page-hero">
        <label>PLACES</label>
        <h1>
          Find a place that <i>speaks to you.</i>
        </h1>
        <p>
          Attractions and areas in and around Kariega. Open a place, then contact
          the operator to discuss access, timings and arrangements.
        </p>
      </section>
      <section className="wrap places-section">
        <div className="places-grid">
          {places.map((place) => (
            <article className="place" key={place.name}>
              {place.img ? (
                <div className="photo">
                  <img src={place.img} alt={place.name} />
                </div>
              ) : null}
              <small>
                {place.tag} · {place.kind}
              </small>
              <h3>{place.name}</h3>
              <p>{place.desc}</p>
              <Link to={`/contact?interest=${encodeURIComponent(place.name)}`}>
                Ask about visiting ↗
              </Link>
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
    </>
  );
}
