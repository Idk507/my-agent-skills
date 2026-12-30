#!/usr/bin/env node
"use strict";

const fs = require("fs");

const VALID_SEVERITIES = new Set(["critical", "high", "medium", "low", "info"]);
const VALID_STATUSES = new Set(["candidate", "confirmed", "refuted", "needs_validation", "hardening_note"]);
const VALID_DOMAINS = new Set(["appsec", "api", "cloud", "iac", "edge", "supply-chain", "ai", "skill", "cicd"]);

function detectDuplicateKeys(raw) {
  const errors = [];
  let i = 0;
  const len = raw.length;

  function skipWs() {
    while (i < len && /\s/.test(raw[i])) i++;
  }

  function parseString() {
    if (raw[i] !== '"') throw new Error(`Expected '"' at index ${i}`);
    i++;
    let s = "";
    while (i < len) {
      const ch = raw[i++];
      if (ch === "\\") {
        const esc = raw[i++];
        if (esc === "u") {
          s += raw.slice(i, i + 4);
          i += 4;
        } else {
          s += esc;
        }
      } else if (ch === '"') {
        return s;
      } else {
        s += ch;
      }
    }
    throw new Error("Unterminated string");
  }

  function parseValue(pathStr) {
    skipWs();
    const ch = raw[i];
    if (ch === "{") {
      i++;
      const seen = new Set();
      skipWs();
      if (raw[i] === "}") { i++; return; }
      while (i < len) {
        skipWs();
        const key = parseString();
        if (seen.has(key)) errors.push(`Duplicate JSON key "${key}" at ${pathStr || "$"}`);
        seen.add(key);
        skipWs();
        if (raw[i] !== ":") throw new Error(`Expected ':' at index ${i}`);
        i++;
        parseValue(pathStr ? `${pathStr}.${key}` : key);
        skipWs();
        if (raw[i] === ",") { i++; continue; }
        if (raw[i] === "}") { i++; return; }
        throw new Error(`Expected ',' or '}' at index ${i}`);
      }
    } else if (ch === "[") {
      i++;
      skipWs();
      if (raw[i] === "]") { i++; return; }
      let idx = 0;
      while (i < len) {
        parseValue(`${pathStr}[${idx++}]`);
        skipWs();
        if (raw[i] === ",") { i++; continue; }
        if (raw[i] === "]") { i++; return; }
        throw new Error(`Expected ',' or ']' at index ${i}`);
      }
    } else if (ch === '"') {
      parseString();
    } else {
      while (i < len && !/[\s,\]}]/.test(raw[i])) i++;
    }
  }

  parseValue("");
  return errors;
}

function validate(filePath) {
  const raw = fs.readFileSync(filePath, "utf8");
  const dupErrors = detectDuplicateKeys(raw);
  if (dupErrors.length > 0) return dupErrors;

  const data = JSON.parse(raw);
  const errors = [];

  if (!data || typeof data !== "object" || !Array.isArray(data.findings)) {
    return ["Root JSON must contain a 'findings' array."];
  }

  const seenIds = new Set();
  data.findings.forEach((f, idx) => {
    const p = `findings[${idx}]`;
    for (const req of ["id", "title", "domain", "severity", "status", "file", "evidence", "reporter"]) {
      if (typeof f[req] !== "string" || f[req].trim() === "") {
        errors.push(`${p}: missing or empty required string field '${req}'`);
      }
    }
    if (f.id) {
      if (seenIds.has(f.id)) errors.push(`${p}: duplicate finding id '${f.id}'`);
      seenIds.add(f.id);
    }
    if (f.severity && !VALID_SEVERITIES.has(f.severity)) {
      errors.push(`${p}: invalid severity '${f.severity}'`);
    }
    if (f.status && !VALID_STATUSES.has(f.status)) {
      errors.push(`${p}: invalid status '${f.status}'`);
    }
    if (f.domain && !VALID_DOMAINS.has(f.domain)) {
      errors.push(`${p}: invalid domain '${f.domain}'`);
    }
    if (f.status === "confirmed") {
      if (!f.verifier || typeof f.verifier !== "string" || f.verifier.trim() === "") {
        errors.push(`${p}: confirmed finding requires a non-empty 'verifier'`);
      } else if (f.verifier === f.reporter) {
        errors.push(`${p}: verifier must be independent (cannot equal reporter '${f.reporter}')`);
      }
    }
  });

  return errors;
}

function main() {
  const filePath = process.argv[2];
  if (!filePath) {
    process.stderr.write("Usage: node validate-findings.cjs <findings.json>\n");
    process.exit(2);
  }
  const errors = validate(filePath);
  if (errors.length > 0) {
    for (const e of errors) process.stderr.write(`ERROR: ${e}\n`);
    process.exit(1);
  }
  process.stdout.write(`OK: ${filePath} passed duplicate-key, schema, and semantic checks.\n`);
}

main();
