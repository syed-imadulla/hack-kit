#!/usr/bin/env node
/*
 * Hack Kit installer: copies the Hack Kit skill to where your AI tool looks for skills.
 *
 *   npx github:syed-imadulla/hack-kit                 ask where to install
 *   npx github:syed-imadulla/hack-kit antigravity     this project (.agents/skills/hack-kit)
 *   npx github:syed-imadulla/hack-kit antigravity --global   every project (~/.gemini/config/skills/hack-kit)
 *   npx github:syed-imadulla/hack-kit claude          Claude Code personal skills (~/.claude/skills/hack-kit)
 *   npx github:syed-imadulla/hack-kit --dir <path>    any folder
 *   npx github:syed-imadulla/hack-kit uninstall [same options]
 *
 * No dependencies. Needs Node.js 16.7 or newer.
 */
"use strict";
const fs = require("fs");
const os = require("os");
const path = require("path");
const readline = require("readline");

const SRC = path.join(__dirname, "..", "portable", "hack-kit");
const PKG = JSON.parse(fs.readFileSync(path.join(__dirname, "..", "package.json"), "utf8"));
const HOME = os.homedir();

const TARGETS = {
  "antigravity": {
    label: "Antigravity, this project only",
    dir: () => path.join(process.cwd(), ".agents", "skills", "hack-kit"),
    then: 'Open this folder in Antigravity and type: hack start  (after that, just say "hack go")',
  },
  "antigravity-global": {
    label: "Antigravity, every project",
    dir: () => path.join(HOME, ".gemini", "config", "skills", "hack-kit"),
    then: 'Open any project in Antigravity and type: hack start  (after that, just say "hack go")',
  },
  "claude": {
    label: "Claude Code, as a personal skill",
    dir: () => path.join(HOME, ".claude", "skills", "hack-kit"),
    then: 'Start claude and say: hack start. Tip: the full plugin gives you /hack: commands:\n' +
          '      /plugin marketplace add syed-imadulla/hack-kit  then  /plugin install hack@hack-kit',
  },
};

function help() {
  console.log(`
Hack Kit ${PKG.version} · Think deeper. Challenge harder. Build smarter.

Usage:
  npx github:syed-imadulla/hack-kit                         pick from a menu
  npx github:syed-imadulla/hack-kit antigravity             this project  (.agents/skills/hack-kit)
  npx github:syed-imadulla/hack-kit antigravity --global    every project (~/.gemini/config/skills/hack-kit)
  npx github:syed-imadulla/hack-kit claude                  Claude Code personal skill (~/.claude/skills/hack-kit)
  npx github:syed-imadulla/hack-kit --dir <folder>          any folder
  npx github:syed-imadulla/hack-kit uninstall <same options>

Using ChatGPT? Download the plugin zip instead:
  https://github.com/syed-imadulla/hack-kit/raw/main/docs/downloads/hack-kit-plugin.zip
`);
}

function countFiles(dir) {
  let n = 0;
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    n += e.isDirectory() ? countFiles(path.join(dir, e.name)) : 1;
  }
  return n;
}

function install(dest, then) {
  if (!fs.existsSync(path.join(SRC, "SKILL.md"))) {
    console.error("✗ The Hack Kit files are missing from this package. Try again, or download the zip from GitHub.");
    process.exit(1);
  }
  const existed = fs.existsSync(dest);
  if (existed) fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(path.dirname(dest), { recursive: true });
  fs.cpSync(SRC, dest, { recursive: true });
  console.log(`\n✓ Hack Kit ${PKG.version} ${existed ? "updated" : "installed"} (${countFiles(dest)} files)`);
  console.log(`  ${dest}\n`);
  console.log(`  Next: ${then}\n`);
}

function uninstall(dest) {
  if (!fs.existsSync(path.join(dest, "SKILL.md"))) {
    console.log(`Nothing to remove: no Hack Kit skill at ${dest}`);
    return;
  }
  fs.rmSync(dest, { recursive: true, force: true });
  console.log(`✓ Removed Hack Kit from ${dest}`);
}

function parse(argv) {
  const args = argv.slice(2);
  const opts = { action: "install", target: null, dir: null, global: false };
  for (let i = 0; i < args.length; i++) {
    const a = args[i];
    if (a === "-h" || a === "--help" || a === "help") opts.action = "help";
    else if (a === "-v" || a === "--version") opts.action = "version";
    else if (a === "uninstall" || a === "remove") opts.action = "uninstall";
    else if (a === "--global" || a === "-g") opts.global = true;
    else if (a === "--dir") opts.dir = args[++i];
    else if (TARGETS[a] || a === "antigravity") opts.target = a;
    else { console.error(`Unknown option: ${a}`); opts.action = "help"; opts.bad = true; }
  }
  if (opts.target === "antigravity" && opts.global) opts.target = "antigravity-global";
  return opts;
}

function resolve(opts) {
  if (opts.dir) {
    if (!opts.dir.trim()) { console.error("--dir needs a folder"); process.exit(1); }
    const base = path.resolve(opts.dir.replace(/^~(?=$|\/|\\)/, HOME));
    const dest = path.basename(base) === "hack-kit" ? base : path.join(base, "hack-kit");
    return { dest, then: "Point your AI tool at this folder and say: hack start" };
  }
  const t = TARGETS[opts.target];
  return { dest: t.dir(), then: t.then };
}

function ask(question) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((res) => rl.question(question, (a) => { rl.close(); res(a.trim()); }));
}

async function main() {
  const opts = parse(process.argv);
  if (opts.action === "help") { help(); process.exit(opts.bad ? 1 : 0); }
  if (opts.action === "version") { console.log(PKG.version); return; }

  if (!opts.target && !opts.dir) {
    if (!process.stdin.isTTY) {
      opts.target = "antigravity"; // non-interactive default: this project
    } else {
      const keys = Object.keys(TARGETS);
      console.log(`\nHack Kit ${PKG.version} · where should it go?\n`);
      keys.forEach((k, i) => console.log(`  ${i + 1}) ${TARGETS[k].label}`));
      console.log(`  ${keys.length + 1}) Another folder\n`);
      const a = await ask(`Choose 1-${keys.length + 1} [1]: `);
      const n = a === "" ? 1 : parseInt(a, 10);
      if (n >= 1 && n <= keys.length) opts.target = keys[n - 1];
      else if (n === keys.length + 1) opts.dir = await ask("Folder: ");
      else { console.error("Please choose a number from the list."); process.exit(1); }
    }
  }
  const { dest, then } = resolve(opts);
  if (opts.action === "uninstall") uninstall(dest);
  else install(dest, then);
}

main().catch((e) => { console.error(`✗ ${e.message}`); process.exit(1); });
