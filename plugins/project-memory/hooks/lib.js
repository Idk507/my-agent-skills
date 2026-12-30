'use strict';
// Shared hook helpers. Hooks fail OPEN: a broken hook must never brick a session.
const fs = require('fs');

function run(main) {
  let input = {};
  try { input = JSON.parse(fs.readFileSync(0, 'utf8') || '{}'); } catch { process.exit(0); }
  try { main(input); } catch (e) { process.stderr.write(`hook error (ignored): ${e.message}\n`); process.exit(0); }
}
function block(message) { process.stderr.write(message + '\n'); process.exit(2); }
function context(event, text) {
  process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: event, additionalContext: text } }));
}
function filePath(input) { return String((input.tool_input || {}).file_path || (input.tool_input || {}).notebook_path || '').replace(/\\/g, '/'); }

module.exports = { run, block, context, filePath };
