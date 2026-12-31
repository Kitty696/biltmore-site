// The guided chat: its questions, look and where enquiries go. How the chat works is in lead-chat.js.
// build.py fills in __DATA__: the answers (from QUESTIONS in content.py) and the business details.
// Enquiries go to the n8n workflow "Biltmore - Website chat enquiries", which emails them to the Biltmore address.
(function () {
  var D = __DATA__;
  if (!window.LeadChat) return;
  var claim = function (p) { return p.need === 'Help with a claim'; };
  LeadChat({
    name: 'Biltmore Insurance Group', phone: D.phone, email: D.email, privacy: '#privacy', button: 'Chat with us',
    colours: { ink: '#161A4D', paper: '#FBF9F4', tint: '#F0E9DC', main: '#161A4D', on: '#F4EFE6', focus: '#7B5D16', r: '4px', font: 'Inter,system-ui,sans-serif' },
    hello: 'Hello. I can answer common questions about our brokerage, or ask a few quick ones and pass your request to a broker.\nWhat I say here is general information, not advice about what suits you.',
    start: 'Request a quotation or help',
    topics: D.topics,
    steps: [
      { key: 'need', label: 'Looking for', ask: 'What can we help with?', options: ['A quotation for new cover', 'A review of cover I already hold', { t: 'Help with a claim', tip: 'Keep any photographs, reports, invoices and names of witnesses. If it is urgent, call us now.', links: [{ t: 'Call ' + D.phone, href: 'tel:' + D.tel }, { t: 'How claims work', href: '#claims' }] }, 'Something else'] },
      { key: 'who', label: 'Business or person', ask: 'Who is the cover for?', when: function (p) { return !claim(p); }, options: ['Trades and construction', 'Transport and logistics', 'Hospitality and retail', 'Professional services', 'Healthcare and medical', 'Real estate and property', 'Manufacturing or farming', 'Another kind of business', 'Me personally'] },
      { key: 'cover', label: 'Main cover', ask: 'Which cover matters most to you?', when: function (p) { return !claim(p) && p.who !== 'Me personally'; }, options: ['Public and products liability', 'Professional indemnity', 'Property, stock or tools', 'Vehicles or goods in transit', 'Cyber', 'Several of these', 'Not sure yet'] },
      { key: 'when', label: 'Needed by', ask: 'When do you need it, or when is your renewal due?', when: function (p) { return !claim(p); }, options: ['Within a week', 'Within a month', 'In one to three months', 'Later than that', 'Not sure yet'] }
    ],
    detailsAsk: 'Thank you. How can a broker reach you?',
    noteLabel: 'Anything else we should know? (optional)',
    notice: 'We use these details only to respond to your enquiry. Please leave out health details and account numbers.',
    thanks: 'Your request has been sent, and a broker will contact you to go through the detail.\nPlease keep any current cover in place. New cover starts only once an insurer confirms it in writing.',
    thanksLinks: [{ t: 'Book a 30-minute call', href: D.book }],
    unsure: 'I only have set answers, and none of them covers that. Start a request and I will add your question to it so a broker can answer, or call us.',
    foot: [{ t: 'Call ' + D.phone, href: 'tel:' + D.tel }, { t: 'Book a call', href: D.book }],
    deliver: function (e) {
      return fetch(D.send, { method: 'POST', body: new URLSearchParams({ payload: JSON.stringify({ name: e.name, phone: e.phone, email: e.email, need: e.picks.need, summary: e.summary, page: e.page }) }) })
        .then(function (r) { return r.json(); }).then(function (o) { if (!o || o.ok !== true) throw new Error('not accepted'); });
    }
  });
})();
