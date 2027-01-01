# Biltmore Insurance Group website

The website for biltmoreinsurancegroup.com. It is a plain static site with no build step on the hosting side.

## What is in here

| Path | What it is |
|---|---|
| `site/` | The published website. Cloudflare Pages serves this folder as it is. |
| `site/index.html` | The whole site in one page. Generated, so do not edit it by hand. |
| `site/_redirects` | Sends addresses from the previous site to the matching part of this one. |
| `site/_headers` | Security headers, and keeps the `pages.dev` preview address out of search results. |
| `content.py` | Every business detail and all cover wording: phone, email, address, ABN, licensee, hours. |
| `styles.css` | The design, following the Biltmore brand book. |
| `visits.js` | Counts visits with PostHog: no cookies, nothing from the enquiry form, no recordings. `build.py` copies it into `site/`. |
| `google-tag.js` | The Google Ads tag, set to use no advertising cookies and send no customer details. It matches section 9 of the privacy policy, so change both together. `build.py` copies it into `site/`. |
| `lead-chat.js`, `chat-setup.js` | The guided chat. Its answers are `QUESTIONS` in `content.py`; which ones it offers is `CHAT_TOPICS`. Its questions and look are in `chat-setup.js`. |
| `enquiry-form.js` | The step-by-step enquiry form. Its choices are `FORM_COVERS`, `FORM_NEEDS` and `FORM_WHEN` in `content.py`. The form and the chat both send to the n8n workflow "Biltmore - Website chat enquiries", which emails enquiries@biltmoreinsurancegroup.com. |
| `build.py` | Puts the content, design and fonts together into `site/index.html`. |
| `fonts/` | Cormorant Garamond and Inter, the two brand typefaces (both open licence). |

## Making a change

1. Edit `content.py` (wording and details) or `styles.css` (design).
2. Run `python3 build.py`.
3. Commit and push to `main`. Cloudflare publishes the change within a minute or two.

## Cloudflare Pages settings

- Production branch: `main`
- Framework preset: none
- Build command: leave blank
- Build output directory: `site`

## Before the domain is pointed here

The footer and About page name the licensees the business acts under. Check those lines in `content.py` are current before attaching `biltmoreinsurancegroup.com` to the Pages project.
