// Google tag for Biltmore's Google Ads account, so ad results can be measured once ads run.
// Set to share as little as possible: no advertising cookies, no personalised ads, and no customer details.
// build.py copies this file into site/. What it sends is described in section 9 of the privacy policy: change both together.
// Settings: https://developers.google.com/tag-platform/security/guides/consent
(function () {
  if (!/(^|\.)biltmoreinsurancegroup\.com$/.test(location.hostname)) return;   // Only the real site, so previews and tests are not counted.
  var ID = 'AW-18668350689';   // Public by design, not a password.

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }   // Google reads "arguments" itself, so don't swap it for an array.
  window.gtag = gtag;

  // Must stay first: Google ignores these if they come after "config".
  gtag('consent', 'default', {
    ad_storage: 'denied',           // No advertising cookies.
    ad_user_data: 'denied',         // No customer details. The tag's own setting in Google looks for emails, phones and names on the page.
    ad_personalization: 'denied',   // Visitors are not added to advertising audiences.
    analytics_storage: 'denied'
  });

  // Page addresses keep only advertising tags. Anything else after the "?" or "#" is dropped before sending.
  function clean(url) {
    var parts = url.split('#')[0].split('?');
    var keep = parts.slice(1).join('?').split('&').filter(function (part) {
      return /^(utm_[a-z]+|gclid|gbraid|wbraid|gad_source)=/.test(part);
    });
    return parts[0] + (keep.length ? '?' + keep.join('&') : '');
  }

  gtag('set', { page_location: clean(location.href), page_referrer: clean(document.referrer) });
  gtag('js', new Date());
  gtag('config', ID, { allow_ad_personalization_signals: false });

  var s = document.createElement('script');
  s.async = true;
  s.src = 'https://www.googletagmanager.com/gtag/js?id=' + ID;
  document.head.appendChild(s);
})();
