#!/usr/bin/env node
/**
 * Cross-model validation — validate a claim/answer with a DIFFERENT model
 * (not self-validation). Uses OpenAI's open-weight gpt-oss:120b via Ollama
 * (local, no external API key), so a Claude-produced answer is judged by a
 * non-Anthropic model. Foundation for the fleet's "different models to validate
 * rather than self-validation" requirement (2026-07-12).
 *
 * The independent-validator pattern beats self-grading because a model tends to
 * favour its own generations (self-preference bias — see the agent-engineering
 * Academy domain). A separate lab/architecture is a genuinely independent check.
 *
 * Usage:
 *   node cross-model-validate.mjs --task "<question>" --answer "<candidate answer>"
 *   echo '{"task":"...","answer":"..."}' | node cross-model-validate.mjs
 *   node cross-model-validate.mjs --model gpt-oss:120b-cloud --task "..." --answer "..."
 *
 * Output (stdout): JSON { verdict: "PASS"|"FAIL"|"UNCERTAIN", confidence, issues[], reasoning, validator_model }
 * Exit code: 0 if PASS, 1 if FAIL/UNCERTAIN — so it can gate a CI/agent step.
 */
import { spawnSync } from "node:child_process";

function arg(name, def) {
  const i = process.argv.indexOf(`--${name}`);
  return i > -1 && process.argv[i + 1] ? process.argv[i + 1] : def;
}

async function readStdin() {
  if (process.stdin.isTTY) return null;
  const chunks = [];
  for await (const c of process.stdin) chunks.push(c);
  const raw = Buffer.concat(chunks).toString("utf8").trim();
  return raw || null;
}

const stdin = await readStdin();
let task = arg("task"), answer = arg("answer");
const model = arg("model", "gpt-oss:120b-cloud");
if (stdin) {
  try { const j = JSON.parse(stdin); task ??= j.task; answer ??= j.answer; } catch { answer ??= stdin; }
}
if (!answer) { console.error("ERROR: provide --answer (and optionally --task), or pipe JSON {task,answer}."); process.exit(2); }

const prompt = `You are an INDEPENDENT validator from a different AI lab. Do NOT trust the answer — your job is to find flaws.

TASK/QUESTION:
${task || "(not provided — judge the answer on its own internal correctness and consistency)"}

CANDIDATE ANSWER (produced by a different model):
${answer}

Assess it critically for correctness, completeness, unsupported claims, and errors. Default to skepticism.
Reply with ONLY a JSON object on a single line, no prose, no markdown fences:
{"verdict":"PASS|FAIL|UNCERTAIN","confidence":0.0-1.0,"issues":["..."],"reasoning":"one sentence"}`;

// Use the Ollama HTTP API (clean output, forced JSON) rather than the CLI,
// which streams reasoning tokens with ANSI control codes.
const host = process.env.OLLAMA_HOST || "http://127.0.0.1:11434";
let out = "";
try {
  const resp = await fetch(`${host}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ model, stream: false, format: "json", messages: [{ role: "user", content: prompt }] }),
  });
  if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
  const j = await resp.json();
  out = (j.message?.content || "").trim();
} catch (e) {
  console.error(`ERROR calling Ollama API at ${host} (${model}): ${e.message}. Is Ollama running + the model available?`);
  process.exit(2);
}

// format:json should yield a clean object; still guard by grabbing the last {...}.
const match = out.match(/\{[\s\S]*\}/g);
let parsed = null;
if (match) { try { parsed = JSON.parse(match[match.length - 1]); } catch {} }
if (!parsed) {
  console.log(JSON.stringify({ verdict: "UNCERTAIN", confidence: 0, issues: ["validator did not return parseable JSON"], reasoning: out.slice(0, 300), validator_model: model }));
  process.exit(1);
}
parsed.validator_model = model;
console.log(JSON.stringify(parsed));
process.exit(parsed.verdict === "PASS" ? 0 : 1);
