"""Builds the Biltmore Insurance Group site: run `python3 build.py` after editing content.py, pages.py or styles.css."""
import hashlib
import html
import json
import pathlib
import re
import shutil

from pages import EXTRA, GUIDES, IMAGES
from content import (FIRM, COVER_GROUPS, STEPS, CLAIM_STEPS, CLAIM_READY,
                     CLAIM_MEANTIME, STATES, QUESTIONS, ENQUIRY_TYPES, SHOW_LIFE)

ROOT = pathlib.Path(__file__).parent
e = html.escape
F = {k: e(v) for k, v in FIRM.items()}

LICENCE_SENTENCE = (
    f"{F['company']} (ABN {F['abn']}) is a corporate authorised representative, No. {F['ar_company']}, "
    f"of {F['licensee']} (ABN {F['licensee_abn']}), which holds Australian Financial Services Licence No. {F['afsl']}."
)
LICENCE_PERSON = (
    f"Evan Misra is an authorised representative, No. {F['ar_person']}, of the same licensee. "
    "The authorisation covers general insurance products."
)
LIFE_SENTENCE = (
    f"Life insurance is separate from general insurance. It is arranged through {F['life_licensee']} (ABN {F['life_licensee_abn']}), "
    f"which holds Australian Financial Services Licence No. {F['life_afsl']}."
) if SHOW_LIFE else ""
LIFE_LICENCE_PARA = (
    f"<p>{LIFE_SENTENCE} You receive that licensee&rsquo;s "
    "Financial Services Guide before any life insurance advice is given.</p>"
) if SHOW_LIFE else ""
LIFE_SPEC = [("Life licensee", f"{F['life_licensee']}<br>AFS licence No. {F['life_afsl']}")] if SHOW_LIFE else []
LIFE_ANSWER = f" {LIFE_SENTENCE}" if SHOW_LIFE else ""
LIFE_COVER = ' Life insurance is arranged through Oasis Insurance Pty Ltd under its own licence.' if SHOW_LIFE else ""
LIFE_TERMS = "Life insurance products are issued by life insurance companies. " if SHOW_LIFE else ""
GENERAL_WARNING = (
    "The information on this website is general in nature. It does not take into account your objectives, "
    "financial situation or needs. Before deciding about any insurance product, consider whether it is appropriate "
    "for you and read the relevant Product Disclosure Statement (PDS) and Target Market Determination (TMD). "
    "Insurance cover is subject to the terms, conditions and exclusions of the policy."
)

PHONE_LINK = f'<a href="{F["phone_href"]}">{F["phone"]}</a>'
EMAIL_LINK = f'<a href="mailto:{F["email"]}">{F["email"].replace("@", "@<wbr>")}</a>'
BOOK = f'href="{F["booking"]}" target="_blank" rel="noopener"'


def text(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def spec(rows):
    return '<dl class="spec">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def steps(items):
    return '<ol class="steps">' + "".join(
        f"<li><div><h3>{e(t)}</h3><p>{e(b)}</p></div></li>" for t, b in items) + "</ol>"


# ---------- shared chrome ----------
NAV = [("services", "Cover"), ("claims", "Claims"), ("guides", "Guides"), ("about", "About"), ("faq", "Questions"), ("contact", "Contact")]

header = f"""
<a class="skip" href="#main">Skip to content</a>
<header class="top on-dark brand" id="brand">
  <div class="wrap brand__in">
    <a class="brand__logo" href="/" aria-label="{F['name']}, home"><img src="/assets/logo-horizontal-white.svg" width="309" height="96" loading="lazy" alt="Biltmore Insurance. Protection &amp; Peace of Mind"></a>
    <p class="brand__side"><span>{F['hours']}</span> <a class="brand__phone" href="{F['phone_href']}">{F['phone']}</a></p>
  </div>
</header>
<div class="bar on-dark" id="bar">
  <div class="wrap bar__in">
    <a class="bar__crest" href="/" aria-label="{F['name']}, home"><img src="/assets/crest-small.webp" width="43" height="48" alt="Biltmore Insurance"></a>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>{''.join(f'<li><a href="/{i}" data-nav="{i}">{t}</a></li>' for i, t in NAV)}<li class="nav__cta"><a href="/contact#enquiry">Request a quotation</a></li><li class="nav__cta"><a href="https://partners.biltmoreinsurancegroup.com/">Partner login</a></li></ul>
    </nav>
    <a class="bar__phone" href="{F['phone_href']}">{F['phone']}</a>
    <a class="bar__cta bar__cta--partner" href="https://partners.biltmoreinsurancegroup.com/">Partner login</a>
    <a class="bar__cta" href="/contact#enquiry">Request a quotation</a>
    <button class="menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
  </div>
</div>
"""

# ---------- home ----------
def picture(name, cls="", eager=False, sizes="(max-width:64rem) 92vw, 46vw"):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img class="{cls}" src="/assets/img/{name}.webp" srcset="/assets/img/{name}-720.webp 720w, /assets/img/{name}.webp 1440w" '
            f'sizes="{sizes}" width="1440" height="810" alt="{e(IMAGES[name])}" decoding="async" {load}>')


def guide_card(g, tag="h2", sizes="(max-width:52rem) 92vw, 46vw"):
    return (f'<li><a class="guide" href="/guides/{g[0]}"><span class="guide__img">{picture(g[5], sizes=sizes)}</span>'
            f'<{tag}>{e(g[2])}</{tag}><p>{e(g[4])}</p></a></li>')


HOME_GUIDES = "".join(guide_card(g, "h3", "(max-width:52rem) 92vw, 30vw") for k in
                      ("public-liability-or-professional-indemnity", "certificate-of-currency", "underinsurance")
                      for g in GUIDES if g[0] == k)

sched_rows = ""
for label, key, items in COVER_GROUPS:
    sched_rows += f'<h3 class="sched__group">{e(label)}</h3><ul>'
    for slug, name, short, *_ in items:
        sched_rows += (f'<li><a class="sched__row" href="/services/{slug}"><span class="sched__name">{e(name)}</span>'
                       f'<span class="sched__inc">{e(short)}</span><span class="sched__go">Details</span></a></li>')
    sched_rows += "</ul>"

HOME_PICTURE = ('<img src="/assets/img/sydney.webp" srcset="/assets/img/sydney-720.webp 720w, /assets/img/sydney.webp 1440w" sizes="100vw" '
                f'width="1440" height="810" alt="{e(IMAGES["sydney"])}" loading="lazy" decoding="async">')
home = f"""
<section id="home">
  <div class="top on-dark">
    <div class="hero">
      <img class="hero__mark" src="/assets/crest.svg" width="576" height="642" alt="" aria-hidden="true" loading="lazy" decoding="async">
      <div class="wrap">
        <div class="frame"><i></i><i></i><i></i><i></i>
          <div class="hero__grid">
            <div>
              <p class="pre">Insurance brokers, Sydney</p>
              <h1>Insurance arranged with care, and looked after once it is in place.</h1>
              <p class="lede">{F['name']} is a Sydney brokerage. We arrange general insurance for businesses and private clients across Australia, and we remain your point of contact at renewal and when you need to claim.</p>
              <div class="actions">
                <a class="btn btn--gold" href="/contact#enquiry">Request a quotation</a>
                <a class="btn btn--line" {BOOK}>Book a 30-minute call</a>
              </div>
            </div>
            {spec([("Office", f"{F['street']}<br>{F['locality']}"), ("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Hours", F['hours']), ("Clients", "Businesses and individuals in every state and territory")])}
          </div>
        </div>
      </div>
    </div>
  </div>

  <div class="band">
    <div class="wrap">
      <div class="sched-head">
        <div>
          <p class="pre">Schedule of cover</p>
          <h2>What we arrange.</h2>
        </div>
        <p class="soft">These are the industries and classes of cover we arrange. Each line opens a fuller description of what the cover usually includes and who it is arranged for.</p>
      </div>
      {sched_rows}
    </div>
  </div>

  <div class="band band--paper" id="how-we-work">
    <div class="wrap split">
      <div class="split__head">
        <p class="pre">How we work</p>
        <h2>From the first conversation to renewal.</h2>
        <p class="soft">A broker acts for you. We put your risk in front of insurers, explain what comes back and stay involved after the policy is placed.</p>
      </div>
      {steps(STEPS)}
    </div>
  </div>

  <div class="wide">{HOME_PICTURE}</div>
  <div class="band band--midnight on-dark promise">
    <div class="wrap">
      <div class="orn" aria-hidden="true"><i></i></div>
      <blockquote>We do not sell policies. We extend a considered promise, that what you have built will be looked after, by people who treat it as their own.</blockquote>
      <p class="promise__line">Protection &amp; Peace of Mind</p>
    </div>
  </div>

  <div class="band">
    <div class="wrap pair">
      <div>
        <p class="pre">Claims</p>
        <h2>When something happens.</h2>
        <p>Tell us as soon as you can. We help you lodge the claim, deal with the insurer on your behalf and keep you informed until it is settled.</p>
        {spec([("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Out of hours", "Call the insurer&rsquo;s claims number on your policy schedule, then tell us"), ("Who decides", "The insurer. Our part is to see that your claim is properly put")])}
        <a class="textlink" href="/claims">How to make a claim</a>
      </div>
      <div>
        <p class="pre">The firm</p>
        <h2>A Sydney brokerage acting for clients across Australia.</h2>
        <p>{F['name']} is led by {F['principal']}, {F['principal_title']}. We arrange cover as an authorised representative of an Australian Financial Services licensee.</p>
        {spec([("Company", F['company']), ("ABN", F['abn']), ("Authorised rep.", f"No. {F['ar_company']}"), ("Licensee", f"{F['licensee']}, AFSL {F['afsl']}")])}
        <a class="textlink" href="/about">About the firm</a>
      </div>
    </div>
  </div>

  <div class="band band--paper">
    <div class="wrap">
      <div class="sched-head">
        <div><p class="pre">Guides</p><h2>Insurance, explained plainly.</h2></div>
        <p class="soft">Short guides to the terms and documents clients ask about most. <a href="/guides">See all guides</a></p>
      </div>
      <ul class="guides guides--three">{HOME_GUIDES}</ul>
    </div>
  </div>

  <div class="band">
    <div class="wrap">
      <div class="frame frame--light"><i></i><i></i><i></i><i></i>
        <div class="reach">
          <div>
            <p class="pre">Contact</p>
            <h2>Speak with a broker.</h2>
            <a class="reach__phone" href="{F['phone_href']}">{F['phone']}</a>
          </div>
          <div>
            {spec([("Hours", F['hours']), ("Email", EMAIL_LINK), ("Office", f"{F['street']}, {F['locality']}")])}
            <div class="actions">
              <a class="btn btn--ink" href="/contact#enquiry">Request a quotation</a>
              <a class="btn btn--outline" {BOOK}>Book a 30-minute call</a>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>
"""


def viewhead(pre, title, lede, more=""):
    cls = "wrap viewhead viewhead--more" if more else "wrap viewhead"
    extra = f'<div class="viewhead__more">{more}</div>' if more else ""
    return f"""<div class="top on-dark"><div class="{cls}">
    <div><p class="pre">{pre}</p><h1>{title}</h1></div>
    <div><p class="lede">{lede}</p>{extra}</div></div></div>"""


# ---------- cover ----------
NAMES = {c[0]: c[1] for g in COVER_GROUPS for c in g[2]}
GROUP_ID = {"industry": "by-industry", "class": "by-class", "personal": "personal-cover"}


def pagehead(trail, pre, title, lede, img, actions=""):
    """Midnight opening for cover pages and guides: breadcrumb, title, standfirst and one photograph."""
    crumbs = "".join(f'<li><a href="{u}">{e(n)}</a></li>' for n, u in trail[:-1]) + f'<li aria-current="page">{e(trail[-1][0])}</li>'
    return f"""<div class="top on-dark"><div class="wrap pagehead">
    <div><nav class="crumbs" aria-label="Breadcrumb"><ol>{crumbs}</ol></nav>
    <p class="pre">{e(pre)}</p><h1>{e(title)}</h1><p class="lede">{e(lede)}</p>{actions}</div>
    <div class="pagehead__img">{picture(img, eager=True)}</div></div></div>"""


def related(slugs, heading="Related cover"):
    rows = "".join(f'<li><a class="sched__row" href="/services/{s}"><span class="sched__name">{e(NAMES[s])}</span>'
                   f'<span class="sched__inc">{e(SHORT[s])}</span><span class="sched__go" aria-hidden="true">Details</span></a></li>' for s in slugs if s in NAMES)
    return f'<h2 class="sched__group">{e(heading)}</h2><ul>{rows}</ul>'


SHORT = {c[0]: c[2] for g in COVER_GROUPS for c in g[2]}
GUIDE_FOR = {}
for g_slug, g_name, _h, _t, _d, _i, g_stand, _b, g_rel in GUIDES:
    for s in g_rel:
        GUIDE_FOR.setdefault(s, []).append((g_slug, g_name))

jump = ""
entries = ""
for label, key, items in COVER_GROUPS:
    jump += f'<a href="#{GROUP_ID[key]}">{e(label)}</a>'
    entries += f'<h2 class="sched__group" id="{GROUP_ID[key]}">{e(label)}</h2><ul>'
    for slug, name, short, who, *_ in items:
        entries += (f'<li><a class="sched__row" href="/services/{slug}"><span class="sched__name">{e(name)}</span>'
                    f'<span class="sched__inc">{e(who)}</span><span class="sched__go" aria-hidden="true">Details</span></a></li>')
    entries += "</ul>"

cover = f"""
<section>
  {viewhead("Schedule of cover", "Insurance cover we arrange.", "Choose an industry or a class of cover for what it usually includes, what is commonly left out and what insurers will ask.", f'<div class="jump">{jump}</div>')}
  <div class="band"><div class="wrap">
    {entries}
    <p class="soft after">These descriptions are a general guide. What a policy covers is set out in its wording and schedule, and insurers differ.</p>
  </div></div>
</section>
"""


def ruled(items):
    return '<ul class="ruled">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


def cover_page(slug, name, short, who, summary, incl, note):
    x = EXTRA[slug]
    life = slug == "life-insurance"
    dl = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in incl)
    qa = "".join(f"<div><dt>{e(q)}</dt><dd><p>{e(a)}</p></dd></div>" for q, a in x["faq"])
    reading = "".join(f'<li><a href="/guides/{s}">{e(n)}</a></li>' for s, n in GUIDE_FOR.get(slug, []))
    reading = f'<h2>Further reading</h2><ul class="ruled">{reading}</ul>' if reading else ""
    actions = f"""<div class="actions"><a class="btn btn--gold" href="/contact?cover={slug}#enquiry">Ask about this cover</a>
      <a class="btn btn--line" {BOOK}>Book a 30-minute call</a></div>"""
    return f"""
<article>
  {pagehead([("Home", "/"), ("Cover", "/services"), (name, "")], "Cover", x["h1"], summary, x["img"], actions)}
  <div class="band"><div class="wrap split">
    <div><h2>What it usually includes</h2>
      <p class="who">Arranged for: {e(who[0].lower() + who[1:])}</p>
      <div class="note"><h3>{"About life insurance advice" if life else "Worth knowing"}</h3><p>{e(note)}</p></div></div>
    <dl class="incl">{dl}</dl>
  </div></div>
  <div class="band band--paper"><div class="wrap lists">
    <div class="aside"><h2>What insurers will ask</h2>{ruled(x["ask"])}</div>
    <div class="aside"><h2>What is commonly left out</h2>{ruled(x["out"])}
      <p>These are examples and not a full list. The policy wording sets out every exclusion, and insurers differ.</p></div>
  </div></div>
  <div class="band"><div class="wrap">
    <h2>Questions about this cover</h2>
    <dl class="rows rows--after">{qa}</dl>
  </div></div>
  <div class="band band--paper"><div class="wrap">
    {related(x["rel"])}
    <div class="aside reading">{reading}</div>
    <p class="soft after">{GENERAL_WARNING}</p>
  </div></div>
</article>
"""


# ---------- guides ----------
guide_rows = "".join(guide_card(g) for g in GUIDES)
guides = f"""
<section>
  {viewhead("Guides", "Insurance, explained plainly.", "Short guides to the terms and documents that clients ask us about most. They are general information, and each one can be read in a few minutes.")}
  <div class="band"><div class="wrap"><ul class="guides">{guide_rows}</ul></div></div>
</section>
"""


def contents(body):
    """Give each heading an id and return the body with a linked list of its sections."""
    found = []

    def mark(m):
        label = text(m[1])
        key = re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")
        found.append((key, label))
        return f'<h2 id="{key}">{m[1]}</h2>'

    body = re.sub(r"<h2>(.*?)</h2>", mark, body)
    links = "".join(f'<li><a href="#{k}">{e(t)}</a></li>' for k, t in found)
    return body, f'<nav class="toc" aria-label="On this page"><h2 class="toc__h">On this page</h2><ul>{links}</ul></nav>'


def guide_page(slug, name, h1, _t, _d, img, stand, body, rel):
    body, toc = contents(body)
    return f"""
<article>
  {pagehead([("Home", "/"), ("Guides", "/guides"), (name, "")], "Guide", h1, stand, img)}
  <div class="band"><div class="wrap guide-grid">{toc}<div class="legal guide-body">
    {body}
    <p class="legal__date guide-note">Published December 2026 by {F['name']}. {GENERAL_WARNING} It is not legal advice.</p>
  </div></div></div>
  <div class="band band--paper"><div class="wrap">{related(rel)}
    <div class="actions"><a class="btn btn--ink" href="/contact#enquiry">Request a quotation</a>
    <a class="btn btn--outline" href="/guides">All guides</a></div></div></div>
</article>
"""


# ---------- claims ----------
claims = f"""
<section id="claims">
  {viewhead("Claims", "Making an insurance claim.", "Tell us as soon as something happens. Early notice protects your position under the policy and lets us start work with the insurer straight away.", spec([("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Hours", F['hours'])]) + '<p class="soft">If the matter is urgent and the office is closed, call the insurer&rsquo;s claims number shown on your policy schedule, then tell us as soon as you can.</p>')}
  <div class="band"><div class="wrap">
    <div class="split">
      <div>
        <h2 class="pre">The process</h2>
        {steps(CLAIM_STEPS)}
      </div>
      <div class="aside">
        <h2>What to have ready</h2>
        <ul class="ruled">{''.join(f'<li>{e(x)}</li>' for x in CLAIM_READY)}</ul>
        <h2>In the meantime</h2>
        <ul class="ruled">{''.join(f'<li>{e(x)}</li>' for x in CLAIM_MEANTIME)}</ul>
        <p>The insurer decides whether a claim is paid and how much. Our role is to present your claim properly and to press for a fair and prompt decision. If you are unhappy with an outcome, we will explain your options, including the insurer&rsquo;s internal dispute process and the Australian Financial Complaints Authority.</p>
      </div>
    </div>
  </div></div>
</section>
"""

# ---------- about ----------
about = f"""
<section id="about">
  {viewhead("The firm", "A Sydney insurance brokerage.", f"{F['name']} is an insurance brokerage based in Sydney. We arrange general insurance for businesses and private clients in every Australian state and territory.")}
  <div class="band"><div class="wrap rows">
    <section>
      <h2>What we do</h2>
      <div>
        <p>We act for our clients. That means understanding what you do, approaching insurers on your behalf, explaining what each quotation covers and what it leaves out, and staying involved after the policy is placed.</p>
        <p>Most of our clients are small and medium businesses: trades, transport operators, venues and shops, professional firms, manufacturers, farms and practices. We also act for individuals and families.</p>
        <a class="textlink" href="/services">See the cover we arrange</a>
      </div>
    </section>
    <section>
      <h2>Who you will deal with</h2>
      <div>
        <p>{F['principal']} is the {F['principal_title']} of {F['name']}. Evan holds a Bachelor of Commerce in Finance and Econometrics from the University of Sydney.</p>
      </div>
    </section>
    <section id="licence">
      <h2>How we are licensed</h2>
      <div>
        <p>{LICENCE_SENTENCE} {LICENCE_PERSON}</p>
        {LIFE_LICENCE_PARA}
        {spec([("Company", F['company']), ("ABN", F['abn']), ("ACN", F['acn']), ("Authorised rep.", f"No. {F['ar_company']} (company)<br>No. {F['ar_person']} (Evan Misra)"), ("Licensee", F['licensee']), ("AFS licence", f"No. {F['afsl']}")] + LIFE_SPEC)}
      </div>
    </section>
    <section>
      <h2>How we are paid</h2>
      <div>
        <p>We are usually paid a commission by the insurer when a policy is placed. Where we charge a broker fee, we tell you the amount before you decide to proceed.</p>
      </div>
    </section>
    <section>
      <h2>Where we work</h2>
      <div>
        <p>Our office is at {F['street']}, Sydney. Most of our work is done by phone, video and email, and we act for clients in {STATES}.</p>
      </div>
    </section>
    <section id="complaints">
      <h2>Complaints</h2>
      <div>
        <p>If something has gone wrong, please tell us. Call {PHONE_LINK} or write to {EMAIL_LINK}. We will acknowledge your complaint promptly and give you a written response within 30 days.</p>
        <p>If we cannot resolve the matter to your satisfaction, you may refer it to the Australian Financial Complaints Authority (AFCA), which provides free and independent dispute resolution.</p>
        {spec([("AFCA website", '<a href="https://www.afca.org.au" target="_blank" rel="noopener">afca.org.au</a>'), ("Telephone", "1800 931 678"), ("Post", "GPO Box 3, Melbourne VIC 3001")])}
      </div>
    </section>
  </div></div>
</section>
"""

# ---------- questions ----------
qa = ""
for q, a in QUESTIONS:
    a = a.format(booking=F['booking'], phone=F['phone'], licence_sentence=LICENCE_SENTENCE, life_sentence=LIFE_ANSWER, life_cover=LIFE_COVER)
    qa += f"<div><dt>{e(q)}</dt><dd><p>{a}</p></dd></div>"

questions = f"""
<section id="questions">
  {viewhead("Questions", "Questions about using a broker.", "Plain answers on how a brokerage works, what it costs and what we will need from you.")}
  <div class="band"><div class="wrap"><dl class="rows">{qa}</dl></div></div>
</section>
"""

# ---------- contact ----------
SLUG_OF = {v: k for k, v in NAMES.items()}
options = "".join(f'<option data-slug="{SLUG_OF.get(t, "")}">{e(t)}</option>' for t in ENQUIRY_TYPES)
contact = f"""
<section id="contact">
  {viewhead("Contact", "Contact a Sydney broker.", "Call, write or book a time. If you already hold a policy with us and need to claim, the Claims page sets out what to do.")}
  <div class="band"><div class="wrap contact">
    <div>
      {spec([("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Office", f"{F['street']}<br>{F['locality']}<br><span class='soft'>Meetings by appointment</span>"), ("Hours", F['hours']), ("Facebook", f'<a href="{F["facebook"]}" target="_blank" rel="noopener">Biltmore Insurance Group</a>')])}
      <div class="actions"><a class="btn btn--outline" {BOOK}>Book a 30-minute call</a></div>
    </div>
    <form class="form" id="enquiry" action="mailto:{F['email']}" method="post" enctype="text/plain">
      <h2>Request a quotation</h2>
      <p>Tell us a little about what you need to insure. We will come back to you to arrange a time to go through the detail.</p>
      <div class="fields">
        <div class="field"><label for="f-name">Full name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>
        <div class="field"><label for="f-email">Email address</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
        <div class="field"><label for="f-phone">Phone number (optional)</label><input id="f-phone" name="phone" type="tel" autocomplete="tel"></div>
        <div class="field"><label for="f-type">Type of cover</label><select id="f-type" name="cover" required><option value="">Choose one</option>{options}</select></div>
        <div class="field field--wide"><label for="f-msg">What would you like us to know? (optional)</label><textarea id="f-msg" name="message" rows="5"></textarea></div>
      </div>
      <div class="form__foot">
        <button class="btn btn--ink" type="submit">Email this request</button>
        <p>We use these details only to respond to your enquiry. See our <a href="/privacy-policy">privacy policy</a>.</p>
      </div>
      <p class="form__status" id="form-status" role="status" tabindex="-1" hidden>Your email program should now open with this request ready to send. If nothing opens, email {F['email']} or call {F['phone']}.</p>
    </form>
  </div></div>
</section>
"""


def ul(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


# ---------- privacy ----------
privacy = f"""
<section id="privacy">
  {viewhead("Legal", "Privacy policy.", "How we collect, use, disclose and protect personal information.")}
  <div class="band"><div class="wrap"><div class="legal">
    <p class="legal__date">Last updated December 2026</p>
    <p>{F['company']} (ABN {F['abn']}) (&ldquo;we&rdquo;, &ldquo;us&rdquo;, &ldquo;our&rdquo;) is an insurance brokerage arranging insurance for businesses and individuals. This policy explains how we manage personal information in accordance with the Privacy Act 1988 (Cth) and the Australian Privacy Principles. It applies to the personal information we collect, use, disclose and store in providing insurance broking services, including arranging and managing policies and assisting with claims.</p>

    <h2>1. What we collect</h2>
    <p>We collect the personal information needed to provide our services and meet our legal obligations. This may include:</p>
    {ul(["Your name, date of birth and contact details", "Business details, including ABN or ACN, industry and business structure", "Employment and occupation details", "Financial information, including assets, liabilities and income", "Details of the property and belongings to be insured", "Your insurance and claims history", "Payment and billing information"])}
    <h3>Sensitive information</h3>
    <p>Where it is needed for a particular product or claim, we may collect sensitive information such as health information, or criminal history relevant to an insurer&rsquo;s assessment of risk. We collect it only with your consent, unless the law requires or permits otherwise, and we tell you when it is required.</p>

    <h2>2. How we collect it</h2>
    <p>We collect personal information directly from you when you:</p>
    {ul(["Ask us for a quotation or advice", "Complete an application form or questionnaire", "Contact us by phone, by email or through this website", "Lodge or manage a claim", "Meet with us"])}
    <p style="margin-top:1em">We may also collect information from third parties, including:</p>
    {ul(["Insurers, underwriters and reinsurers", "Other insurance brokers and intermediaries", "Claims investigators, assessors and loss adjusters", "Medical practitioners, hospitals and health providers, with your consent", "Credit reporting bodies and financial institutions", "Government agencies and regulators", "Publicly available sources"])}

    <h2>3. Why we collect and use it</h2>
    <h3>Primary purposes</h3>
    {ul(["Providing insurance broking services and advice", "Assessing your insurance needs", "Obtaining quotations from insurers and underwriters on your behalf", "Arranging, managing and renewing policies", "Processing premium payments and billing", "Assisting with the lodgement, management and settlement of claims", "Communicating with you about your policies and our services"])}
    <h3>Secondary purposes</h3>
    {ul(["Improving our services", "Risk assessment and analysis", "Marketing our services, with your consent", "Training and quality assurance", "Internal administration"])}
    <h3>Legal obligations</h3>
    {ul(["Complying with insurance and financial services laws, including the Corporations Act 2001 (Cth)", "Preventing fraud, money laundering and other unlawful activity", "Responding to legal processes and lawful requests from government"])}

    <h2>4. Who we share it with</h2>
    <p>Arranging insurance requires us to share information with others. We may disclose personal information to:</p>
    <h3>Insurance industry participants</h3>
    {ul(["Insurers and underwriters, including Lloyd’s of London and overseas insurers", "Reinsurers and reinsurance brokers", "Other insurance brokers and intermediaries", "The Australian Financial Services licensees we act under", "Insurance reference bureaus and industry databases"])}
    <h3>Parties involved in a claim</h3>
    {ul(["Loss adjusters and claims investigators", "Assessors, valuers and surveyors", "Repairers, suppliers and service providers", "Medical practitioners, hospitals and health providers", "Legal representatives and professional advisers"])}
    <h3>Service providers</h3>
    {ul(["IT and cloud storage providers", "Payment processors and financial institutions", "Document management and records storage providers", "Marketing and communications providers", "Accountants, lawyers and auditors"])}
    <h3>Government and regulatory bodies</h3>
    {ul(["The Australian Securities and Investments Commission (ASIC)", "The Australian Financial Complaints Authority (AFCA)", "The Australian Transaction Reports and Analysis Centre (AUSTRAC)", "Law enforcement and other government agencies"])}
    <p style="margin-top:1em">We do not sell, rent or trade personal information to third parties for marketing.</p>

    <h2>5. Overseas disclosure</h2>
    <p>Some insurers and reinsurers we deal with are located overseas, including in the United Kingdom (particularly Lloyd&rsquo;s syndicates), the United States, the European Union and Singapore. When we disclose information overseas we take reasonable steps to ensure the recipient handles it consistently with the Australian Privacy Principles. You may not have the same rights of redress under the Privacy Act in respect of an overseas recipient.</p>

    <h2>6. Security and retention</h2>
    <p>We take reasonable steps to protect personal information from misuse, interference, loss and unauthorised access, modification or disclosure. These include:</p>
    {ul(["Secure IT systems with encryption and access controls", "Secure storage for paper records", "Staff training on privacy and data security", "Regular security review", "Confidentiality agreements with service providers"])}
    <p style="margin-top:1em">We keep personal information only for as long as it is needed for the purposes in this policy, or as the law requires. For insurance records this is typically seven years from the expiry of the policy or the settlement of a claim. Information that is no longer needed is securely destroyed or de-identified.</p>

    <h2>7. Your rights</h2>
    <h3>Access</h3>
    <p>You may ask for access to the personal information we hold about you. We will respond within 30 days unless an exception applies. We may charge a reasonable fee for providing access.</p>
    <h3>Correction</h3>
    <p>If you believe information we hold is inaccurate, out of date, incomplete or misleading, you may ask us to correct it. We will respond within 30 days.</p>
    <h3>Marketing</h3>
    <p>You may opt out of marketing communications at any time by contacting us or by using the unsubscribe link in our emails.</p>
    <h3>Complaints</h3>
    <p>If you are concerned about how we have handled your personal information, please contact us. We will investigate and respond within 30 days. If you are not satisfied with our response, you may complain to the Office of the Australian Information Commissioner at <a href="https://www.oaic.gov.au" target="_blank" rel="noopener">oaic.gov.au</a> or on 1300 363 992.</p>

    <h2>8. Your duty to insurers</h2>
    <p>When you apply for insurance or make a claim, the law requires you to give insurers accurate and complete information. Failing to do so may affect your cover or your claim. We explain how this duty applies to the policy you are arranging, but you are responsible for the accuracy of what you provide.</p>

    <h2>9. This website</h2>
    <p>Our website may collect information through cookies and similar technologies, through analytics tools that show us how the site is used, and through enquiry forms. You can control cookies in your browser settings. Disabling them may affect how the site works.</p>

    <h2>10. Changes to this policy</h2>
    <p>We may update this policy to reflect changes in our practices or in the law. The current version is published on this page with the date it was last updated.</p>

    <h2>11. Contact</h2>
    <p>For questions about this policy, to access or correct your information, or to make a complaint:</p>
    <p>{F['company']}<br>{F['street']}, {F['locality']}<br>{EMAIL_LINK}<br>{PHONE_LINK}</p>
  </div></div></div>
</section>
"""

# ---------- terms ----------
terms = f"""
<section id="terms">
  {viewhead("Legal", "Terms and conditions.", "The terms on which we provide insurance broking services and this website.")}
  <div class="band"><div class="wrap"><div class="legal">
    <p class="legal__date">Last updated December 2026</p>
    <p>These terms apply to your use of this website and to the insurance broking services provided by {F['company']} (ABN {F['abn']}).</p>
    <h2>1. Acceptance</h2>
    <p>By using our services you agree to these terms. If you do not agree, please do not use our services.</p>
    <h2>2. Our services</h2>
    <p>{F['name']} acts as an insurance broker and provides:</p>
    {ul(["Insurance advice and broking", "Policy placement and management", "Claims assistance", "Risk assessment and consultation"])}
    <h2>3. Your obligations</h2>
    <p>As a client, you agree to:</p>
    {ul(["Provide accurate and complete information for insurance applications", "Disclose all facts relevant to your cover", "Pay premiums and fees when they are due", "Tell us promptly if your circumstances change", "Read your policy documents carefully"])}
    <h2>4. Our responsibilities</h2>
    <p>We will provide insurance broking services with professional care, including giving you general information about the insurance products available. Any advice we give is general advice and does not take your objectives, financial situation or needs into account. The decision to purchase insurance is yours. We are not liable for gaps in cover where you decline cover we have offered.</p>
    <h2>5. Premiums</h2>
    <p>Premiums must be paid by the due date. If a premium is not paid, the insurer may cancel the cover. We are not responsible for a lapse in cover caused by non-payment.</p>
    <h2>6. Claims</h2>
    <p>We will assist you to lodge and follow up claims. Claims are decided by the insurer, not by {F['name']}, and we cannot guarantee the outcome of a claim.</p>
    <h2>7. Limitation of liability</h2>
    <p>To the extent permitted by law, {F['name']} is not liable for any indirect, consequential or punitive loss arising from our services or from any error or omission in our advice.</p>
    <h2>8. Ending the relationship</h2>
    <p>Either of us may end the broker and client relationship by giving written notice. Ending it does not affect existing insurance policies unless you ask for them to be cancelled.</p>
    <h2>9. Governing law</h2>
    <p>These terms are governed by the laws of Australia. Any dispute is subject to the exclusive jurisdiction of the Australian courts.</p>
    <h2>10. Information on this website</h2>
    <p>{GENERAL_WARNING} {LIFE_TERMS}Product Disclosure Statements are available on request.</p>
    <h2>11. Contact</h2>
    <p>{F['company']}<br>{F['street']}, {F['locality']}<br>{EMAIL_LINK}<br>{PHONE_LINK}</p>
  </div></div></div>
</section>
"""

# ---------- footer ----------
cover_links = "".join(f'<li><a href="/services/{c[0]}">{e(c[1])}</a></li>' for g in COVER_GROUPS for c in g[2])
footer = f"""
<footer class="foot on-dark">
  <div class="wrap">
    <div class="foot__grid">
      <a class="foot__logo" href="/" aria-label="{F['name']}, home"><img src="/assets/logo-stacked-white.svg" width="184" height="166" loading="lazy" decoding="async" alt="Biltmore Insurance. Protection &amp; Peace of Mind"></a>
      <div><h2>Cover</h2><ul class="foot__cols">{cover_links}</ul></div>
      <div><h2>The firm</h2><ul>
        <li><a href="/about">About</a></li><li><a href="/#how-we-work">How we work</a></li><li><a href="/claims">Claims</a></li><li><a href="/guides">Guides</a></li>
        <li><a href="/faq">Questions</a></li><li><a href="/about#complaints">Complaints</a></li><li><a href="/contact">Contact</a></li><li><a href="https://partners.biltmoreinsurancegroup.com/">Partner login</a></li></ul></div>
      <div><h2>Office</h2>
        <address>{F['street']}<br>{F['locality']}<br>{PHONE_LINK}<br>{EMAIL_LINK}<br>{F['hours']}</address>
        <p style="margin-top:.9rem"><a href="{F['facebook']}" target="_blank" rel="noopener">Facebook</a></p>
      </div>
    </div>
    <div class="foot__legal">
      <p>{LICENCE_SENTENCE} {LICENCE_PERSON}{" " + LIFE_SENTENCE if LIFE_SENTENCE else ""}</p>
      <p>{GENERAL_WARNING} Product Disclosure Statements are available on request.</p>
      <p>We acknowledge the Traditional Custodians of the land and sea on which we live, work and travel, and pay our respects to Elders past, present and emerging.</p>
    </div>
    <div class="foot__base">
      <p>&copy; 2026 {F['company']}</p>
      <ul><li><a href="/privacy-policy">Privacy policy</a></li><li><a href="/terms-conditions">Terms and conditions</a></li></ul>
    </div>
  </div>
</footer>
"""

script = r"""
(function(){
  var d=document, btn=d.getElementById('menu-toggle'), nav=d.getElementById('site-nav');
  function menu(open){ nav.classList.toggle('is-open',open); btn.setAttribute('aria-expanded',open?'true':'false'); btn.textContent=open?'Close':'Menu'; }
  btn.addEventListener('click',function(){ menu(!nav.classList.contains('is-open')); });
  d.addEventListener('keydown',function(ev){ if(ev.key==='Escape'&&nav.classList.contains('is-open')){ menu(false); btn.focus(); } });
  var bar=d.getElementById('bar'), brand=d.getElementById('brand');
  if('IntersectionObserver' in window){ new IntersectionObserver(function(en){ bar.classList.toggle('is-stuck',!en[0].isIntersecting); }).observe(brand); }

  // Gentle entrance for content below the first screen. Nothing is hidden without this script, or when reduced motion is on.
  if('IntersectionObserver' in window && matchMedia('(prefers-reduced-motion:no-preference)').matches){
    var soon=[].filter.call(d.querySelectorAll('.sched-head,.sched__group,.band li:has(>.sched__row),.split>*,.steps>li,.incl>div,.pair>div,.frame--light,.guides>li,.lists>*,.rows>*,.promise .wrap>*,.reading'),
      function(el){ return el.getBoundingClientRect().top>innerHeight; });
    var show=function(el){ el.classList.add('rv-in'); el.classList.remove('rv'); setTimeout(function(){ el.classList.remove('rv-in'); },700); };
    var io=new IntersectionObserver(function(en){ en.forEach(function(x){ if(x.isIntersecting){ io.unobserve(x.target); show(x.target); } }); },{rootMargin:'100000px 0px -6% 0px'});
    soon.forEach(function(el){ el.classList.add('rv'); io.observe(el); });
    addEventListener('beforeprint',function(){ soon.forEach(function(el){ el.classList.remove('rv'); }); });
  }

  var form=d.getElementById('enquiry'); if(!form){ return; }
  var status=d.getElementById('form-status'), type=d.getElementById('f-type');
  var want=(/[?&]cover=([a-z-]+)/.exec(location.search)||[])[1];
  if(want){ [].forEach.call(type.options,function(o){ if(o.getAttribute('data-slug')===want){ type.value=o.value; } }); }
  form.addEventListener('submit',function(ev){
    ev.preventDefault();
    var v=function(n){ return (form.elements[n].value||'').trim(); };
    var lines=['Name: '+v('name'),'Email: '+v('email')];
    if(v('phone')){ lines.push('Phone: '+v('phone')); }
    lines.push('Type of cover: '+v('cover'));
    if(v('message')){ lines.push('',v('message')); }
    var href=form.getAttribute('action')+'?subject='+encodeURIComponent('Request for a quotation: '+v('cover'))+'&body='+encodeURIComponent(lines.join('\n'));
    var a=d.createElement('a'); a.href=href; a.style.display='none'; d.body.appendChild(a);
    try{ a.click(); }catch(err){}
    d.body.removeChild(a);
    status.hidden=false; status.focus();
  });
})();
"""

# The site used to be one page with # addresses. Old links that still arrive at the home page are sent on.
OLD = {"cover": "/services", "by-industry": "/services#by-industry", "by-class": "/services#by-class",
       "personal-cover": "/services#personal-cover", "claims": "/claims", "about": "/about", "licence": "/about#licence",
       "complaints": "/about#complaints", "questions": "/faq", "contact": "/contact", "enquiry": "/contact#enquiry",
       "privacy": "/privacy-policy", "terms": "/terms-conditions"}
OLD.update({s: f"/services/{s}" for s in NAMES})
forward = f"(function(){{var m={json.dumps(OLD, separators=(',', ':'))},k=location.hash.slice(1);if(Object.prototype.hasOwnProperty.call(m,k)){{location.replace(m[k]);}}}})();"

ld = {
    "@context": "https://schema.org",
    "@type": "InsuranceAgency",
    "@id": FIRM["url"] + "/#firm",
    "image": FIRM["url"] + "/assets/social-card.png",
    "logo": FIRM["url"] + "/assets/apple-touch-icon.png",
    "name": FIRM["name"],
    "legalName": FIRM["company"],
    "description": "Sydney insurance brokerage arranging general insurance for Australian businesses and private clients.",
    "url": FIRM["url"],
    "telephone": "+61497715647",
    "email": FIRM["email"],
    "address": {"@type": "PostalAddress", "streetAddress": FIRM["street"], "addressLocality": "Sydney",
                "addressRegion": "NSW", "postalCode": "2000", "addressCountry": "AU"},
    "areaServed": {"@type": "Country", "name": "Australia"},
    "openingHoursSpecification": {"@type": "OpeningHoursSpecification",
                                  "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
                                  "opens": "09:00", "closes": "17:00"},
    "sameAs": [FIRM["facebook"]],
    "identifier": {"@type": "PropertyValue", "propertyID": "ABN", "value": FIRM["abn"]},
    "employee": {"@type": "Person", "name": FIRM["principal"], "jobTitle": FIRM["principal_title"],
                 "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Sydney"}},
}

URL = FIRM["url"]
OUT = ROOT / "site"
FONTS = [("Cormorant Garamond", 400, "normal", "cormorant-garamond-400"),
         ("Cormorant Garamond", 500, "normal", "cormorant-garamond-500"),
         ("Cormorant Garamond", 400, "italic", "cormorant-garamond-400-italic"),
         ("Inter", 400, "normal", "inter-400"), ("Inter", 500, "normal", "inter-500"), ("Inter", 600, "normal", "inter-600")]
faces = "".join(f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};font-display:swap;'
                f'src:url("/assets/fonts/{n}.woff2") format("woff2")}}\n' for fam, wt, st, n in FONTS)
css = (ROOT / "styles.css").read_text(encoding="utf-8").replace("/*FONTS*/\n", faces)
(OUT / "assets" / "fonts").mkdir(parents=True, exist_ok=True)
for *_, n in FONTS:
    shutil.copyfile(ROOT / "fonts" / f"{n}.woff2", OUT / "assets" / "fonts" / f"{n}.woff2")
(OUT / "assets" / "site.css").write_text(css, encoding="utf-8")
(OUT / "assets" / "site.js").write_text(script.strip() + "\n", encoding="utf-8")
# The styles sit in each page so nothing blocks the first paint. site.css is still written for the not-found page.
INLINE_CSS = re.sub(r"\s*\n\s*", "", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
UPDATED = "2026-12-24"  # change when page content changes
VER = hashlib.sha256((css + script).encode()).hexdigest()[:8]


def crumbs_ld(trail):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": URL + u} for i, (n, u) in enumerate(trail, 1)]}


# path, title, description, body, nav key, share image, structured data
PAGES = [
    ("/", "Insurance Brokers Sydney | Biltmore Insurance Group",
     "Biltmore Insurance Group is a Sydney insurance broker arranging general insurance for businesses and private clients across Australia.",
     home, "", "social-card.png", [ld, {"@context": "https://schema.org", "@type": "WebSite", "@id": URL + "/#website", "name": FIRM["name"], "url": URL + "/", "inLanguage": "en-AU", "publisher": {"@id": URL + "/#firm"}}]),
    ("/services", "Business and Personal Insurance Cover | Biltmore",
     "The industries and classes of insurance that Biltmore Insurance Group arranges, from trades and transport to cyber, property and professional indemnity.",
     cover, "services", "social-card.png", [crumbs_ld([("Home", "/"), ("Cover", "/services")])]),
    ("/guides", "Insurance Guides for Australian Businesses | Biltmore",
     "Plain-English guides to certificates of currency, disclosure, under-insurance, claims-made policies, contract clauses and preparing for renewal.",
     guides, "guides", "social-card.png", [crumbs_ld([("Home", "/"), ("Guides", "/guides")])]),
    ("/claims", "How to Make an Insurance Claim | Biltmore",
     "How to make an insurance claim with Biltmore Insurance Group: the steps, what to have ready, and what to do in the meantime.",
     claims, "claims", "social-card.png", [crumbs_ld([("Home", "/"), ("Claims", "/claims")])]),
    ("/about", "About Our Sydney Insurance Brokerage | Biltmore",
     "About Biltmore Insurance Group: who you will deal with, how we are licensed and paid, where we work and how to make a complaint.",
     about, "about", "social-card.png", [crumbs_ld([("Home", "/"), ("About", "/about")])]),
    ("/faq", "Insurance Broker Questions Answered | Biltmore",
     "Answers to common questions about using an insurance broker: quotations, costs, timing, the information needed, existing policies and claims.",
     questions, "faq", "social-card.png", [crumbs_ld([("Home", "/"), ("Questions", "/faq")]), {
         "@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
             {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": text(a.format(
                 booking="", phone=FIRM["phone"], licence_sentence=LICENCE_SENTENCE, life_sentence=LIFE_ANSWER, life_cover=LIFE_COVER))}}
             for q, a in QUESTIONS]}]),
    ("/contact", "Contact a Sydney Insurance Broker | Biltmore",
     "Contact Biltmore Insurance Group on 0497 715 647, by email or at Kent Street, Sydney. Request a quotation or book a 30-minute call.",
     contact, "contact", "social-card.png", [crumbs_ld([("Home", "/"), ("Contact", "/contact")])]),
    ("/privacy-policy", "Privacy Policy | Biltmore Insurance Group",
     "How Biltmore Insurance Group collects, uses, discloses and protects personal information under the Privacy Act and Australian Privacy Principles.",
     privacy, "", "social-card.png", []),
    ("/terms-conditions", "Terms and Conditions | Biltmore Insurance Group",
     "The terms on which Biltmore Insurance Group provides insurance broking services and this website, including payment, claims and liability.",
     terms, "", "social-card.png", []),
]
for _label, _key, items in COVER_GROUPS:
    for item in items:
        slug, x = item[0], EXTRA[item[0]]
        path = f"/services/{slug}"
        service = {"@context": "https://schema.org", "@type": "Service", "name": x["h1"], "serviceType": x["h1"],
                   "description": x["desc"], "url": URL + path, "provider": {"@id": URL + "/#firm", "@type": "InsuranceAgency", "name": FIRM["name"], "url": URL + "/"},
                   "areaServed": {"@type": "Country", "name": "Australia"}}
        PAGES.append((path, x["title"], x["desc"], cover_page(*item), "services", f"img/{x['img']}.jpg",
                      [crumbs_ld([("Home", "/"), ("Cover", "/services"), (item[1], path)]), service]))
for g in GUIDES:
    path = f"/guides/{g[0]}"
    article = {"@context": "https://schema.org", "@type": "Article", "headline": g[2], "description": g[4],
               "image": f"{URL}/assets/img/{g[5]}.jpg", "datePublished": "2026-12-24", "dateModified": "2026-12-24",
               "mainEntityOfPage": URL + path, "author": {"@type": "Organization", "name": FIRM["name"], "url": URL + "/"},
               "publisher": {"@type": "Organization", "name": FIRM["name"], "logo": {"@type": "ImageObject", "url": URL + "/assets/apple-touch-icon.png"}}}
    PAGES.append((path, g[3], g[4], guide_page(*g), "guides", f"img/{g[5]}.jpg",
                  [crumbs_ld([("Home", "/"), ("Guides", "/guides"), (g[1], path)]), article]))


def render(path, title, desc, body, nav, image, data):
    head_nav = header.replace(f'data-nav="{nav}"', f'data-nav="{nav}" aria-current="page"') if nav else header
    schema = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>\n' for d in data)
    forwarder = f"<script>{forward}</script>\n" if path == "/" else ""
    return f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="max-image-preview:large">
<meta name="theme-color" content="#161A4D">
<link rel="canonical" href="{URL}{path}">
<link rel="icon" href="/assets/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="{'article' if path.startswith('/guides/') else 'website'}">
<meta property="og:site_name" content="{F['name']}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{URL}{path}">
<meta property="og:image" content="{URL}/assets/{image}">
<meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
{forwarder}<script>document.documentElement.className='js';</script>
<link rel="preload" href="/assets/fonts/cormorant-garamond-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<style>{INLINE_CSS}</style>
<script type="speculationrules">{{"prefetch":[{{"where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
{schema}</head>
<body>
{head_nav}
<main id="main">{body}</main>
{footer}
<script src="/assets/site.js?v={VER}" defer></script>
</body>
</html>
"""


for page in PAGES:
    out = OUT / ("index.html" if page[0] == "/" else page[0].lstrip("/") + ".html")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(*page), encoding="utf-8")
(OUT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{URL}{p[0]}</loc><lastmod>{UPDATED}</lastmod></url>\n" for p in PAGES) + "</urlset>\n", encoding="utf-8")
print("wrote", len(PAGES), "pages")
