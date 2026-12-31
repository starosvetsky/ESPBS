/* Loaded only once SMTP has been configured and tested. */
(function () {
  'use strict';
  var receiptKey = 'energostor-lead-receipt';
  var receipt = document.querySelector('[data-lead-receipt]');
  if (receipt) {
    try {
      var saved = sessionStorage.getItem(receiptKey);
      sessionStorage.removeItem(receiptKey);
      var details = JSON.parse(saved);
      if (details && Date.now() - details.time < 300000 && details.time <= Date.now()) {
        details.date = new Intl.DateTimeFormat('ru-RU', {
          dateStyle: 'long', timeStyle: 'short'
        }).format(new Date(details.time));
        receipt.querySelectorAll('[data-receipt-field]').forEach(function (field) {
          var value = details[field.dataset.receiptField];
          if (typeof value !== 'string' || !value) return;
          field.textContent = value;
          field.parentElement.hidden = false;
        });
        receipt.hidden = false;
        receipt.querySelector('[data-receipt-print]')?.addEventListener('click', function () {
          window.print();
        });
      }
    } catch (_) {
      // The confirmation page also works with storage disabled.
    }
  }
  document.addEventListener('click', function (event) {
    var opener = event.target.closest('[data-modal-open]');
    var message = document.querySelector('#lead-form textarea[name="message"]');
    if (!opener || !message) return;
    var previous = message.dataset.productPrefill || '';
    if (previous && message.value.startsWith(previous)) {
      message.value = message.value.slice(previous.length);
    }
    var product = opener.dataset.leadProduct;
    var prefix = product ? 'Запрос КП: ' + product + '\n\n' : '';
    message.value = prefix + message.value;
    message.dataset.productPrefill = prefix;
  }, true);
  document.addEventListener('submit', async function (event) {
    var form = event.target;
    if (!form.matches('#lead-form, .consultation-form')) return;
    event.preventDefault();
    event.stopImmediatePropagation();
    if (!form.reportValidity() || form.dataset.sending) return;
    var button = form.querySelector('[type="submit"]');
    var status = form.querySelector('[role="status"]');
    if (!status) {
      status = document.createElement('div');
      status.setAttribute('role', 'status');
      status.setAttribute('aria-live', 'polite');
      form.appendChild(status);
    }
    var label = button.textContent;
    form.dataset.sending = 'true'; button.disabled = true;
    button.textContent = 'Отправляем…'; status.textContent = '';
    var abort = new AbortController();
    var timer = setTimeout(function () { abort.abort(); }, 25000);
    try {
      var payload = new FormData(form);
      var response = await fetch(form.action, {
        method: 'POST', body: payload, signal: abort.signal,
        headers: { 'Accept': 'application/json' }
      });
      var result = await response.json();
      if (response.status !== 200 || result?.ok !== true) {
        throw new Error(result?.message || 'Не удалось отправить заявку.');
      }
      try {
        var confirmation = {time: Date.now()};
        ['subject', 'name', 'company', 'phone', 'email', 'message'].forEach(function (name) {
          var value = payload.get(name);
          if (typeof value === 'string') confirmation[name] = value.trim();
        });
        sessionStorage.setItem(receiptKey, JSON.stringify(confirmation));
      } catch (_) {
        // A successful submission can still redirect without its local summary.
      }
      if (typeof window.ym === 'function') {
        // Give the hit time to leave the page without holding up confirmation.
        await new Promise(function (resolve) {
          var fallback = setTimeout(resolve, 600);
          try {
            window.ym(106953110, 'reachGoal', 'lead_success', {}, function () {
              clearTimeout(fallback);
              resolve();
            });
          } catch (_) {
            clearTimeout(fallback);
            resolve();
          }
        });
      }
      window.location.assign('/spasibo');
    } catch (error) {
      status.textContent = error.name === 'AbortError' ? 'Ответ сервера не получен. Уточните получение заявки по телефону 8 (812) 200-93-40.' : (error.message + ' Можно написать на info@energostor.ru.');
    } finally {
      clearTimeout(timer); delete form.dataset.sending;
      button.disabled = false; button.textContent = label;
    }
  }, true);
}());
