// Records the clips. Every frame is the chat window as the browser drew it at that moment, nothing is painted over it.
//   node record.mjs                 all clips, both sizes
//   node record.mjs oscar floods    only these pairs
//   node record.mjs --heights       only says how high every window has to be
// Next to each other, both sides of a pair have one height. On a phone they stand one above the other, so each is only as high as it needs. Both sides are always equally long.
import { createRequire } from "module"; import { execFileSync } from "child_process"; import fs from "fs"; import os from "os"; import path from "path"; import { fileURLToPath, pathToFileURL } from "url";
const { chromium } = createRequire(import.meta.url)("playwright");
const HERE = path.dirname(fileURLToPath(import.meta.url)), OUT = path.join(HERE, "clips"), FPS = 30, MOST = 1.45e6;
const SIZES = { desktop: { width: 520, scale: 2.5 }, phone: { width: 390, scale: 3 } };
const args = process.argv.slice(2), only = args.filter((a) => !a.startsWith("--")), justHeights = args.includes("--heights");
const clips = JSON.parse(fs.readFileSync(path.join(HERE, "clips.json"), "utf8")).clips.filter((c) => !only.length || only.includes(c.pair) || only.includes(c.id));
const sizesFile = path.join(HERE, "clips.sizes.json"), sizes = fs.existsSync(sizesFile) ? JSON.parse(fs.readFileSync(sizesFile, "utf8")) : {};
const ff = (...a) => execFileSync("ffmpeg", ["-v", "error", "-y", ...a]), probe = (f) => JSON.parse(execFileSync("ffprobe", ["-v", "error", "-show_entries", "stream=codec_name,codec_type,pix_fmt,width,height:format=duration", "-of", "json", f]));
const b = await chromium.launch();
for (const [size, { width, scale }] of Object.entries(SIZES)) {
  const ctx = await b.newContext({ viewport: { width, height: 700 }, deviceScaleFactor: scale }), p = await ctx.newPage(), problems = [];
  p.on("pageerror", (e) => problems.push(String(e))); p.on("console", (m) => m.type() === "error" && problems.push(m.text()));
  const open = async (id) => { await p.goto(pathToFileURL(path.join(HERE, "index.html")) + `?clip=${id}&record`); await p.evaluate(() => window.ready); };
  for (const pair of [...new Set(clips.map((c) => c.pair))]) {
    const mine = clips.filter((c) => c.pair === pair), needs = {};
    for (const c of mine) { await open(c.id); needs[c.side] = await p.evaluate(() => need()); }
    const high = (side) => Math.ceil((size === "phone" ? needs[side] : Math.max(...Object.values(needs))) / 4) * 4;
    console.log(size, pair, JSON.stringify(needs));
    if (justHeights) continue;
    for (const c of mine) {
      await p.setViewportSize({ width, height: high(c.side) });
      await open(c.id);
      const dir = fs.mkdtempSync(path.join(os.tmpdir(), "clip-")), end = await p.evaluate(() => END), list = []; let last = null;
      for (let i = 0; i < Math.round(end * FPS); i++) {
        const key = await p.evaluate((t) => seek(t), i / FPS);
        if (key !== last) { const file = path.join(dir, `${String(i).padStart(5, "0")}.png`); await p.screenshot({ path: file }); list.push([file, 1]); last = key; } else list.at(-1)[1]++;
      }
      // What stands on the screen at the end has to be the saved answer, word for word, and nothing may be cut off.
      const check = await p.evaluate(() => ({ sql: [...document.querySelectorAll(".sql")].map((x) => x.textContent), said: document.querySelector(".said").textContent, ask: document.querySelector(".ask").textContent, over: meta.getBoundingClientRect().bottom - main.getBoundingClientRect().bottom, wide: document.documentElement.scrollWidth - innerWidth }));
      const onScreen = await p.evaluate(() => document.body.innerText + document.title);
      if (/[\u2012-\u2015]/.test(onScreen) || c.long_dashes_printed_short !== onScreen.includes("Long dashes are printed short.")) throw new Error(`${c.id} ${size}: long dash on the screen, or the note is wrong`);
      const bare = (x) => x.replace(/\s+/g, ""), sent = c.steps.filter((x) => x.kind === "sql").map((x) => x.sent);
      if (check.sql.length !== sent.length || check.sql.some((x, i) => bare(x) !== bare(sent[i])) || check.said !== c.answer_shown || check.ask !== c.question || check.over > 0 || check.wide > 0) throw new Error(`${c.id} ${size}: ${JSON.stringify(check)}`);
      fs.writeFileSync(path.join(dir, "list.txt"), list.map(([f, n]) => `file '${f.replaceAll("\\", "/")}'\nduration ${(n / FPS).toFixed(6)}`).join("\n") + `\nfile '${list.at(-1)[0].replaceAll("\\", "/")}'\n`);
      const name = `${c.id}-${size}`, at = (ext) => path.join(OUT, `${name}.${ext}`), input = ["-f", "concat", "-safe", "0", "-i", path.join(dir, "list.txt"), "-vf", `fps=${FPS},scale=out_color_matrix=bt709:out_range=tv,format=yuv420p`, "-t", String(end), "-an", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709"];
      let crf = 17; do ff(...input, "-c:v", "libx264", "-preset", "slow", "-crf", String(crf), "-tune", "animation", "-movflags", "+faststart", at("mp4")); while (fs.statSync(at("mp4")).size > MOST && (crf += 2) < 30);
      ff("-i", list.at(-1)[0], "-c:v", "libwebp", "-quality", "90", "-preset", "text", at("webp"));
      const info = probe(at("mp4")), v = info.streams[0], bytes = (e) => fs.statSync(at(e)).size;
      if (info.streams.length !== 1) throw new Error("sound in the file");
      (sizes[c.id] ??= {})[size] = { mp4: `clips/${name}.mp4`, still: `clips/${name}.webp`, width: v.width, height: v.height, seconds: +(+info.format.duration).toFixed(2), bytes: { mp4: bytes("mp4"), still: bytes("webp") } };
      console.log(" ", name, v.width, "x", v.height, end, "s", list.length, "pictures", JSON.stringify(sizes[c.id][size].bytes), "crf", crf);
      fs.rmSync(dir, { recursive: true, force: true });
    }
  }
  if (problems.length) throw new Error(problems.join("\n"));
  await ctx.close();
}
await b.close();
if (!justHeights) fs.writeFileSync(sizesFile, JSON.stringify(sizes, null, 1) + "\n");
