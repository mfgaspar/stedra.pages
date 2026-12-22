# Adaptive Workflow Homepage Copy Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Explain the homepage's adaptive spec-driven workflow, support for custom test-driven flows, preferred coding-agent harnesses, and configurable human/automated steps.

**Architecture:** Update the existing static homepage hero description only. Keep the message in one paragraph and preserve its existing reviewable-branch and change-record claims.

**Tech Stack:** Static HTML; Python unittest suite and GitHub Pages build.

**Spec:** [2026-12-22-adaptive-workflows-design.md](../specs/2026-12-22-adaptive-workflows-design.md)

## Global Constraints

- “Do not imply that test-driven is a built-in workflow or that human review is removed.”
- “No other homepage or documentation copy changes are in scope.”
- Use the approved copy in the spec, including “preferred harness.”

## Review Focus

Not applicable: this is static marketing copy with no runtime inputs, branches, or user-controlled values.

---

### Task 1: Update the homepage hero description

**Files:**
- Modify: `index.html` (hero description paragraph)
- Test: `tests/test_docs.py` (existing site test suite; no new behavior tests needed for static copy)

**Interfaces:**
- Consumes: Approved copy from the spec.
- Produces: Homepage hero text describing the default spec-driven flow, custom test-driven flows, preferred harness, human gates, automated steps, and recorded changes.

- [ ] **Step 1: Replace the existing hero description** with the approved paragraph from the spec.

- [ ] **Step 2: Run the site tests**

Run: `python3 -m unittest discover -s tests`
Expected: PASS.

- [ ] **Step 3: Verify patch formatting**

Run: `git diff --check`
Expected: no output and exit code 0.
