// Records one real conversation with the chat window as a sharp video. The picture is never edited: every frame is the page as the browser drew it, at its own time.
//   node record.mjs <take name> <output folder> <port> <script as JSON>
//   script: [{"set": "model"}, {"type": "What is our total loss?"}, {"again": true}, {"look": 3}]
// It refuses to record while the window shows saved answers.
import { createRequire } from "module"; import { execFileSync } from "child_process"; import fs from "fs"; import os from "os"; import path from "path";
const { chromium } = createRequire(import.meta.url)("playwright");
const [, , name, out, port, script] = process.argv, SCALE = 2.5, FPS = 60, trial = name.startsWith("trial"), steps = JSON.parse(script);
const dir = fs.mkdtempSync(path.join(os.tmpdir(), "take-")), sleep = (ms) => new Promise((r) => setTimeout(r, ms));
// The scale is set for the whole browser: with an emulated scale the frames would come back at 1x.
const b = await chromium.launch({ args: [`--force-device-scale-factor=${SCALE}`, "--hide-scrollbars", "--window-size=640,720"] }), ctx = await b.newContext({ viewport: null }), p = await ctx.newPage(), problems = [];
p.on("pageerror", (e) => problems.push(String(e))); p.on("console", (m) => m.type() === "error" && problems.push(m.text()));
await p.goto(`http://127.0.0.1:${port}/`); await p.evaluate(() => document.fonts.ready);
await p.waitForFunction(() => !document.querySelector("#live span").textContent.startsWith("checking"));
const live = await p.textContent("#live span");
if (!live.startsWith("live:") && !trial) { console.error("NOT RECORDED:", live); await b.close(); process.exit(1); }
// A browser without a screen draws no mouse pointer. This one follows the real mouse events.
await p.evaluate(() => {
  const m = document.createElement("div"); m.innerHTML = '<svg width="20" height="24" viewBox="0 0 20 24"><path d="M2 1.5v17l4.6-4.2 3 7 3.2-1.4-3-6.8 6.2-.5z" fill="#1b2417" stroke="#fbfdf8" stroke-width="1.5" stroke-linejoin="round"/></svg>';
  m.style.cssText = "position:fixed;left:0;top:0;z-index:9;pointer-events:none;transform:translate(500px,430px)"; document.body.append(m);
  addEventListener("mousemove", (e) => { m.style.transform = `translate(${e.clientX - 2}px,${e.clientY - 1}px)`; }, true);
});
let at = [500, 430]; await p.mouse.move(...at); await sleep(400);
const cdp = await ctx.newCDPSession(p), frames = [], writes = [];
cdp.on("Page.screencastFrame", (f) => {
  cdp.send("Page.screencastFrameAck", { sessionId: f.sessionId }).catch(() => {});
  const file = path.join(dir, `f${String(frames.length).padStart(5, "0")}.png`); frames.push([file, f.metadata.timestamp]);
  writes.push(fs.promises.writeFile(file, Buffer.from(f.data, "base64")));
});
await cdp.send("Page.startScreencast", { format: "png", everyNthFrame: 1 });
const t0 = Date.now() / 1000, marks = [], mark = (what) => marks.push([+(Date.now() / 1000 - t0).toFixed(2), what]);

async function click(sel) {
  const r = await p.locator(sel).last().boundingBox(), to = [r.x + r.width * 0.55, r.y + r.height * 0.6], from = at, n = 22;
  for (let i = 1; i <= n; i++) { const e = 1 - (1 - i / n) ** 3; await p.mouse.move(from[0] + (to[0] - from[0]) * e, from[1] + (to[1] - from[1]) * e); await sleep(16); }
  at = to; await sleep(120); await p.mouse.down(); await sleep(60); await p.mouse.up(); await sleep(200);
}
async function answered(n) {
  await p.waitForFunction((k) => document.querySelectorAll(".turn .meta, .turn .fail").length && document.querySelectorAll(".turn").length === k && !document.querySelector(".wait"), n, { timeout: 170000 });
  mark("answer on screen"); await sleep(500);
  const hidden = await p.evaluate(() => { const t = document.querySelector("#thread"); return t.scrollHeight - t.clientHeight - t.scrollTop; });
  if (hidden > 3) { await sleep(2200); mark(`scrolled down ${Math.round(hidden)} px to the end of the answer`); await p.mouse.move(at[0], 400); for (let i = 0; i < 12; i++) { await p.mouse.wheel(0, hidden / 12 + 1); await sleep(45); } }
}
await sleep(500); let turns = 0;
for (const s of steps) {
  if (s.set && (await p.getAttribute(`[data-id="${s.set}"]`, "aria-pressed")) !== "true") { mark(`switch to ${s.set}`); await click(`[data-id="${s.set}"]`); await sleep(700); }
  if (s.type) { mark("typing"); await p.focus("#q"); for (const c of s.type) { await p.keyboard.type(c); await sleep(c === " " ? 105 : c === "," ? 170 : 55 + Math.random() * 55); } await sleep(350); mark("asked"); await p.keyboard.press("Enter"); await answered(++turns); }
  if (s.again) { mark("asked the same question again"); await click(".same"); await answered(++turns); }
  if (s.look) await sleep(s.look * 1000);
}
const end = Date.now() / 1000; mark("end");
await cdp.send("Page.stopScreencast"); await Promise.all(writes);
const text = await p.evaluate(() => document.body.innerText); await b.close();
if (problems.length) console.log("PROBLEMS", problems);
// each frame stays until the next one came. The browser sends a frame only when something changed
const shown = frames.filter((f) => f[1] <= end), list = shown.map(([f, t], i) => `file '${f.replaceAll("\\", "/")}'\nduration ${((shown[i + 1]?.[1] ?? end) - (i ? t : t0)).toFixed(4)}`).join("\n") + `\nfile '${shown.at(-1)[0].replaceAll("\\", "/")}'\n`;
fs.writeFileSync(path.join(dir, "list.txt"), list);
const mp4 = path.join(out, name + ".mp4"), ff = (...a) => execFileSync("ffmpeg", ["-v", "error", "-y", ...a]);
ff("-f", "concat", "-safe", "0", "-i", path.join(dir, "list.txt"), "-vf", `fps=${FPS},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p`, "-t", String((end - t0).toFixed(3)), "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-tune", "animation", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", "-an", mp4);
fs.copyFileSync(shown.at(-1)[0], path.join(dir, "last.png"));
const size = JSON.parse(execFileSync("ffprobe", ["-v", "error", "-show_entries", "stream=width,height,r_frame_rate:format=duration,size", "-of", "json", mp4]));
console.log(JSON.stringify({ name, live, size, frames: shown.length, marks, dir, text }, null, 1));
