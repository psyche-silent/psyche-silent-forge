// Run the shipped consumer against synthetic responses. No network or browser dependency.
const assert = require("node:assert/strict");
const { readFileSync } = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");
const vm = require("node:vm");
const source = readFileSync(path.join(__dirname, "../assets/board-frontend/board.js"), "utf8");

function element() {
  return {
    children: [], value: "", disabled: false, hidden: false, textContent: "",
    append(child) { this.children.push(child); },
    replaceChildren() { this.children = []; },
    focus() {},
    reset() { for (const input of Object.values(this.elements)) input.value = ""; },
    querySelector() { return this.button; }
  };
}

function response(status, body, headers = {}) {
  return { status, ok: status >= 200 && status < 300, json: async () => body,
           headers: { get: name => headers[name] ?? null } };
}

async function load(responses, hostname = "localhost") {
  const nodes = Object.fromEntries(["notice", "edit", "session", "projects", "reload", "cancel"]
    .map(id => ["#" + id, element()]));
  const edit = nodes["#edit"], session = nodes["#session"];
  edit.elements = { displayName: element() };
  session.elements = { email: element(), method: element(), password: element() };
  session.button = element();
  edit.button = element();
  const calls = [];
  const context = {
    document: { querySelector: key => nodes[key], createElement: element },
    fetch: async (url, options) => {
      calls.push({ url, options });
      assert.ok(responses.length, "unexpected request to " + url);
      return responses.shift();
    },
    location: { hostname }, Date, clearTimeout() {}, setTimeout() { return 1; },
  };
  vm.runInNewContext(source, context);
  await new Promise(resolve => setImmediate(resolve));
  return { nodes, edit, session, calls };
}

const event = { preventDefault() {} };
const board = (version = 7) => response(200, { items: [{ id: "1", displayName: "First", canEdit: true, version }] });

test("a conflicting draft survives refresh and uses the refreshed version", async () => {
  const { nodes, edit, calls } = await load([board(), response(409), board(8), response(200), board(9)]);
  nodes["#projects"].children[0].children[0].onclick();
  edit.elements.displayName.value = "Draft";
  await edit.onsubmit(event);
  await nodes["#reload"].onclick();
  assert.equal(edit.elements.displayName.value, "Draft");
  assert.equal(edit.hidden, false);
  await edit.onsubmit(event);
  const patch = calls.filter(c => c.options.method === "PATCH").at(-1);
  assert.deepEqual(JSON.parse(patch.options.body), { displayName: "Draft", version: 8 });
});

test("loss of authorization clears both old rows and the private draft", async () => {
  const { nodes, edit, calls } = await load([board(), response(401), response(401)]);
  nodes["#projects"].children[0].children[0].onclick();
  edit.elements.displayName.value = "Private draft";
  await edit.onsubmit(event);
  assert.equal(edit.hidden, true);
  assert.equal(edit.elements.displayName.value, "");
  assert.equal(nodes["#projects"].children.length, 0);
  await edit.onsubmit(event);
  assert.equal(calls.length, 3);
});

test("429 keeps the sign-in button disabled during Retry-After", async () => {
  const { session, calls } = await load([board(), response(429, {}, { "Retry-After": "60" })]);
  session.elements.method.value = "password";
  session.elements.password.value = "synthetic-only";
  await session.onsubmit(event);
  assert.equal(session.elements.password.value, "");
  assert.equal(session.button.disabled, true);
  await session.onsubmit(event);
  assert.equal(calls.length, 2);
});

test("link sign-in sends the link branch only", async () => {
  const { nodes, session, calls } = await load([board(), response(202)]);
  session.elements.method.value = "link";
  session.elements.email.value = "member@example.test";
  session.elements.password.value = "discarded";
  await session.onsubmit(event);
  assert.deepEqual(JSON.parse(calls[1].options.body), { method: "link", email: "member@example.test" });
  assert.match(nodes["#notice"].textContent, /mailbox/);
});

test("the frontend opens externally as a passive fixture", async () => {
  const { session, calls } = await load([], "example.test");
  assert.equal(calls.length, 0);
  assert.equal(session.hidden, true);
});
