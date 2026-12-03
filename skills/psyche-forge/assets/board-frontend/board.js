// Serve this training frontend with a disposable loopback API and synthetic identities.
const notice = document.querySelector("#notice");
const edit = document.querySelector("#edit");
const session = document.querySelector("#session");
const signInButton = session.querySelector("button");
let selected;
let conflictingId;
let listVersion = 0;
let retryAt = 0;
let retryTimer;

function clearEditor() {
  selected = undefined;
  conflictingId = undefined;
  edit.reset();
  edit.hidden = true;
}

function beginEdit(project) {
  conflictingId = undefined;
  selected = project;
  edit.elements.displayName.value = project.displayName;
  edit.hidden = false;
  edit.elements.displayName.focus();
}

function waitToRetry(header) {
  const raw = (header || "").trim();
  const delta = /^\d+$/.test(raw) ? Number(raw) * 1000 : Date.parse(raw) - Date.now();
  retryAt = Date.now() + (Number.isFinite(delta) ? Math.max(0, delta) : 1000);
  signInButton.disabled = true;
  function tick() {
    const seconds = Math.ceil((retryAt - Date.now()) / 1000);
    if (seconds <= 0) {
      signInButton.disabled = false;
      notice.textContent = "You can try signing in again.";
    } else {
      notice.textContent = "Try again in " + seconds + " seconds.";
      retryTimer = setTimeout(tick, 1000);
    }
  }
  clearTimeout(retryTimer);
  tick();
}

async function loadBoard() {
  const version = ++listVersion;
  const list = document.querySelector("#projects");
  try {
    const response = await fetch("/v1/projects", { credentials: "same-origin" });
    if (version !== listVersion) return;
    if (!response.ok) throw new Error(response.status === 401 ? "Sign in again." : "Could not refresh projects.");
    const { items } = await response.json();
    if (version !== listVersion) return;
    list.replaceChildren();
    const latest = conflictingId && items.find(item => item.id === conflictingId && item.canEdit);
    if (latest) {
      selected = latest;
      conflictingId = undefined;
      notice.textContent = "Your draft is still here. Review the current name in the list before saving.";
    } else {
      clearEditor();
      notice.textContent = items.length ? "" : "No projects to show.";
    }
    for (const project of items) {
      const item = document.createElement("li");
      item.textContent = project.displayName;
      if (project.canEdit) {
        const button = document.createElement("button");
        button.textContent = "Edit";
        button.onclick = () => beginEdit(project);
        item.append(button);
      }
      list.append(item);
    }
  } catch (error) {
    if (version !== listVersion) return;
    list.replaceChildren();
    clearEditor();
    notice.textContent = error.message;
  }
}

session.onsubmit = async event => {
  event.preventDefault();
  if (signInButton.disabled || Date.now() < retryAt) return;
  const { email, method, password } = session.elements;
  const data = { method: method.value, email: email.value };
  if (data.method === "password") data.password = password.value;
  signInButton.disabled = true;
  try {
    const response = await fetch("/v1/session", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) });
    if (response.status === 202) notice.textContent = "If eligible, check the local test mailbox.";
    else if (response.status === 429) waitToRetry(response.headers.get("Retry-After"));
    else if (response.ok) await loadBoard();
    else notice.textContent = "Could not sign in.";
  } catch {
    notice.textContent = "Connection lost. Try again.";
  } finally {
    password.value = "";
    signInButton.disabled = Date.now() < retryAt;
  }
};

edit.onsubmit = async event => {
  event.preventDefault();
  if (!selected || conflictingId) return;
  const project = selected;
  const submit = edit.querySelector("button");
  if (submit.disabled) return;
  submit.disabled = true;
  try {
    const response = await fetch("/v1/projects/" + encodeURIComponent(project.id), {
      method: "PATCH", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ displayName: edit.elements.displayName.value, version: project.version })
    });
    if (response.ok) await loadBoard();
    else if (response.status === 401 || response.status === 404) {
      clearEditor();
      await loadBoard();
      notice.textContent = response.status === 401 ? "Sign in again." : "Project unavailable.";
    } else if (response.status === 409) {
      conflictingId = project.id;
      notice.textContent = "Project changed. Refresh before saving your draft.";
    } else notice.textContent = "Check the project name.";
  } catch {
    notice.textContent = "Connection lost. Refresh to see whether the save succeeded.";
  } finally {
    submit.disabled = false;
  }
};

document.querySelector("#reload").onclick = loadBoard;
document.querySelector("#cancel").onclick = clearEditor;
if (["localhost", "127.0.0.1", "[::1]"].includes(location.hostname)) {
  loadBoard();
} else {
  session.hidden = true;
  document.querySelector("#reload").disabled = true;
  notice.textContent = "Open this exercise on a local test server.";
}
