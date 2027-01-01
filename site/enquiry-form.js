// The step-by-step enquiry form on the Contact page: cover, reason and timing are tapped, then contact details.
// Without JavaScript the same form shows all its questions at once and opens the visitor's email program.
// Enquiries go to the n8n workflow "Biltmore - Website chat enquiries", which emails them to the Biltmore address.
// Nothing typed or chosen here is kept on the device or sent to PostHog or Google: the privacy policy (section 9) says so.
// build.py fills in __SEND__ and copies this file into site/.
(function () {
  var SEND = "https://n8n-7dy6.srv2284570.hstgr.cloud/webhook/biltmore-chat";
  var form = document.getElementById('enquiry');
  if (!form || !window.fetch || !window.Promise || !window.URLSearchParams) return;
  var steps = [].slice.call(form.querySelectorAll('.step'));
  var count = document.getElementById('q-count'), fill = document.getElementById('q-fill');
  var back = document.getElementById('q-back'), next = document.getElementById('q-next'), send = document.getElementById('q-send');
  var chosen = document.getElementById('q-chosen'), error = document.getElementById('q-error'), sent = document.getElementById('q-sent');
  var all = document.getElementById('f-all'), more = document.getElementById('q-more'), allField = document.getElementById('q-all');
  var at = 0, sending = false, sendWords = send.textContent;

  form.noValidate = true;
  form.classList.add('is-steps');
  allField.hidden = true; more.hidden = false;

  function picked(name) { var r = form.querySelector('input[name="' + name + '"]:checked'); return r ? r.value : ''; }
  function cover() { return all.value || picked('cover'); }
  function value(name) { return (form.elements[name].value || '').trim(); }
  function answered(i) { return i === 0 ? cover() : i === 1 ? picked('need') : i === 2 ? picked('when') : 'yes'; }
  function fail(text, field) {
    error.textContent = text; error.hidden = false;
    if (field) { field.setAttribute('aria-invalid', 'true'); field.setAttribute('aria-describedby', 'q-error'); field.focus(); }
  }
  function clear() {
    error.hidden = true; error.textContent = '';
    [].forEach.call(form.querySelectorAll('[aria-invalid]'), function (n) { n.removeAttribute('aria-invalid'); n.removeAttribute('aria-describedby'); });
  }

  function show(i, still) {
    at = i; clear();
    steps.forEach(function (s, n) { s.hidden = n !== i; });
    count.textContent = 'Step ' + (i + 1) + ' of ' + steps.length;
    fill.style.width = (i + 1) / steps.length * 100 + '%';
    var last = i === steps.length - 1;
    back.hidden = i === 0; send.hidden = !last; next.hidden = last;
    if (last) chosen.textContent = [cover(), picked('need'), picked('when')].filter(Boolean).join(' \u00b7 ');
    if (still) return;
    steps[i].querySelector('.step__q').focus({ preventScroll: true });
    if (form.getBoundingClientRect().top < 0) form.scrollIntoView();
  }
  function forward() {
    if (!answered(at)) return fail('Please choose one to continue.');
    show(at + 1);
  }

  // A tap or click moves on by itself. Arrow keys only change the choice, so keyboard users press Next or Enter.
  form.addEventListener('click', function (e) {
    var r = e.target;
    if (r.type !== 'radio' || !e.detail && e.clientX === 0 && e.clientY === 0) return;
    var from = at;
    setTimeout(function () { if (at === from && at < steps.length - 1 && answered(at)) show(at + 1); }, 180);
  });
  form.addEventListener('change', function (e) {
    clear();
    if (e.target.name === 'cover') all.value = '';
    if (e.target === all && all.value) [].forEach.call(form.querySelectorAll('input[name="cover"]'), function (r) { r.checked = false; });
  });
  more.addEventListener('click', function () { more.hidden = true; allField.hidden = false; all.focus(); });
  next.addEventListener('click', forward);
  back.addEventListener('click', function () { if (!sending) show(at - 1); });

  // "Ask about this cover" on the Cover page fills in the first answer and starts at the second question.
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('[data-cover]') : null;
    if (!a || sending) return;
    restart();
    var name = a.getAttribute('data-cover');
    [].forEach.call(form.querySelectorAll('input[name="cover"]'), function (r) { r.checked = r.value === name; });
    if (!picked('cover')) { all.value = name; more.hidden = true; allField.hidden = false; }
    show(1, true);
  });
  function restart() { sent.hidden = true; form.classList.remove('is-sent'); }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (sending) return;
    if (at < steps.length - 1) return forward();
    clear();
    var phone = value('phone'), email = value('email');
    if (!value('name')) return fail('Please add your name.', form.elements.name);
    if (phone.replace(/\D/g, '').length < 8) return fail(phone ? 'That phone number looks too short.' : 'Please add your phone number.', form.elements.phone);
    if (!/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]+$/.test(email)) return fail(email ? 'That email address does not look right.' : 'Please add your email address.', form.elements.email);

    var lines = ['Cover: ' + cover(), 'Reason: ' + picked('need'), 'Needed by: ' + picked('when')];
    if (value('business')) lines.push('Business: ' + value('business'));
    if (value('message')) lines.push('In their words: ' + value('message'));
    var body = { via: 'form', name: value('name'), phone: phone, email: email, need: cover(), summary: lines.join('\n'), page: location.origin + location.pathname };

    sending = true; send.disabled = true; send.textContent = 'Sending';
    var late = new Promise(function (_, no) { setTimeout(function () { no(new Error('timeout')); }, 20000); });
    // The hidden box is only ever filled in by robots, so nothing is sent for them.
    var go = value('leave_empty') ? Promise.resolve() : fetch(SEND, { method: 'POST', body: new URLSearchParams({ payload: JSON.stringify(body) }) })
      .then(function (r) { return r.json(); }).then(function (o) { if (!o || o.ok !== true) throw new Error('not accepted'); });
    Promise.race([go, late]).then(function () {
      form.reset(); show(0, true);
      form.classList.add('is-sent'); sent.hidden = false; sent.focus({ preventScroll: true });
      if (form.getBoundingClientRect().top < 0) form.scrollIntoView();
    }).catch(function () {
      var mail = form.getAttribute('action') + '?subject=' + encodeURIComponent('Request for a quotation: ' + cover()) +
        '&body=' + encodeURIComponent(['Name: ' + body.name, 'Phone: ' + phone, 'Email: ' + email].concat(lines).join('\n'));
      fail('Your request did not send. Your answers are still here, so you can try again, call us, or ');
      var a = document.createElement('a'); a.href = mail; a.textContent = 'send it by email'; error.appendChild(a); error.appendChild(document.createTextNode('.'));
      error.scrollIntoView({ block: 'nearest' });
    }).then(function () { sending = false; send.disabled = false; send.textContent = sendWords; });
  });
  document.getElementById('q-again').addEventListener('click', function () { restart(); show(0); });

  show(0, true);
})();
