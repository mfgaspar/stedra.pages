const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const context = vm.createContext({});
vm.runInContext(fs.readFileSync(path.resolve(__dirname, "../docs/reading.js"), "utf8"), context);
const { currentSection } = context;

test("the outline marks the last section that reached the reading line", () => {
  assert.equal(currentSection([300, 900], 200), -1);
  assert.equal(currentSection([-400, 150, 900], 200), 1);
  assert.equal(currentSection([-900, -400, -10], 200), 2);
});
