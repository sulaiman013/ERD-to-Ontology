// Records one real conversation with the chat window as a sharp video. The picture is never edited: every frame is the page as the browser drew it, at its own time.
//   node record.mjs <take name> <output folder> <port> <script as JSON>
//   script: [{"set": "sql"}, {"type": "What is our loss ratio?"}, {"set": "layer"}, {"again": true}, {"open": true}, {"look": 3}]
//   set: sql, powerbi or layer. again: the same question for the setup picked now. open: show all lines of our engine's SQL. top: scroll the newest answer to its start
// Over LONGEST seconds, the waiting for DeepSeek is shortened, never below 1 second each, and nothing else. The output says so, and then the caption has to say it too.
//   show: only these setups in the row at the top, "powerbi,check". longest: seconds, if it is not 24.8
// It refuses to record while the window shows saved answers, and it stops when a setup it switches to is not live.
import { createRequire } from "module"; import { execFileSync } from "child_process"; import fs from "fs"; import os from "os"; import path from "path";
const { chromium } = createRequire(import.meta.url)("playwright");
const [, , name, out, port, script] = process.argv, SCALE = 2.5, FPS = 60, MOST = 2.9e6, trial = name.startsWith("trial"), steps = JSON.parse(script), LONGEST = steps.find((s) => s.longest)?.longest ?? 24.8, show = steps.find((s) => s.show)?.show;
const dir = fs.mkdtempSync(path.join(os.tmpdir(), "take-")), sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// The scale is set for the whole browser: with an emulated scale the frames would come back at 1x.
const b = await chromium.launch({ args: [`--force-device-scale-factor=${SCALE}`, "--hide-scrollbars", "--window-size=640,720"] }), ctx = await b.newContext({ viewport: null }), p = await ctx.newPage(), problems = [];
p.on("pageerror", (e) => problems.push(String(e))); p.on("console", (m) => m.type() === "error" && problems.push(m.text()));
await p.goto(`http://127.0.0.1:${port}/${show ? `?show=${show}` : ""}`); await p.evaluate(() => document.fonts.ready);
async function mustBeLive() {
  await p.waitForFunction(() => { const on = document.querySelector('#levels [aria-pressed="true"]'), l = document.querySelector("#live"); return on && l.dataset.setup === on.dataset.id; }, null, { timeout: 60000 });
  const live = await p.textContent("#live span");
  if (!live.startsWith("live:") && !trial) { console.error("NOT RECORDED:", live); await b.close(); process.exit(1); }
  return live;
}
// Every setup of this take is checked before the camera runs, so its engine is awake as well.
for (const id of [...new Set(steps.filter((s) => s.set).map((s) => s.set))].reverse()) { await p.click(`[data-id="${id}"]`); await mustBeLive(); }
const live = await mustBeLive();
// A browser without a screen draws no mouse pointer. This one follows the real mouse events.
await p.evaluate(() => {
  const m = document.createElement("div"); m.innerHTML = '<svg width="20" height="24" viewBox="0 0 20 24"><path d="M2 1.5v17l4.6-4.2 3 7 3.2-1.4-3-6.8 6.2-.5z" fill="#1b2417" stroke="#fbfdf8" stroke-width="1.5" stroke-linejoin="round"/></svg>';
  m.style.cssText = "position:fixed;left:0;top:0;z-index:9;pointer-events:none;transform:translate(619px,469px)"; document.body.append(m);
  addEventListener("mousemove", (e) => { m.style.transform = `translate(${e.clientX - 2}px,${e.clientY - 1}px)`; }, true);
});
// It rests in the margin on the right, so it never lies on the text.
const REST = [621, 470]; let at = REST; await p.mouse.move(...at); await sleep(400);
const cdp = await ctx.newCDPSession(p), frames = [], writes = [];
cdp.on("Page.screencastFrame", (f) => {
  cdp.send("Page.screencastFrameAck", { sessionId: f.sessionId }).catch(() => {});
  const file = path.join(dir, `f${String(frames.length).padStart(5, "0")}.png`); frames.push([file, f.metadata.timestamp]);
  writes.push(fs.promises.writeFile(file, Buffer.from(f.data, "base64")));
});
await cdp.send("Page.startScreencast", { format: "png", everyNthFrame: 1 });
const t0 = Date.now() / 1000, marks = [], mark = (what) => marks.push([+(Date.now() / 1000 - t0).toFixed(2), what]);

async function glide(to, n = 22) {
  const from = at;
  for (let i = 1; i <= n; i++) { const e = 1 - (1 - i / n) ** 3; await p.mouse.move(from[0] + (to[0] - from[0]) * e, from[1] + (to[1] - from[1]) * e); await sleep(16); }
  at = to;
}
async function click(sel) {
  const r = await p.locator(sel).last().boundingBox(); await glide([r.x + r.width * 0.55, r.y + r.height * 0.6]); await sleep(120); await p.mouse.down(); await sleep(60); await p.mouse.up(); await sleep(200);
}
const waits = [], wheel = async (px) => { for (let i = 0; i < 12; i++) { await p.mouse.wheel(0, px / 12 + 1); await sleep(45); } };
async function answered(n) {
  const wait = async (k) => { const w = [Date.now() / 1000]; waits.push(w); await p.waitForSelector(`.wait[data-n="${k}"]`, { state: "detached", timeout: 170000 }); w.push(Date.now() / 1000); };
  await p.waitForSelector(".wait", { timeout: 2000 }).catch(() => {}); await Promise.all([at !== REST && glide(REST), wait(1)]);
  if (await p.$(".turn:last-of-type .sentback")) {        // the check sent the first result back. DeepSeek is asked again while the reader reads
    const since = Date.now(); mark("first result and the check on screen");
    const under = () => p.evaluate(() => document.querySelector(".turn:last-of-type .sentback").getBoundingClientRect().bottom + 34 - document.querySelector("#thread").getBoundingClientRect().bottom);
    const read = async () => { await sleep(1900); const more = await under(); if (more > 3) { mark(`scrolled down ${Math.round(more)} px to the check`); await wheel(more); } };
    await Promise.all([read(), wait(2)]); await sleep(Math.max(700, 5200 - (Date.now() - since)));
  }
  await p.waitForFunction((k) => document.querySelectorAll(".turn").length === k && [...document.querySelectorAll(".turn")].at(-1).querySelector(".meta, .fail") && !document.querySelector(".wait"), n, { timeout: 170000 });
  mark("answer on screen"); await sleep(500);
  const hidden = await p.evaluate(() => { const t = document.querySelector("#thread"); return t.scrollHeight - t.clientHeight - t.scrollTop; });
  if (hidden > 3) { await sleep(2200); mark(`scrolled down ${Math.round(hidden)} px to the end of the answer`); await wheel(hidden); }
}
await sleep(500); let turns = 0;
for (const s of steps) {
  if (s.set && (await p.getAttribute(`[data-id="${s.set}"]`, "aria-pressed")) !== "true") { mark(`switch to ${s.set}`); await click(`[data-id="${s.set}"]`); await sleep(700); await mustBeLive(); }
  if (s.type) { mark("typing"); await p.focus("#q"); const pace = Math.min(1, 48 / s.type.length); for (const c of s.type) { await p.keyboard.type(c); await sleep(pace * (c === " " ? 105 : c === "," ? 170 : 55 + Math.random() * 55)); } await sleep(350); mark("asked"); await p.keyboard.press("Enter"); await answered(++turns); }
  if (s.again) { mark("asked the same question again"); await click(".same"); await answered(++turns); }
  if (s.open) { mark("opened the whole SQL"); await click(".turn:last-of-type .more"); await sleep(400); }
  if (s.top) { mark("scrolled up to the question"); await p.mouse.move(at[0], 400); const up = await p.evaluate(() => { const t = document.querySelector("#thread"); return t.getBoundingClientRect().top - [...document.querySelectorAll(".turn")].at(-1).getBoundingClientRect().top + 9; }); for (let i = 0; i < 14; i++) { await p.mouse.wheel(0, -up / 14); await sleep(40); } }
  if (s.look) await sleep(s.look * 1000);
}
const end = Date.now() / 1000; mark("end");
await cdp.send("Page.stopScreencast"); await Promise.all(writes);
const text = await p.evaluate(() => document.body.innerText); await b.close();
if (problems.length) console.log("PROBLEMS", problems);
// each frame stays until the next one came. The browser sends a frame only when something changed
// A take that is too long: every wait keeps its first seconds, the same number for all, and the rest of the wait is left out.
const full = waits.filter((w) => w[1]), over = end - t0 - LONGEST; let keep = Infinity;
if (over > 0) for (keep = 20; keep > 1 && full.reduce((n, [a, z]) => n + Math.max(0, z - a - keep), 0) < over;) keep = +(keep - 0.05).toFixed(2);
const cuts = full.filter(([a, z]) => z - a > keep).map(([a, z]) => [a + keep, z]), cut = (a, z) => cuts.reduce((n, [c, d]) => n + Math.max(0, Math.min(z, d) - Math.max(a, c)), 0), long = end - t0 - cut(t0, end);
const shown = frames.filter((f) => f[1] <= end), times = shown.map(([, t], i) => { const a = i ? t : t0, z = shown[i + 1]?.[1] ?? end; return z - a - cut(a, z); }), list = shown.map(([f], i) => times[i] > 0.0005 && `file '${f.replaceAll("\\", "/")}'\nduration ${times[i].toFixed(4)}`).filter(Boolean).join("\n") + `\nfile '${shown.at(-1)[0].replaceAll("\\", "/")}'\n`;
fs.writeFileSync(path.join(dir, "list.txt"), list);
const mp4 = path.join(out, name + ".mp4"), ff = (...a) => execFileSync("ffmpeg", ["-v", "error", "-y", ...a]);
let crf = 17; do ff("-f", "concat", "-safe", "0", "-i", path.join(dir, "list.txt"), "-vf", `fps=${FPS},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p`, "-t", String(long.toFixed(3)), "-c:v", "libx264", "-preset", "slow", "-crf", String(crf), "-tune", "animation", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", "-an", mp4); while (fs.statSync(mp4).size > MOST && (crf += 2) < 28);
fs.copyFileSync(shown.at(-1)[0], path.join(dir, "last.png"));
const size = JSON.parse(execFileSync("ffprobe", ["-v", "error", "-show_entries", "stream=width,height,r_frame_rate:format=duration,size", "-of", "json", mp4]));
console.log(JSON.stringify({ name, live, size, crf, frames: shown.length, seconds_recorded: +(end - t0).toFixed(2), waits: full.map(([a, z]) => +(z - a).toFixed(2)), waits_shown: cuts.length ? `at most ${keep} s each: SAY SO IN THE CAPTION` : "in full", marks, dir, text }, null, 1));
