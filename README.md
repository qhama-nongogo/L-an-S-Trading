# L & S Tours — Kariega website

A responsive React + Vite enquiry website for a local tour operator in Kariega, Eastern Cape.

## Run locally

1. Install Node.js (LTS) if it is not already installed.
2. Open a terminal in this project folder.
3. Run:

   ```bash
   npm install
   npm run dev
   ```

4. Open the local URL shown by Vite (usually `http://localhost:5173`).

To create a production build:

```bash
npm run build
```

## Before publishing

Open `src/App.jsx` and update the `CONTACT` object near the top:

- `whatsapp`: the owner's South African number in international digits-only format, e.g. `27821234567`.
- `email`: the owner's real enquiry email address.
- `phoneDisplay`: the phone number as it should appear on the website.

The enquiry form uses `mailto:`. It opens the visitor's email application and does not store enquiries in a database. WhatsApp links open a chat with the operator.

The website is an enquiry and marketing site, not an online ticketing platform. L & S Tours is presented as an independent tour organiser and does not claim to own the listed attractions. Confirm venue access, operating hours, admission fees and booking requirements directly with each attraction before promising a visit.

The current attraction photographs are illustrative remote images. Replace them with photographs the business has permission to use before publishing. Check each attraction description and all visit details with the relevant venue.
