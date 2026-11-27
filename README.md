# Maharef Studio — Ramadan Destinations

Static website for Maharef Studio, with a client portal behind a code. No build step and no server code: plain HTML, CSS and JavaScript.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The website, including the client-portal gate |
| `portal.json` | The client portal (Iqraa Ramadan Festival proposal), encrypted with the access code |
| `fonts/` | The Year of the Camel (100–800) and PP Editorial New Bold |
| `tools/encrypt-portal.py` | Re-encrypts a portal page into `portal.json` |

## Publishing on GitHub Pages

1. Push this folder to a repository.
2. In the repository, go to **Settings → Pages**, set the source to the `main` branch and the root folder, and save.
3. The site appears at `https://<user>.github.io/<repo>/`.

The site must be served over **HTTPS** (GitHub Pages is), because the portal uses the browser's Web Crypto API, which only works on secure pages. Opening `index.html` straight from your disk also won't open the portal, because browsers block `fetch()` of local files. To test locally, run `python3 -m http.server` in this folder and open `http://localhost:8000`.

## How the client portal works

The portal page is encrypted with AES-256-GCM, using a key derived from the access code (PBKDF2-SHA256, 310,000 iterations). When a client enters the code, the browser decrypts `portal.json` and shows the portal. The code itself is never stored anywhere in the site.

**Limit:** anyone can download `portal.json` from a public site. A four-digit code has only 10,000 combinations, so a determined person can try them all. For anything confidential, use a longer passphrase. The gate only accepts four digits, so changing to a passphrase also needs a small edit to the input in `index.html`.

### Changing the portal or its code

Keep the readable portal page (`portal-source.html`) **outside** this repository, then run:

```
pip install cryptography
python3 tools/encrypt-portal.py portal-source.html portal.json
```

The script asks for the code and writes a new `portal.json`. Commit only `portal.json`.

## The enquiry form

The enquiry form is not connected to an inbox. It shows a thank-you message and sends nothing. To receive enquiries, connect it to a form service (for example Formspree or Netlify Forms) or to your own endpoint.

## Fonts

The Year of the Camel and PP Editorial New are commercial typefaces. Check that your licences allow web use and redistribution. If the repository is public, the font files can be downloaded by anyone.
