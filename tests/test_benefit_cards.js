const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const root = path.resolve(__dirname, "..");

function fakeElement(initialAttributes = {}) {
  const attributes = new Map(Object.entries(initialAttributes));
  const listeners = new Map();

  return {
    textContent: "",
    addEventListener(type, listener) {
      listeners.set(type, listener);
    },
    dispatch(type, event = {}) {
      const listener = listeners.get(type);
      if (listener) listener({ target: this, ...event });
    },
    getAttribute(name) {
      return attributes.get(name) ?? null;
    },
    setAttribute(name, value) {
      attributes.set(name, value);
    },
  };
}

function fakeCard() {
  const button = fakeElement({ "aria-expanded": "false" });
  button.textContent = "Why this helps";
  const front = fakeElement({ "aria-hidden": "false" });
  const back = fakeElement({ "aria-hidden": "true" });
  const listeners = new Map();
  const card = {
    dataset: { flipped: "false" },
    addEventListener(type, listener) {
      listeners.set(type, listener);
    },
    contains(element) {
      return element === button || element === front || element === back;
    },
    dispatch(type, event = {}) {
      const listener = listeners.get(type);
      if (listener) listener({ target: this, ...event });
    },
    querySelector(selector) {
      return {
        ".benefit-front": front,
        ".benefit-back": back,
        ".benefit-flip": button,
      }[selector] ?? null;
    },
  };

  return { card, button, front, back };
}

function loadSite(cards) {
  const source = fs.readFileSync(path.join(root, "site.js"), "utf8");
  vm.runInNewContext(source, {
    document: {
      activeElement: null,
      querySelector: () => null,
      querySelectorAll(selector) {
        if (selector === "button[data-copy]") return [];
        if (selector === ".benefit-card") return cards.map(({ card }) => card);
        return [];
      },
    },
  });
}

function assertCardState({ card, button, front, back }, flipped) {
  const expected = String(flipped);
  assert.equal(card.dataset.flipped, expected);
  assert.equal(button.getAttribute("aria-expanded"), expected);
  assert.equal(front.getAttribute("aria-hidden"), expected);
  assert.equal(back.getAttribute("aria-hidden"), String(!flipped));
  assert.equal(button.textContent, flipped ? "Back to overview" : "Why this helps");
}

test("mouse hover flips a card and pointer leave returns it to the front", () => {
  const [first] = [fakeCard()];
  loadSite([first]);

  first.card.dispatch("pointerenter", { pointerType: "mouse" });
  assertCardState(first, true);

  first.card.dispatch("pointerleave", { pointerType: "mouse" });
  assertCardState(first, false);
});

test("keyboard-visible focus flips a card and focusout returns it", () => {
  const [first] = [fakeCard()];
  loadSite([first]);

  first.card.dispatch("focusin", {
    target: { matches: selector => selector === ":focus-visible" },
  });
  assertCardState(first, true);

  first.card.dispatch("focusout", { relatedTarget: null });
  assertCardState(first, false);
});

test("touch click toggles and persists the card until the next click", () => {
  const [first] = [fakeCard()];
  loadSite([first]);

  first.card.dispatch("pointerenter", { pointerType: "touch" });
  assertCardState(first, false);

  first.button.dispatch("click");
  assertCardState(first, true);
  first.card.dispatch("pointerleave", { pointerType: "touch" });
  assertCardState(first, true);

  first.button.dispatch("click");
  assertCardState(first, false);
});

test("flipping one card leaves other cards unchanged", () => {
  const first = fakeCard();
  const second = fakeCard();
  loadSite([first, second]);

  first.card.dispatch("pointerenter", { pointerType: "mouse" });

  assertCardState(first, true);
  assertCardState(second, false);
});
