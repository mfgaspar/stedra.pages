const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const test = require("node:test");

const source = fs.readFileSync(path.resolve(__dirname, "../run-demo.js"), "utf8");
const context = vm.createContext({ document: { querySelector: () => null } });
vm.runInContext(source, context);
const { createRun } = context;

test("a run stops at a gate and continues only after approval", () => {
  const run = createRun(3, [0]);

  run.finishStep();
  assert.equal(run.phase, "paused");
  assert.equal(run.gateState(0), "waiting");
  run.finishStep();
  assert.equal(run.step, 0);

  run.approve();
  assert.equal(run.step, 1);
  assert.equal(run.gateState(0), "open");
});

test("a run without gates goes straight to done", () => {
  const run = createRun(3, []);

  run.finishStep();
  run.finishStep();
  run.finishStep();

  assert.equal(run.phase, "done");
  assert.deepEqual([0, 1, 2].map(run.stepState), ["done", "done", "done"]);
});

test("removing the gate a run is waiting at releases it", () => {
  const run = createRun(3, [0]);

  run.finishStep();
  run.toggleGate(0);

  assert.equal(run.phase, "running");
  assert.equal(run.step, 1);
  assert.equal(run.gateState(0), "off");
});

test("a gate added ahead of the current step stops the run there", () => {
  const run = createRun(3, []);

  run.toggleGate(1);
  assert.equal(run.gateState(1), "closed");
  run.finishStep();
  run.finishStep();

  assert.equal(run.phase, "paused");
  assert.equal(run.step, 1);
});

test("running again keeps the visitor's gates", () => {
  const run = createRun(2, [0]);

  run.finishStep();
  run.approve();
  run.finishStep();
  assert.equal(run.phase, "done");
  run.restart();

  assert.equal(run.step, 0);
  assert.equal(run.gateState(0), "closed");
});
