"""Builds the Biltmore Insurance Group site: run `python3 build.py` after editing content.py or styles.css."""
import html
import json
import pathlib
import re

from content import (FIRM, COVER_GROUPS, STEPS, CLAIM_STEPS, CLAIM_READY,
                     CLAIM_MEANTIME, STATES, QUESTIONS, ENQUIRY_TYPES, FORM_COVERS, FORM_NEEDS, FORM_WHEN, SHOW_LIFE, CHAT_TOPICS)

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
    f"Life insurance is arranged through {F['life_licensee']} (ABN {F['life_licensee_abn']}), "
    f"which holds Australian Financial Services Licence No. {F['life_afsl']}."
) if SHOW_LIFE else ""
LIFE_LICENCE_PARA = (
    f"<p>Life insurance sits outside that authorisation. {LIFE_SENTENCE} You receive that licensee&rsquo;s "
    "Financial Services Guide before any advice is given.</p>"
) if SHOW_LIFE else ""
LIFE_SPEC = [("Life licensee", f"{F['life_licensee']}<br>AFS licence No. {F['life_afsl']}")] if SHOW_LIFE else []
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


def spec(rows):
    return '<dl class="spec">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"


def steps(items):
    return '<ol class="steps">' + "".join(
        f"<li><div><h3>{e(t)}</h3><p>{e(b)}</p></div></li>" for t, b in items) + "</ol>"


# ---------- shared chrome ----------
NAV = [("cover", "Cover"), ("claims", "Claims"), ("about", "About"), ("questions", "Questions"), ("contact", "Contact")]

header = f"""
<a class="skip" href="#main">Skip to content</a>
<header class="top on-dark brand" id="brand">
  <div class="wrap brand__in">
    <a class="brand__logo" href="#home" aria-label="{F['name']}, home"><img src="assets/logo-horizontal-white.svg" width="309" height="96" alt="Biltmore Insurance. Protection &amp; Peace of Mind"></a>
    <p class="brand__side"><span>{F['hours']}</span> <a class="brand__phone" href="{F['phone_href']}">{F['phone']}</a></p>
  </div>
</header>
<div class="bar on-dark" id="bar">
  <div class="wrap bar__in">
    <a class="bar__crest" href="#home" aria-label="{F['name']}, home"><img src="assets/crest.svg" width="43" height="48" alt="Biltmore Insurance"></a>
    <nav class="nav" id="site-nav" aria-label="Main">
      <ul>{''.join(f'<li><a href="#{i}" data-nav="{i}">{t}</a></li>' for i, t in NAV)}<li class="nav__cta"><a href="#enquiry">Request a quotation</a></li><li class="nav__cta"><a href="https://partners.biltmoreinsurancegroup.com/">Partner login</a></li></ul>
    </nav>
    <a class="bar__phone" href="{F['phone_href']}">{F['phone']}</a>
    <a class="bar__cta bar__cta--partner" href="https://partners.biltmoreinsurancegroup.com/">Partner login</a>
    <a class="bar__cta" href="#enquiry">Request a quotation</a>
    <button class="menu-btn" id="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button>
  </div>
</div>
"""

# ---------- home ----------
sched_rows = ""
for label, key, items in COVER_GROUPS:
    sched_rows += f'<h3 class="sched__group">{e(label)}</h3><ul>'
    for slug, name, short, *_ in items:
        sched_rows += (f'<li><a class="sched__row" href="#{slug}"><span class="sched__name">{e(name)}</span>'
                       f'<span class="sched__inc">{e(short)}</span><span class="sched__go">Details</span></a></li>')
    sched_rows += "</ul>"

home = f"""
<section id="home" data-view>
  <div class="top on-dark">
    <div class="hero">
      <img class="hero__mark" src="assets/crest.svg" width="576" height="642" alt="" aria-hidden="true">
      <div class="wrap">
        <div class="frame"><i></i><i></i><i></i><i></i>
          <div class="hero__grid">
            <div>
              <p class="pre">Insurance brokers, Sydney</p>
              <h1>Insurance arranged with care, and looked after once it is in place.</h1>
              <p class="lede">{F['name']} is a Sydney brokerage. We arrange general insurance for businesses and private clients across Australia, and we remain your point of contact at renewal and when you need to claim.</p>
              <div class="actions">
                <a class="btn btn--gold" href="#enquiry">Request a quotation</a>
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
        <p class="soft">These are the industries and classes of cover we arrange. Each line opens a fuller description of what the cover usually includes and who it suits.</p>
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
        <a class="textlink" href="#claims">How to make a claim</a>
      </div>
      <div>
        <p class="pre">The firm</p>
        <h2>A Sydney brokerage acting for clients across Australia.</h2>
        <p>{F['name']} is led by {F['principal']}, {F['principal_title']}. We arrange cover as an authorised representative of an Australian Financial Services licensee.</p>
        {spec([("Company", F['company']), ("ABN", F['abn']), ("Authorised rep.", f"No. {F['ar_company']}"), ("Licensee", f"{F['licensee']}, AFSL {F['afsl']}")])}
        <a class="textlink" href="#about">About the firm</a>
      </div>
    </div>
  </div>

  <div class="band band--paper">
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
              <a class="btn btn--ink" href="#enquiry">Request a quotation</a>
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
entries = ""
jump = ""
for label, key, items in COVER_GROUPS:
    gid = {"industry": "by-industry", "class": "by-class", "personal": "personal-cover"}[key]
    jump += f'<a href="#{gid}">{e(label)}</a>'
    entries += f'<h2 class="entries__group" id="{gid}">{e(label)}</h2>'
    for slug, name, short, who, summary, incl, note in items:
        dl = "".join(f"<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>" for k, v in incl)
        note_title = "How this is licensed" if slug == "life-insurance" else "Worth knowing"
        entries += f"""
<details class="entry" id="{slug}">
  <summary><h3>{e(name)}</h3><span class="entry__who">{e(who)}</span><span class="entry__mark" aria-hidden="true"></span></summary>
  <div class="entry__body">
    <div>
      <p class="entry__sum">{e(summary)}</p>
      <div class="note"><h4>{note_title}</h4><p>{e(note)}</p></div>
      <a class="textlink" href="#enquiry" data-cover="{e(name)}">Ask about this cover</a>
    </div>
    <dl class="incl">{dl}</dl>
  </div>
</details>"""

cover = f"""
<section id="cover" data-view>
  {viewhead("Schedule of cover", "Cover we arrange.", "Open any line for what the cover usually includes, who it is arranged for and what is worth knowing before you ask for a quotation.", f'<div class="jump">{jump}</div>')}
  <div class="band"><div class="wrap">
    {entries}
    <p class="soft" style="margin-top:2.5rem">These descriptions are a general guide. What a policy covers is set out in its wording and schedule, and insurers differ.</p>
  </div></div>
</section>
"""

# ---------- claims ----------
claims = f"""
<section id="claims" data-view>
  {viewhead("Claims", "Making a claim.", "Tell us as soon as something happens. Early notice protects your position under the policy and lets us start work with the insurer straight away.", spec([("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Hours", F['hours'])]) + '<p class="soft">If the matter is urgent and the office is closed, call the insurer&rsquo;s claims number shown on your policy schedule, then tell us as soon as you can.</p>')}
  <div class="band"><div class="wrap">
    <div class="split">
      <div>
        <p class="pre">The process</p>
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
<section id="about" data-view>
  {viewhead("The firm", "About the firm.", f"{F['name']} is an insurance brokerage based in Sydney. We arrange general insurance for businesses and private clients in every Australian state and territory.")}
  <div class="band"><div class="wrap rows">
    <section>
      <h2>What we do</h2>
      <div>
        <p>We act for our clients. That means understanding what you do, approaching insurers on your behalf, explaining what each quotation covers and what it leaves out, and staying involved after the policy is placed.</p>
        <p>Most of our clients are small and medium businesses: trades, transport operators, venues and shops, professional firms, manufacturers, farms and practices. We also act for individuals and families.</p>
        <a class="textlink" href="#cover">See the cover we arrange</a>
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
qa, answers = "", {}
for q, a in QUESTIONS:
    a = a.format(booking=F['booking'], phone=F['phone'], licence_sentence=LICENCE_SENTENCE, life_sentence=" " + LIFE_SENTENCE if LIFE_SENTENCE else "",
                 life_cover=" Life insurance is arranged through Oasis Insurance Pty Ltd under its own licence." if SHOW_LIFE else "")
    answers[q] = a
    qa += f"<div><dt>{e(q)}</dt><dd><p>{a}</p></dd></div>"

questions = f"""
<section id="questions" data-view>
  {viewhead("Questions", "Questions clients ask.", "Plain answers on how a brokerage works, what it costs and what we will need from you.")}
  <div class="band"><div class="wrap"><dl class="rows">{qa}</dl></div></div>
</section>
"""

# ---------- contact ----------
options = "".join(f"<option>{e(t)}</option>" for t in ENQUIRY_TYPES)


def choices(name, items):
    return '<div class="choices">' + "".join(
        f'<label class="choice"><input type="radio" name="{name}" value="{e(t)}"><span>{e(t)}</span></label>' for t in items) + "</div>"


contact = f"""
<section id="contact" data-view>
  {viewhead("Contact", "Contact.", "Call, write or book a time. If you already hold a policy with us and need to claim, the Claims page sets out what to do.")}
  <div class="band"><div class="wrap contact">
    <div>
      {spec([("Telephone", PHONE_LINK), ("Email", EMAIL_LINK), ("Office", f"{F['street']}<br>{F['locality']}<br><span class='soft'>Meetings by appointment</span>"), ("Hours", F['hours']), ("Facebook", f'<a href="{F["facebook"]}" target="_blank" rel="noopener">Biltmore Insurance Group</a>')])}
      <div class="actions"><a class="btn btn--outline" {BOOK}>Book a 30-minute call</a></div>
    </div>
    <form class="form" id="enquiry" action="mailto:{F['email']}" method="post" enctype="text/plain">
      <h2>Request a quotation</h2>
      <p class="form__intro">A few quick questions, then a broker contacts you to go through the detail.</p>
      <div class="step-top"><span id="q-count"></span><div class="step-bar" aria-hidden="true"><span id="q-fill"></span></div></div>
      <fieldset class="step">
        <legend class="step__q" tabindex="-1">What would you like to insure?</legend>
        {choices("cover", FORM_COVERS)}
        <button class="step-more" id="q-more" type="button" hidden>Something else? See every type of cover</button>
        <div class="field" id="q-all"><label for="f-all">Every type of cover</label><select id="f-all" name="cover_other"><option value="">Choose one</option>{options}</select></div>
      </fieldset>
      <fieldset class="step">
        <legend class="step__q" tabindex="-1">What do you need?</legend>
        {choices("need", FORM_NEEDS)}
      </fieldset>
      <fieldset class="step">
        <legend class="step__q" tabindex="-1">When do you need it, or when is your renewal due?</legend>
        {choices("when", FORM_WHEN)}
      </fieldset>
      <fieldset class="step">
        <legend class="step__q" tabindex="-1">How can a broker reach you?</legend>
        <p class="step__chosen" id="q-chosen"></p>
        <div class="fields">
          <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" maxlength="120" required></div>
          <div class="field"><label for="f-business">Business name (optional)</label><input id="f-business" name="business" type="text" autocomplete="organization" maxlength="120"></div>
          <div class="field"><label for="f-phone">Phone</label><input id="f-phone" name="phone" type="tel" autocomplete="tel" maxlength="40" required></div>
          <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" maxlength="200" required></div>
          <div class="field field--wide"><label for="f-msg">Anything else we should know? (optional)</label><textarea id="f-msg" name="message" rows="3" maxlength="1500"></textarea></div>
        </div>
        <div class="step-trap" aria-hidden="true"><label for="f-leave">Leave this empty</label><input id="f-leave" name="leave_empty" type="text" tabindex="-1" autocomplete="off"></div>
        <p class="form__note">We use these details only to respond to your enquiry. Please leave out health details and account numbers. See our <a href="#privacy">privacy policy</a>.</p>
      </fieldset>
      <p class="form__error" id="q-error" role="alert" hidden></p>
      <div class="form__foot">
        <button class="step-back" id="q-back" type="button" hidden>Back</button>
        <button class="btn btn--outline" id="q-next" type="button" hidden>Next</button>
        <button class="btn btn--ink" id="q-send" type="submit">Send my request</button>
      </div>
      <div class="form__sent" id="q-sent" role="status" tabindex="-1" hidden>
        <h3>Your request has been sent.</h3>
        <p>A broker will contact you to go through the detail. If it is urgent, call {PHONE_LINK}.</p>
        <p>Please keep any current cover in place. New cover starts only once an insurer confirms it in writing.</p>
        <div class="actions"><a class="btn btn--ink" {BOOK}>Book a 30-minute call</a><button class="step-back" id="q-again" type="button">Send another request</button></div>
      </div>
    </form>
  </div></div>
</section>
"""


def ul(items):
    return "<ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"


# ---------- privacy ----------
privacy = f"""
<section id="privacy" data-view>
  {viewhead("Legal", "Privacy policy.", "How we collect, use, disclose and protect personal information.")}
  <div class="band"><div class="wrap"><div class="legal">
    <p class="legal__date">Last updated January 2027</p>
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
    <p>This website collects the details you choose to send us through the enquiry form or the chat. The chat gives set answers and is not a person. We also count visits with PostHog, a statistics service that stores its records in the United States. It records the pages viewed, the site you came from, your type of device and which links and buttons are pressed. It uses no cookies, and nothing you type in the enquiry form or the chat is sent to it.</p>
    <p>We use a Google Ads tag to measure whether our advertising works. When you open this website, it sends Google the address of the page, the site you came from, the time of your visit, your browser and device type, your internet address and, if you came from one of our ads, a code for that ad click. Google may store this outside Australia, including in the United States. We have set the tag so that it does not use advertising cookies, does not use your visit to show you personalised ads, and is not permitted to collect names, contact details or anything else you type in the enquiry form or the chat for advertising. You can read <a href="https://policies.google.com/technologies/partner-sites" target="_blank" rel="noopener">how Google uses information from sites that use its services</a>.</p>
    <p>Bookings are made on Calendly, which has its own privacy policy.</p>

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
<section id="terms" data-view>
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
    <p>We will provide insurance broking services with professional care, including advising you on insurance products that may be suitable. The decision to purchase insurance is yours. We are not liable for gaps in cover where you decline cover we have recommended.</p>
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
cover_links = "".join(f'<li><a href="#{c[0]}">{e(c[1])}</a></li>' for g in COVER_GROUPS for c in g[2])
footer = f"""
<footer class="foot on-dark">
  <div class="wrap">
    <div class="foot__grid">
      <a class="foot__logo" href="#home" aria-label="{F['name']}, home"><img src="assets/logo-stacked-white.svg" width="184" height="166" alt="Biltmore Insurance. Protection &amp; Peace of Mind"></a>
      <div><h2>Cover</h2><ul class="foot__cols">{cover_links}</ul></div>
      <div><h2>The firm</h2><ul>
        <li><a href="#about">About</a></li><li><a href="#how-we-work">How we work</a></li><li><a href="#claims">Claims</a></li>
        <li><a href="#questions">Questions</a></li><li><a href="#complaints">Complaints</a></li><li><a href="#contact">Contact</a></li><li><a href="https://partners.biltmoreinsurancegroup.com/">Partner login</a></li></ul></div>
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
      <ul><li><a href="#privacy">Privacy policy</a></li><li><a href="#terms">Terms and conditions</a></li></ul>
    </div>
  </div>
</footer>
"""

script = r"""
(function(){
  var views=[].slice.call(document.querySelectorAll('[data-view]'));
  var navLinks=[].slice.call(document.querySelectorAll('[data-nav]'));
  var btn=document.getElementById('menu-toggle'), nav=document.getElementById('site-nav');
  function menu(open){ nav.classList.toggle('is-open',open); btn.setAttribute('aria-expanded',open?'true':'false'); }
  btn.addEventListener('click',function(){ menu(!nav.classList.contains('is-open')); });
  function show(first){
    var id=''; try{ id=decodeURIComponent((location.hash||'').slice(1)); }catch(err){}
    var target=id?document.getElementById(id):null;
    var view=target?target.closest('[data-view]'):null;
    if(target && !view && !first){ return; }
    if(!view){ view=document.getElementById('home'); target=null; }
    views.forEach(function(v){ v.classList.toggle('is-active',v===view); });
    navLinks.forEach(function(a){ if(a.getAttribute('data-nav')===view.id){ a.setAttribute('aria-current','page'); } else { a.removeAttribute('aria-current'); } });
    menu(false);
    if(target && target.tagName==='DETAILS'){ [].forEach.call(view.querySelectorAll('details.entry[open]'),function(d){ if(d!==target){ d.open=false; } }); target.open=true; }
    if(target && target!==view){ target.scrollIntoView(); }
    else if(!first){ window.scrollTo(0,0); window.requestAnimationFrame(function(){ window.scrollTo(0,0); }); }
    if(!first){ var h=(target&&target!==view)?(target.tagName==='DETAILS'?target.querySelector('summary'):target):view.querySelector('h1'); if(h){ if(!h.hasAttribute('tabindex')){ h.setAttribute('tabindex','-1'); } try{ h.focus({preventScroll:true}); }catch(err){} } }
  }
  window.addEventListener('hashchange',function(){ show(false); });
  var bar=document.getElementById('bar'), brand=document.getElementById('brand');
  if('IntersectionObserver' in window){ new IntersectionObserver(function(en){ bar.classList.toggle('is-stuck',!en[0].isIntersecting); }).observe(brand); }
  show(true);
})();
"""

ld = {
    "@context": "https://schema.org",
    "@type": "InsuranceAgency",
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
}

import base64

FONTS = [("Cormorant Garamond", 400, "normal", "cormorant-garamond-400"),
         ("Cormorant Garamond", 500, "normal", "cormorant-garamond-500"),
         ("Cormorant Garamond", 400, "italic", "cormorant-garamond-400-italic"),
         ("Inter", 400, "normal", "inter-400"), ("Inter", 500, "normal", "inter-500"), ("Inter", 600, "normal", "inter-600")]
faces = ""
for fam, wt, style, name in FONTS:
    data = base64.b64encode((ROOT / "fonts" / f"{name}.woff2").read_bytes()).decode()
    faces += (f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{style};font-display:block;'
              f'src:url("data:font/woff2;base64,{data}") format("woff2")}}\n')
css = (ROOT / "styles.css").read_text().replace("/*FONTS*/\n", faces)
DESCRIPTION = ("Biltmore Insurance Group is a Sydney insurance brokerage arranging general insurance for Australian "
               "businesses and private clients, with support at renewal and at claim time.")
page = f"""<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="{DESCRIPTION}">
<meta name="theme-color" content="#161A4D">
<link rel="canonical" href="{FIRM['url']}/">
<link rel="icon" href="assets/crest.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-64.png" type="image/png" sizes="64x64">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{F['name']}">
<meta property="og:title" content="{F['name']}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{FIRM['url']}/">
<meta property="og:image" content="{FIRM['url']}/assets/social-card.png">
<meta property="og:locale" content="en_AU">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.className='js';</script>
<style>
{css}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
{header}
<main id="main">
{home}{cover}{claims}{about}{questions}{contact}{privacy}{terms}
</main>
{footer}
<script>{script}</script>
<script src="enquiry-form.js" defer></script>
<script src="lead-chat.js" defer></script>
<script src="chat-setup.js" defer></script>
<script src="visits.js" defer></script>
<script src="google-tag.js" defer></script>
</body>
</html>
"""
# The guided chat gives the same answers as the Questions page. Links inside an answer become buttons under it.
def chat_topic(q, k):
    links = [{"t": re.sub("<[^>]+>", "", text).strip().capitalize() if not href.startswith("#") else text.strip() + " page", "href": href}
             for href, text in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', answers[q])]
    return {"q": q, "k": k, "a": html.unescape(re.sub("<[^>]+>", "", answers[q])), "links": links}


SEND_TO = "https://n8n-7dy6.srv2284570.hstgr.cloud/webhook/biltmore-chat"   # Used by both the chat and the enquiry form.
chat_data = json.dumps({"phone": F["phone"], "tel": F["phone_href"].replace("tel:", ""), "email": F["email"], "book": F["booking"],
                        "send": SEND_TO,
                        "topics": [chat_topic(q, k) for q, k in CHAT_TOPICS]}, ensure_ascii=False)
chat_setup = (ROOT / "chat-setup.js").read_text(encoding="utf-8").replace("__DATA__;", chat_data + ";")
enquiry_form = (ROOT / "enquiry-form.js").read_text(encoding="utf-8").replace("__SEND__;", json.dumps(SEND_TO) + ";")

# site/ is what Cloudflare publishes. preview/ is the same page under its short name, for the Claude preview.
for folder, title in (("site", "Biltmore Insurance Group | Insurance brokers, Sydney"), ("preview", "Biltmore Insurance Group")):
    out = ROOT / folder / "index.html"
    out.parent.mkdir(exist_ok=True)
    out.write_text(page.replace("__TITLE__", title), encoding="utf-8")
    (out.parent / "visits.js").write_text((ROOT / "visits.js").read_text(encoding="utf-8"), encoding="utf-8")
    (out.parent / "google-tag.js").write_text((ROOT / "google-tag.js").read_text(encoding="utf-8"), encoding="utf-8")
    (out.parent / "lead-chat.js").write_text((ROOT / "lead-chat.js").read_text(encoding="utf-8"), encoding="utf-8")
    (out.parent / "chat-setup.js").write_text(chat_setup, encoding="utf-8")
    (out.parent / "enquiry-form.js").write_text(enquiry_form, encoding="utf-8")
    print("wrote", out, out.stat().st_size, "bytes")
