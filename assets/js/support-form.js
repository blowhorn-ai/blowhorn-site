// Progressive enhancement. The Worker validates the message and atomically
// reserves a submission ID before creating its case.
const pendingKey = 'blowhorn-support-submission';
const form = document.querySelector('form[name="support"]');
if (form) {
  const preference = form.elements.contact_preference;
  const fields = form.querySelector('[data-support-contact-fields]');
  const email = form.elements.email;
  const name = form.elements.name;
  const update = () => {
    const anonymous = preference.value === 'anonymous';
    fields.hidden = anonymous;
    email.disabled = anonymous;
    name.disabled = anonymous;
    email.required = !anonymous;
  };
  preference.addEventListener('change', update);
  const submissionId = form.elements.submission_id;
  const submitButton = form.querySelector('button[type="submit"]');
  let submitting = false;
  let pending = null;
  let storageAvailable = true;
  let timer = null;

  const unlock = () => {
    submitting = false;
    if (submitButton) submitButton.disabled = false;
    if (timer !== null) { clearTimeout(timer); timer = null; }
  };
  const readPending = () => {
    if (!storageAvailable) return pending;
    try { return JSON.parse(sessionStorage.getItem(pendingKey)); }
    catch { storageAvailable = false; return pending; }
  };
  const rememberPending = (value) => {
    pending = value;
    try { sessionStorage.setItem(pendingKey, JSON.stringify(value)); }
    catch { storageAvailable = false; }
  };
  const serializedMessage = () => {
    const data = new FormData(form);
    data.delete('submission_id');
    return new URLSearchParams(data).toString();
  };
  const fingerprintMessage = async (message) => {
    const bytes = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(message));
    return Array.from(new Uint8Array(bytes), (byte) => byte.toString(16).padStart(2, '0')).join('');
  };

  // The native POST still follows the Worker's redirect. Retain the ID in
  // sessionStorage until the thanks page confirms acceptance. A fingerprint
  // distinguishes edited messages without storing the message itself.
  if (submissionId && globalThis.crypto?.randomUUID && globalThis.crypto.subtle) {
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      if (submitting) return;
      submitting = true;
      if (submitButton) submitButton.disabled = true;
      try {
        const message = serializedMessage();
        const fingerprint = await fingerprintMessage(message);
        if (serializedMessage() !== message) {
          unlock();
          form.requestSubmit();
          return;
        }
        const previous = readPending();
        if (!previous || previous.fingerprint !== fingerprint || typeof previous.id !== 'string') {
          rememberPending({ id: crypto.randomUUID(), fingerprint });
        } else {
          pending = previous;
        }
        submissionId.value = pending.id;
      } catch {
        // Keep the form usable if browser storage or cryptography fails.
        if (!submissionId.value) {
          try { submissionId.value = crypto.randomUUID(); } catch { /* allow native submission */ }
        }
      }
      try {
        form.submit();
        // A stopped navigation can leave the original page open. A later click
        // reuses the same ID even if the first request is still being forwarded.
        timer = setTimeout(unlock, 15000);
      } catch { unlock(); }
    });
  }
  window.addEventListener('pageshow', () => { unlock(); update(); });
  update();
} else if (document.querySelector('[data-support-submission-confirmed]')) {
  try { sessionStorage.removeItem(pendingKey); } catch { /* storage may be unavailable */ }
}
