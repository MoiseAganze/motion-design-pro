// Assembles compositions/*.html and index.html from src/ (shared CSS/JS/icons + one source per scene).
// Usage: node build.mjs            (scene sources: src/scenes/cXX.html)
import fs from "node:fs";
import { execSync } from "node:child_process";
import { icon } from "./src/icons.mjs";

const CIRC = {
  gen: { c: "#0F3B45", n: "Vue d'ensemble" },
  adm: { c: "#0B7A6B", n: "Circuit administratif et financier" },
  cli: { c: "#2F6FD0", n: "Circuit clinique et médical" },
  cpt: { c: "#A86A12", n: "Circuit contractuel et comptable" },
};
export const CH = [
  ["c00", "Ouverture", "gen"],
  ["c01", "Architecture & trois circuits", "gen"],
  ["c02", "Le moteur : patient, épisode, actes", "gen"],
  ["c03", "Rôles & paramétrage", "gen"],
  ["c04", "Rendez-vous & accueil", "adm"],
  ["c05", "Catégorie & couverture", "adm"],
  ["c06", "Tarification & caisse", "adm"],
  ["c07", "Tri & consultation", "cli"],
  ["c08", "Prescriptions & routage", "cli"],
  ["c09", "Validation financière", "adm"],
  ["c10", "Exécution par les services", "cli"],
  ["c11", "Retour des résultats", "cli"],
  ["c12", "Kiné, plafond & renouvellement", "cpt"],
  ["c13", "Clôture de l'épisode", "cli"],
  ["c14", "Circuits spéciaux", "gen"],
  ["c15", "Facturation des partenaires", "cpt"],
  ["c16", "Comptabilité & trésorerie", "cpt"],
  ["c17", "Tableaux de bord", "gen"],
  ["c18", "Sécurité & traçabilité", "gen"],
  ["c19", "En résumé", "gen"],
];
const PANEL_A = 2.0, FIRST_A = 0.6, TAIL = 0.7, LAST_TAIL = 4.0;
const dur = (f) => parseFloat(execSync(`ffprobe -v error -show_entries format=duration -of csv=p=0 "${f}"`).toString());

const css = fs.readFileSync("src/shared.css", "utf8");
const js = fs.readFileSync("src/shared.js", "utf8");
let t0 = 0;
const timing = [];
CH.forEach(([id, title, circ], i) => {
  const v = dur(`assets/voice/${id}.mp3`);
  const A = i === 0 ? FIRST_A : PANEL_A;
  const D = +(A + v + (i === CH.length - 1 ? LAST_TAIL : TAIL)).toFixed(2);
  timing.push({ id, title, circ, start: +t0.toFixed(2), A, D, voice: +v.toFixed(2) });
  t0 += D;
});
const TOTAL = +t0.toFixed(2);

const sfxAll = [];
timing.forEach((s, i) => {
  const srcPath = `src/scenes/${s.id}.html`;
  if (!fs.existsSync(srcPath)) return;
  const src = fs.readFileSync(srcPath, "utf8");
  const part = (k) => { const m = src.match(new RegExp(`<!--${k}-->([\\s\\S]*?)(?=<!--(?:CSS|HTML|JS|SFX)-->|$)`)); return m ? m[1].trim() : ""; };
  const sub = (x) => x.replace(/\{\{i:([a-z]+)\}\}/g, (_, n) => icon(n));
  const C = CIRC[s.circ], next = timing[i + 1];
  const hasPanel = i > 0, hasOut = !!next;
  const num = String(i).padStart(2, "0");
  const panel = hasPanel ? `<div class="panel" style="--cc:${C.c}"><div class="panel-n">${num}</div><div class="panel-t">${s.title}</div><div class="panel-c">${C.n}</div></div>` : "";
  const hdr = hasPanel ? `<div class="hdr" style="--cc:${C.c}"><span class="hdr-n">${num}</span><span class="hdr-t">${s.title}</span><span class="hdr-c">· ${C.n}</span></div>` : "";
  const out = hasOut ? `<div class="panel-out" style="--nc:${CIRC[next.circ].c}"></div>` : "";
  const html = `<template>
  <style>
${css}
${sub(part("CSS"))}
  </style>
  <div id="root" class="scene" data-composition-id="${s.id}" data-width="1920" data-height="1080" data-layout-allow-overflow data-layout-allow-overlap>
    ${hdr}
${sub(part("HTML"))}
    ${panel}
    ${out}
  </div>
  <script>
    (function () {
    const SCENE = "${s.id}", A = ${s.A}, D = ${s.D}, HAS_PANEL = ${hasPanel}, HAS_OUT = ${hasOut};
${js}
${part("JS")}
    window.__timelines["${s.id}"] = tl;
    })();
  </script>
</template>
`;
  fs.writeFileSync(`compositions/${s.id}.html`, html);
  const sfx = part("SFX");
  if (sfx) JSON.parse(sfx).forEach(([t, n, vol]) => sfxAll.push({ t: +(s.start + s.A + t).toFixed(2), n, vol: vol ?? 0.35 }));
  if (hasOut) sfxAll.push({ t: +(s.start + s.D - 0.5).toFixed(2), n: i % 2 ? "whoosh" : "whoosh-short", vol: 0.22 });
});

// music bed: loop the 180 s track with crossfades to cover the film
const bed = "assets/music/bed-full.mp3";
const need = TOTAL + 1;
if (!fs.existsSync(bed) || Math.abs(dur(bed) - need) > 0.5) {
  const src = "assets/music/bed.mp3";
  execSync(`ffmpeg -y -v error -i ${src} -i ${src} -i ${src} -filter_complex "[0][1]acrossfade=d=4:c1=tri:c2=tri[a];[a][2]acrossfade=d=4:c1=tri:c2=tri,atrim=0:${need},afade=t=in:d=0.6,afade=t=out:st=${(need - 4).toFixed(2)}:d=4" -b:a 192k ${bed}`);
}

// progress overlay
const ticks = timing.slice(1).map((s) => `<div class="pt" style="left:${((s.start / TOTAL) * 100).toFixed(3)}%"></div>`).join("");
fs.writeFileSync("compositions/progress.html", `<template>
  <style>
    #root { position: absolute; inset: 0; pointer-events: none; }
    .pb { position: absolute; left: 96px; right: 96px; bottom: 34px; height: 6px; border-radius: 3px; background: rgba(16,38,46,0.12); overflow: hidden; }
    .pf { position: absolute; inset: 0; background: #0B7A6B; transform-origin: left center; }
    .pt { position: absolute; top: 0; width: 3px; height: 6px; background: #EEF3F1; }
  </style>
  <div id="root" data-composition-id="progress" data-width="1920" data-height="1080">
    <div class="pb"><div class="pf" id="progress-fill"></div>${ticks}</div>
  </div>
  <script>
    const tl = gsap.timeline({ paused: true });
    tl.fromTo("#progress-fill", { scaleX: 0 }, { scaleX: 1, duration: ${TOTAL}, ease: "none" }, 0);
    window.__timelines["progress"] = tl;
  </script>
</template>
`);

const hosts = timing.map((s) => `      <div id="${s.id}" data-composition-id="${s.id}" data-composition-src="compositions/${s.id}.html" data-start="${s.start}" data-duration="${s.D}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080"></div>`).join("\n");
const voices = timing.map((s) => `      <audio id="vo-${s.id}" src="assets/voice/${s.id}.mp3" data-start="${(s.start + s.A).toFixed(2)}" data-duration="${s.voice}" data-track-index="4" data-volume="1"></audio>`).join("\n");
const sfxDur = {}; for (const x of sfxAll) sfxDur[x.n] ??= +dur(`assets/sfx/${x.n}.mp3`).toFixed(2);
const sfx = sfxAll.sort((a, b) => a.t - b.t).map((x, k) => `      <audio id="sfx-${k}" src="assets/sfx/${x.n}.mp3" data-start="${x.t}" data-duration="${Math.min(sfxDur[x.n], +(TOTAL - x.t).toFixed(2))}" data-track-index="${6 + (k % 2)}" data-volume="${x.vol}"></audio>`).join("\n");
fs.writeFileSync("index.html", `<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { margin: 0; width: 1920px; height: 1080px; overflow: hidden; background: #EEF3F1; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="${TOTAL}" data-width="1920" data-height="1080">
${hosts}
      <div id="progress" data-composition-id="progress" data-composition-src="compositions/progress.html" data-start="0" data-duration="${TOTAL}" data-track-index="2" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:40"></div>
${voices}
      <audio id="music" src="assets/music/bed-full.mp3" data-start="0" data-duration="${TOTAL}" data-track-index="5" data-volume="0.13"></audio>
${sfx}
    </div>
    <script>
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = gsap.timeline({ paused: true });
    </script>
  </body>
</html>
`);
fs.writeFileSync("timing.json", JSON.stringify({ TOTAL, timing }, null, 1));
console.log("TOTAL", TOTAL, "scenes", timing.filter((s) => fs.existsSync(`src/scenes/${s.id}.html`)).length);
