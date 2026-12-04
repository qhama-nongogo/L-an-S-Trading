import React, { useState } from "react";
import { useSearchParams } from "react-router-dom";
import { CONTACT, enquiryOptions, whatsappLink } from "../data.js";

export default function Contact() {
  const [params] = useSearchParams();
  const initial = params.get("interest") || "";
  const [selectedPlace, setSelectedPlace] = useState(
    enquiryOptions.includes(initial) ? initial : "",
  );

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

  const subject = selectedPlace || "a Kariega tour";

  return (
    <section className="contact">
      <div className="contact-inner">
        <div>
          <label>LET&apos;S START A CONVERSATION</label>
          <h1>
            Your Kariega story
            <br />
            <i>starts here.</i>
          </h1>
          <p>
            Have a place in mind or need help planning? Contact L &amp; S Tours and
            let&apos;s talk about your visit.
          </p>
          <small>PHONE / WHATSAPP</small>
          <a className="contact-link" href={whatsappLink(subject)} target="_blank" rel="noreferrer">
            {CONTACT.phoneDisplay} ↗
          </a>
          <small>EMAIL</small>
          <a className="contact-link" href={`mailto:${CONTACT.email}`}>
            {CONTACT.email}
          </a>
        </div>

        <form onSubmit={sendEmail}>
          <h2>Send an enquiry</h2>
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
            <select value={selectedPlace} onChange={(event) => setSelectedPlace(event.target.value)}>
              <option value="">I&apos;m open to suggestions</option>
              {enquiryOptions.map((name) => (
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
            This opens your email application. It does not store an enquiry or confirm a booking.
          </small>
        </form>
      </div>
    </section>
  );
}
