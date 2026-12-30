---
name: playwright-generator
description: "Reads specs/*.md and emits reliable, role-locator-first Playwright .spec.ts/.py tests."
model: sonnet
tools: Read, Grep, Glob, Edit, Write, Bash
skills: playwright-browser-testing
maxTurns: 25
source: https://playwright.dev/docs/test-agents
---
# Subagent: `playwright-generator`
Convert approved `specs/*.md` into isolated Playwright tests following strict role-first locators and web-first assertions. Run the generated test and report real output.
