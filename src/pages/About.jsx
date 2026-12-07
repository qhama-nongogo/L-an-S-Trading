import React from "react";
import { Link } from "react-router-dom";

const steps = [
  ["01", "Choose your interest", "Browse the experiences on the home page and the places on their own page."],
  ["02", "Contact the operator", "Tell us your preferred date, group size and what you would like to explore."],
  ["03", "Confirm the details", "Discuss availability, pricing, access and arrangements before confirming."],
];

export default function About() {
  return (
    <>
      <section className="about">
        <div className="about-img" role="img" aria-label="Natural landscape near Kariega" />
        <div>
          <label>YOUR LOCAL TOUR CONNECTION</label>
          <h1>
            A simpler way
            <br />
            to <i>explore.</i>
          </h1>
          <p>
            Planning a visit should feel simple. Tell us what you would like to see,
            who is coming and when you are thinking of visiting. We will talk through
            the possibilities and arrangements with you.
          </p>
          <Link className="btn outline" to="/contact">
            Let&apos;s plan your visit →
          </Link>
        </div>
      </section>

      <section className="wrap how">
        <label>YOUR VISIT, MADE SIMPLE</label>
        <h2>
          Three steps to get <i>started.</i>
        </h2>
        <div className="steps">
          {steps.map(([number, title, description]) => (
            <article key={number}>
              <b>{number}</b>
              <h3>{title}</h3>
              <p>{description}</p>
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
