// node words.mjs c04  -> compact "word@start" list for timing cues
import fs from "node:fs";
for (const id of process.argv.slice(2)) {
  const w = JSON.parse(fs.readFileSync(`transcripts/${id}.json`, "utf8"));
  console.log(id + ": " + w.map((x) => `${x.text}@${x.start.toFixed(2)}`).join(" "));
}
