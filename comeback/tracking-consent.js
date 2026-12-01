(() => {
  'use strict';
  const choiceName = 'nh_offer_tracking';
  const read = name => document.cookie.split('; ').find(c => c.startsWith(name + '='))?.split('=').slice(1).join('=');
  const write = (name, value) => { document.cookie = `${name}=${value}; Path=/comeback; Max-Age=15552000; Secure; SameSite=Lax`; };
  // Measure on initial load unless the visitor has explicitly opted out.
  // Do not turn an earlier Decline into consent or alter coupon SMS consent.
  const enabled = () => read(choiceName) !== 'declined';
  function sync() {
    write('cookie-config', enabled() ? 'all' : 'essential');
    document.dispatchEvent(new Event('visibilitychange'));
  }
  // Runs in the head, before the native GHL form and its embed loader.
  sync();
  function setup() {
    const panel = document.getElementById('offer-tracking-choice');
    const settings = document.getElementById('offer-tracking-settings');
    const status = document.getElementById('offer-tracking-status');
    function render() { status.textContent = enabled() ? 'Ad measurement is on.' : 'Ad measurement is off.'; }
    panel.querySelectorAll('[data-tracking-choice]').forEach(button => {
      button.addEventListener('click', () => {
        const choice = button.dataset.trackingChoice;
        if (!['accepted', 'declined'].includes(choice)) return;
        write(choiceName, choice);
        sync();
        render();
        panel.hidden = true;
        settings.focus();
      });
    });
    settings.addEventListener('click', () => { panel.hidden = false; panel.querySelector('button').focus(); });
    render();
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', setup, { once: true });
  else setup();
})();
