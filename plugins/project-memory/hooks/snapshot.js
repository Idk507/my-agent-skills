// PreCompact: record branch and uncommitted files in handoff.md. Only if .claude/memory already exists.
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');
const { run } = require('./lib');

run((input) => {
  const root = process.env.CLAUDE_PROJECT_DIR || input.cwd || '.';
  const dir = path.join(root, '.claude', 'memory');
  if (!fs.existsSync(dir)) return;
  const git = (...a) => { try { return execFileSync('git', a, { cwd: root, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim(); } catch { return ''; } };
  const file = path.join(dir, 'handoff.md');
  let kept = '';
  try { kept = fs.readFileSync(file, 'utf8').split('<!-- auto -->')[0].trimEnd(); } catch {}
  const auto = `<!-- auto -->\n_Snapshot before compaction, ${new Date().toISOString()}_\nBranch: ${git('branch', '--show-current') || 'n/a'}\nUncommitted:\n${git('status', '--short').split('\n').slice(0, 30).join('\n') || 'none'}\n`;
  fs.writeFileSync(file, `${kept}\n\n${auto}`.trimStart());
});
