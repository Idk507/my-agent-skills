// SessionStart (startup, resume, clear, compact): inject the memory index and handoff note.
const fs = require('fs');
const path = require('path');
const { run, context } = require('./lib');

run((input) => {
  const dir = path.join(process.env.CLAUDE_PROJECT_DIR || input.cwd || '.', '.claude', 'memory');
  const parts = [['INDEX.md', 6000], ['handoff.md', 3000]].flatMap(([name, cap]) => {
    try { return [`## .claude/memory/${name}\n${fs.readFileSync(path.join(dir, name), 'utf8').slice(0, cap)}`]; }
    catch { return []; }
  });
  if (parts.length) context('SessionStart', `Project memory (background notes, may be stale):\n\n${parts.join('\n\n')}`);
});
