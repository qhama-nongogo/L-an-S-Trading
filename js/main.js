const toggle = document.querySelector(".nav-toggle");
const nav = document.querySelector(".nav");

if (toggle && nav) {
  toggle.addEventListener("click", () => {
    const open = nav.classList.toggle("is-open");
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
  });
}

function bindMailForm(form) {
  const notice = form.parentElement.querySelector(".notice");
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const data = new FormData(form);
    const lines = [];
    for (const [name, value] of data.entries()) {
      const text = String(value).trim();
      if (!text) continue;
      const label = name.replaceAll("-", " ");
      lines.push(`${label}: ${text}`);
    }
    const subject = form.dataset.subject || "Website enquiry";
    const body = lines.join("\n");
    const href = `mailto:info@lstrading.co.za?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
    if (notice) {
      notice.hidden = false;
      const copy = notice.querySelector("pre");
      if (copy) copy.textContent = body;
    }
    window.location.href = href;
  });
}

document.querySelectorAll("form[data-mail]").forEach(bindMailForm);
