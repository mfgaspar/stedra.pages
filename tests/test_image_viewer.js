const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const source = fs.readFileSync(path.resolve(__dirname, "../docs/image-viewer.js"), "utf8");
const context = vm.createContext({ document: { querySelector: () => null } });
vm.runInContext(source, context);
const { clampZoom, fitWidth } = context;

test("zoom stays between the fitted size and the maximum", () => {
  assert.equal(clampZoom(0.4), 1);
  assert.equal(clampZoom(1.005), 1);
  assert.equal(clampZoom(2), 2);
  assert.equal(clampZoom(50), 8);
});

test("diagrams fill the stage but screenshots are not enlarged past their size", () => {
  const stage = { width: 1000, height: 500 };

  assert.equal(fitWidth(stage, { width: 200, height: 100, scalable: true }), 1000);
  assert.equal(fitWidth(stage, { width: 200, height: 100, scalable: false }), 200);
  assert.equal(fitWidth(stage, { width: 100, height: 100, scalable: true }), 500);
});
