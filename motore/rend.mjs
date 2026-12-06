import { chromium } from "/opt/node22/lib/node_modules/playwright/index.mjs";
import { spawn } from "child_process";
import fs from "fs";
const v = Number(process.argv[2]), FPS = 30, D = 20.5;
const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(`file:///home/claude/serie/engine.html?v=${v}`); await p.waitForTimeout(300);
fs.writeFileSync(`out/ev_${v}.json`, JSON.stringify(await p.evaluate(() => events())));
const tmp = `out/tmp_${v}.mp4`;
const ff = spawn("ffmpeg", ["-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", String(FPS), tmp], { stdio: ["pipe", "inherit", "inherit"] });
for (let f = 0; f < Math.round(D * FPS); f++) {
  await p.evaluate(t => render(t), f / FPS);
  const buf = await p.screenshot({ type: "jpeg", quality: 90 });
  if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once("drain", r));
}
ff.stdin.end();
if (await new Promise(r => ff.on("close", r)) === 0) fs.renameSync(tmp, `out/v_${v}.mp4`);
await b.close();
