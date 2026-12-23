const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const root = path.resolve(__dirname, "..");
const scriptPath = path.join(root, "external-links.js");
const pageOrigin = "https://stedra.example/";

function createAnchor(href) {
  const anchor = {
    href: new URL(href, pageOrigin).href,
    target: "",
    rel: new Set(),
  };
  anchor.relList = {
    add(...tokens) {
      for (const token of tokens) anchor.rel.add(token);
    },
  };
  return anchor;
}

function runExternalLinkScript(anchors) {
  const anchorList = anchors.map(createAnchor);
  const script = fs.readFileSync(scriptPath, "utf8");

  vm.runInNewContext(script, {
    document: { querySelectorAll: () => anchorList },
    location: { href: pageOrigin, origin: new URL(pageOrigin).origin },
    URL,
  });

  return anchorList;
}

test("external HTTP and HTTPS links open safely in a new tab", () => {
  const anchors = runExternalLinkScript([
    "http://example.com/page",
    "https://github.com/mfgaspar/stedra",
  ]);

  for (const anchor of anchors) {
    assert.equal(anchor.target, "_blank");
    assert.deepEqual([...anchor.rel], ["noopener", "noreferrer"]);
  }
});

test("same-origin absolute and relative links remain unchanged", () => {
  const anchors = runExternalLinkScript([
    "https://stedra.example/docs/",
    "/docs/install/",
  ]);

  for (const anchor of anchors) {
    assert.equal(anchor.target, "");
    assert.deepEqual([...anchor.rel], []);
  }
});

test("mailto and fragment links remain unchanged", () => {
  const anchors = runExternalLinkScript([
    "mailto:help@example.com",
    "#install",
  ]);

  for (const anchor of anchors) {
    assert.equal(anchor.target, "");
    assert.deepEqual([...anchor.rel], []);
  }
});

test("homepage and docs template load the shared script", () => {
  const homepage = fs.readFileSync(path.join(root, "index.html"), "utf8");
  const docsTemplate = fs.readFileSync(
    path.join(root, "scripts/docs_page.html"),
    "utf8",
  );

  assert.match(homepage, /<script src="\.\/external-links\.js" defer><\/script>/);
  assert.match(
    docsTemplate,
    /<script src="\$root\/external-links\.js" defer><\/script>/,
  );
});
