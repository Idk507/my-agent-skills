#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const IGNORE_DIRS = new Set([
  ".git", "node_modules", "dist", "build", ".next", ".venv", "venv",
  "__pycache__", "target", "vendor", ".terraform", ".security-runs"
]);

const EXT_GROUPS = {
  code: new Set([".js", ".ts", ".jsx", ".tsx", ".py", ".go", ".rs", ".java", ".kt", ".rb", ".php", ".c", ".h", ".cpp", ".cs", ".swift"]),
  iac: new Set([".tf", ".tfvars", ".hcl", ".bicep", ".pkr.hcl"]),
  config: new Set([".yml", ".yaml", ".json", ".toml", ".ini", ".dockerfile"]),
  skill: new Set([".md"])
};

function parseArgs(argv) {
  let repo = ".";
  let unitSize = 12;
  for (let i = 2; i < argv.length; i++) {
    if (argv[i] === "--repo" && argv[i + 1]) repo = argv[++i];
    else if (argv[i] === "--unit-size" && argv[i + 1]) unitSize = Math.max(1, parseInt(argv[++i], 10) || 12);
  }
  return { repo: path.resolve(repo), unitSize };
}

function walk(dir, out, flags) {
  let entries;
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch {
    return;
  }
  for (const entry of entries) {
    if (IGNORE_DIRS.has(entry.name)) continue;
    const full = path.join(dir, entry.name);
    if (entry.isSymbolicLink()) {
      flags.symlinks.push(full);
      continue;
    }
    if (entry.isDirectory()) {
      walk(full, out, flags);
    } else if (entry.isFile()) {
      out.push(full);
    }
  }
}

function main() {
  const { repo, unitSize } = parseArgs(process.argv);
  const files = [];
  const flags = { symlinks: [] };
  walk(repo, files, flags);

  const counts = { total: files.length, code: 0, iac: 0, config: 0, skill: 0, other: 0 };
  const domains = new Set();

  for (const f of files) {
    const base = path.basename(f).toLowerCase();
    const ext = path.extname(f).toLowerCase();
    const rel = path.relative(repo, f).replace(/\\/g, "/").toLowerCase();

    if (EXT_GROUPS.iac.has(ext)) {
      counts.iac++;
      domains.add("references/cloud-and-iac.md");
    } else if (EXT_GROUPS.code.has(ext)) {
      counts.code++;
      domains.add("references/appsec-and-api.md");
    } else if (EXT_GROUPS.config.has(ext) || base === "dockerfile") {
      counts.config++;
    } else if (EXT_GROUPS.skill.has(ext)) {
      counts.skill++;
    } else {
      counts.other++;
    }

    if (rel.includes(".github/workflows") || base === "package-lock.json" || base === "poetry.lock" || base === "go.sum" || base === "cargo.lock") {
      domains.add("references/supply-chain-and-ai.md");
    }
    if (rel.includes("k8s") || rel.includes("kubernetes") || rel.includes("helm") || base === "dockerfile" || base === "docker-compose.yml") {
      domains.add("references/cloud-and-iac.md");
    }
    if (rel.includes("wrangler") || rel.includes("cloudflare") || rel.includes("turnstile") || rel.includes("gateway")) {
      domains.add("references/edge-and-zerotrust.md");
    }
    if (rel.includes("mcp") || base === "skill.md" || rel.includes("agent") || rel.includes("prompt") || rel.includes("llm")) {
      domains.add("references/supply-chain-and-ai.md");
    }
  }

  const reviewable = counts.code + counts.iac + counts.config;
  const units = Math.max(reviewable > 0 ? 1 : 0, Math.ceil(reviewable / unitSize));
  const estReviewers = units;
  const estVerifiers = Math.max(1, Math.ceil(units * 0.25));
  const estCrossUnit = units > 1 ? 1 : 0;

  const result = {
    repo,
    unitSize,
    counts,
    estimatedUnits: units,
    estimatedAgents: {
      unitReviewers: estReviewers,
      verifiers: estVerifiers,
      crossUnitAnalysts: estCrossUnit,
      total: estReviewers + estVerifiers + estCrossUnit
    },
    recommendedReferences: Array.from(domains).sort(),
    hasThreatModel: fs.existsSync(path.join(repo, ".security", "THREAT-MODEL.md")) || fs.existsSync(path.join(repo, "THREAT-MODEL.md")),
    hasSecurityPolicy: fs.existsSync(path.join(repo, "SECURITY.md")),
    symlinkWarnings: flags.symlinks.slice(0, 10)
  };

  process.stdout.write(JSON.stringify(result, null, 2) + "\n");
}

main();
