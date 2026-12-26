const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const source = fs.readFileSync(path.resolve(__dirname, "../promo-video.js"), "utf8");

function loadPromoVideo({ reducedMotion = false, hasObserver = true, play } = {}) {
  const observers = [];
  const documentListeners = new Map();
  const windowListeners = new Map();
  const videoListeners = new Map();
  const video = {
    muted: false,
    paused: true,
    playCalls: 0,
    pauseCalls: 0,
    play() {
      this.playCalls += 1;
      return (play ? play() : Promise.resolve()).then(() => {
        this.paused = false;
        this.emit("play");
      });
    },
    pause() {
      if (this.paused) return;
      this.pauseCalls += 1;
      this.paused = true;
      this.emit("pause");
    },
    addEventListener(type, listener) {
      const listeners = videoListeners.get(type) ?? [];
      listeners.push(listener);
      videoListeners.set(type, listeners);
    },
    emit(type) {
      for (const listener of videoListeners.get(type) ?? []) listener();
    },
  };
  const status = { hidden: true, textContent: "" };

  class FakeIntersectionObserver {
    constructor(callback, options) {
      this.callback = callback;
      this.options = options;
      this.target = null;
      this.disconnected = false;
      observers.push(this);
    }

    observe(target) {
      this.target = target;
    }

    disconnect() {
      this.disconnected = true;
    }

    trigger(isIntersecting) {
      this.callback([{ target: this.target, isIntersecting }]);
    }
  }

  const context = {
    document: {
      hidden: false,
      querySelector(selector) {
        if (selector === ".promo-video video") return video;
        if (selector === "[data-promo-video-status]") return status;
        return null;
      },
      addEventListener(type, listener) {
        documentListeners.set(type, listener);
      },
    },
    window: {
      innerHeight: 1000,
      addEventListener(type, listener) {
        windowListeners.set(type, listener);
      },
    },
    matchMedia: () => ({ matches: reducedMotion }),
    console: { warn() {} },
  };
  if (hasObserver) context.IntersectionObserver = FakeIntersectionObserver;

  vm.runInContext(source, vm.createContext(context));
  return { context, documentListeners, observers, status, video, windowListeners };
}

test("starts muted when the video enters the center band", async () => {
  const { observers, video } = loadPromoVideo();
  const observer = observers[0];

  assert.equal(observer.options.rootMargin, "-450px 0px -450px 0px");
  observer.trigger(true);
  await Promise.resolve();

  assert.equal(video.muted, true);
  assert.equal(video.playCalls, 1);
  observer.trigger(true);
  assert.equal(video.playCalls, 1);
});

test("does not restart after a manual pause until the video re-enters the band", async () => {
  const { observers, video } = loadPromoVideo();
  const observer = observers[0];

  observer.trigger(true);
  await Promise.resolve();
  video.pause();
  observer.trigger(true);
  assert.equal(video.playCalls, 1);

  observer.trigger(false);
  observer.trigger(true);
  await Promise.resolve();
  assert.equal(video.playCalls, 2);
});

test("pauses when the video leaves the center band", async () => {
  const { observers, video } = loadPromoVideo();
  const observer = observers[0];

  observer.trigger(true);
  await Promise.resolve();
  observer.trigger(false);

  assert.equal(video.pauseCalls, 1);
});

test("does not autoplay when reduced motion is requested", () => {
  const { observers, video } = loadPromoVideo({ reducedMotion: true });

  assert.equal(observers.length, 0);
  assert.equal(video.playCalls, 0);
});

test("keeps playback manual when IntersectionObserver is unavailable", () => {
  const { observers, video } = loadPromoVideo({ hasObserver: false });

  assert.equal(observers.length, 0);
  assert.equal(video.playCalls, 0);
});

test("pauses while hidden and observes the center again when visible", async () => {
  const { context, documentListeners, observers, video } = loadPromoVideo();
  const initialObserver = observers[0];

  initialObserver.trigger(true);
  await Promise.resolve();
  context.document.hidden = true;
  documentListeners.get("visibilitychange")();
  assert.equal(video.pauseCalls, 1);

  context.document.hidden = false;
  documentListeners.get("visibilitychange")();
  assert.equal(initialObserver.disconnected, true);
  assert.equal(observers.length, 2);
  observers[1].trigger(true);
  await Promise.resolve();
  assert.equal(video.playCalls, 2);
});

test("recalculates the center band after a viewport resize", () => {
  const { observers, context, windowListeners } = loadPromoVideo();
  const initialObserver = observers[0];

  context.window.innerHeight = 800;
  windowListeners.get("resize")();

  assert.equal(initialObserver.disconnected, true);
  assert.equal(observers[1].options.rootMargin, "-360px 0px -360px 0px");
});

test("announces when the browser rejects automatic playback", async () => {
  const blocked = new Error("Autoplay blocked");
  blocked.name = "NotAllowedError";
  const { observers, status } = loadPromoVideo({ play: () => Promise.reject(blocked) });

  observers[0].trigger(true);
  await new Promise((resolve) => setImmediate(resolve));

  assert.equal(status.hidden, false);
  assert.match(status.textContent, /Use the video controls to start manually/);
});
