import test from 'node:test';
import assert from 'node:assert/strict';
import vm from 'node:vm';
import { readFileSync } from 'node:fs';
import { webcrypto } from 'node:crypto';

const source = readFileSync(new URL('./support-form.js', import.meta.url), 'utf8');
test('contact fields follow choice, including restored browser state', () => {
  const handlers = {};
  const preference = { value: 'anonymous', addEventListener: (event, fn) => { handlers[event] = fn; } };
  const email = {}, name = {}, fields = {};
  const form = { elements: { contact_preference: preference, email, name }, querySelector: () => fields };
  vm.runInNewContext(source, {
    document: { querySelector: () => form },
    window: { addEventListener: (event, fn) => { handlers[event] = fn; } },
  });
  assert.equal(fields.hidden, true);
  assert.equal(email.disabled, true);
  assert.equal(name.disabled, true);
  assert.equal(email.required, false);
  for (const choice of ['reply']) {
    preference.value = choice;
    handlers.change();
    assert.equal(fields.hidden, false);
    assert.equal(email.disabled, false);
    assert.equal(name.disabled, false);
    assert.equal(email.required, true);
  }
  preference.value = 'anonymous';
  handlers.pageshow();
  assert.equal(fields.hidden, true);
  assert.equal(email.disabled, true);
});

test('script is harmless on a page without the support form', () => {
  vm.runInNewContext(source, { document: { querySelector: () => null } });
});

const pendingKey = 'blowhorn-support-submission';

function formPage(storage, initialMessage = 'A problem to report.') {
  const handlers = {};
  const preference = { value: 'anonymous', addEventListener: (event, fn) => { handlers[event] = fn; } };
  const submissionId = { value: '' };
  const button = { disabled: false };
  const fields = {};
  const submitted = [];
  const form = {
    elements: { contact_preference: preference, email: {}, name: {}, submission_id: submissionId },
    message: initialMessage,
    querySelector: (selector) => selector === 'button[type="submit"]' ? button : fields,
    addEventListener: (event, fn) => { handlers[event] = fn; },
    submit() { submitted.push({ id: submissionId.value, message: form.message }); },
  };
  let timerCallback;
  vm.runInNewContext(source, {
    document: { querySelector: () => form },
    window: { addEventListener: (event, fn) => { handlers[event] = fn; } },
    crypto: webcrypto,
    TextEncoder,
    URLSearchParams,
    FormData: function () {
      return new URLSearchParams({ message: form.message, contact_preference: preference.value,
        source_page: '/support/', submission_id: submissionId.value });
    },
    sessionStorage: storage,
    setTimeout: (callback) => { timerCallback = callback; return 1; },
    clearTimeout: () => { timerCallback = null; },
  });
  form.requestSubmit = () => handlers.submit({ preventDefault() {} });
  return { form, submitted, button, submit: form.requestSubmit, restore: handlers.pageshow,
    timeout: () => { if (timerCallback) timerCallback(); } };
}

function sessionStorage() {
  const entries = new Map();
  return { getItem: (key) => entries.get(key) ?? null, setItem: (key, value) => entries.set(key, value),
    removeItem: (key) => entries.delete(key) };
}

test('double submit and a retry after interrupted navigation reuse a single submission ID', async () => {
  const storage = sessionStorage();
  const page = formPage(storage);
  const first = page.submit();
  const duplicate = page.submit();
  assert.equal(page.button.disabled, true);
  await Promise.all([first, duplicate]);
  assert.equal(page.submitted.length, 1);
  const id = page.submitted[0].id;
  assert.match(id, /^[0-9a-f-]{36}$/);
  assert.equal(JSON.parse(storage.getItem(pendingKey)).id, id);
  assert.ok(!storage.getItem(pendingKey).includes(page.form.message));
  page.timeout();
  await page.submit();
  assert.equal(page.submitted[1].id, id);
  const reloaded = formPage(storage);
  await reloaded.submit();
  assert.equal(reloaded.submitted[0].id, id);
});

test('an edited message and an accepted submission start fresh IDs', async () => {
  const storage = sessionStorage();
  const page = formPage(storage);
  await page.submit();
  const firstId = page.submitted[0].id;
  page.restore();
  page.form.message = 'A different problem.';
  await page.submit();
  const editedId = page.submitted[1].id;
  assert.notEqual(editedId, firstId);

  vm.runInNewContext(source, {
    document: { querySelector: (selector) => selector === '[data-support-submission-confirmed]' ? {} : null },
    sessionStorage: storage,
  });
  assert.equal(storage.getItem(pendingKey), null);
  page.restore();
  await page.submit();
  assert.notEqual(page.submitted[2].id, editedId);
});

test('unavailable session storage still protects retries within the current page', async () => {
  const storage = { getItem: () => null, setItem: () => { throw new Error('unavailable'); } };
  const page = formPage(storage);
  await page.submit();
  page.restore();
  await page.submit();
  assert.equal(page.submitted[0].id, page.submitted[1].id);
});
