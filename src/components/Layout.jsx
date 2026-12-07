import React, { useEffect, useState } from "react";
import { Link, NavLink, Outlet, useLocation } from "react-router-dom";
import { slogan, whatsappLink } from "../data.js";

const navigation = [
  ["/#experiences", "Experiences"],
  ["/places", "Places to explore"],
  ["/about", "About"],
  ["/contact", "Contact"],
];

export default function Layout() {
  const [menuOpen, setMenuOpen] = useState(false);
  const location = useLocation();

  useEffect(() => {
    if (!location.hash) return;
    const section = document.getElementById(location.hash.slice(1));
    if (section) section.scrollIntoView({ behavior: "smooth" });
  }, [location]);

  return (
    <>
      <header className="header">
        <Link className="logo" to="/" aria-label="L and S Tours home" onClick={() => setMenuOpen(false)}>
          <b>LS</b>
          <span>
            L &amp; S TOURS
            <small>KARIEGA · EASTERN CAPE</small>
          </span>
        </Link>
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
          {navigation.map(([to, label]) =>
            to.startsWith("/#") ? (
              <a key={to} href={to} onClick={() => setMenuOpen(false)}>
                {label}
              </a>
            ) : (
              <NavLink key={to} to={to} onClick={() => setMenuOpen(false)}>
                {label}
              </NavLink>
            ),
          )}
        </nav>
      </header>

      <main>
        <Outlet />
      </main>

      <footer>
        <Link className="logo footer-logo" to="/">
          <b>LS</b>
          <span>
            L &amp; S TOURS
            <small>KARIEGA · EASTERN CAPE</small>
          </span>
        </Link>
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
