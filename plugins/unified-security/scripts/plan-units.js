#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const IGNORE_DIRS = new Set([
  ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
  "__pycache__", "target", "vendor", ".terraform", ".security-runs"
]);

const REVIEW_EXTS = new Set([
  ".js", ".ts", ".jsx", ".tsx", ".py", ".go", ".rs", ".java", ".kt", ".rb",
  ".php", ".c", ".h", ".cpp", ".cs", ".swift", ".tf", ".tfvars", ".hcl",
  ".bicep", ".yml", ".yaml", ".json", ".toml", ".sh"
]);

function parseArgs(argv) {
  let repo = ".";
  let out = "";
  let unitSize = 12;
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--repo" && argv[i + 1]) repo = argv[++i];
    else if (argv[i] === "--out" && argv[i + 1]) out = argv[++i];
    else if (argv[i] === "--unit-size" && argv[i + 1]) unitSize = Math.max(1, parseInt(argv[++i], 10) || 12);
  }
  return { repo: path.resolve(repo), out: out ? path.resolve(out) : "", unitSize };
}

function collectFiles(dir, base, files, symlinks) {
  let entries;
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch {
    return;
  }
  entries.sort((a, b) => a.name.localeCompare(b.name));
  for (const entry of entries) {
    if (IGNORE_DIRS.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isSymbolicLink()) {
      symlinks.push(path.relative(base, full));
      continue;
    }
    if (entry.isDirectory()) {
      collectFiles(full, base, files, symlinks);
    } else if (entry.isFile()) {
      const ext = path.extname(entry.name).toLowerCase();
      const lower = entry.name.toLowerCase();
      if (REVIEW_EXTS.has(ext) || lower === "dockerfile") {
        files.push(path.relative(base, full).replace(/\\/g, "/"));
      }
    }
  }
}

function checkGitState(repo) {
  try {
    const status = execFileSync("git", ["-C", repo, "status", "--porcelain"], { encoding: "utf8" }).trim();
    const head = execFileSync("git", ["-C", repo, "rev-parse", "HEAD"], { encoding: "utf8" }).trim();
    return { isGitRepo: true, head, dirty: status.length > 0 };
  } catch {
    return { isGitRepo: false, head: null, dirty: false };
  }
}

function main() {
  const { repo, out, unitSize } = parseArgs(process.argv);
  const files = [];
  const symlinks = [];
  collectFiles(repo, repo, files, symlinks);

  const units = [];
  for (let i = 0; i < files.length; i += unitSize) {
    units.push({
      unitId: `unit-${String(Math.floor(i / unitSize) + 1).padStart(3, "0")}`,
      files: files.slice(i, i + unitSize)
    });
  }

  const plan = {
    schemaVersion: "1.0.0",
    generatedAt: new Date().toISOString(),
    repo,
    git: checkGitState(repo),
    unitSize,
    totalFiles: files.length,
    totalUnits: units.length,
    warnings: symlinks.length > 0 ? [`Skipped ${symlinks.length} symlink(s); resolve or review separately.`] : [],
    symlinks,
    units
  };

  const json = JSON.stringify(plan, null, 2) + "\n";
  if (out) {
    fs.mkdirSync(path.dirname(out), { recursive: true });
    fs.writeFileSync(out, json, "utf8");
    process.stdout.write(`Wrote ${units.length} unit(s) (${files.length} file(s)) to ${out}\n`);
  } else {
    process.stdout.write(json);
  }
}

main();
