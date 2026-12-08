import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { Playback, reducedMotion } from "./playback";
import { downloadJson } from "./export";

interface SeedCase { seed: number; width_ratio: number; widths_r10: number[]; widths_r05: number[] }
interface BootData extends StudyData {
  systems: string[];
  seeds: SeedCase[];
  bleu: { mean: number; ci95: [number, number]; ratios: number[] };
}

const PREFS_KEY = "comparemt-bootstrap-prefs";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const SVG = "http://www.w3.org/2000/svg";

function el<K extends keyof SVGElementTagNameMap>(tag: K, attrs: Record<string, string | number>): SVGElementTagNameMap[K] {
  const node = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  return node;
}

function bracket(svg: SVGSVGElement, x0: number, x1: number, y: number, h: number, cls: string): void {
  const d = `M${x0 + 6},${y - h} H${x0} V${y + h} H${x0 + 6} M${x1 - 6},${y - h} H${x1} V${y + h} H${x1 - 6}`;
  svg.append(el("path", { d, class: cls }));
}

function drawRuler(data: BootData): void {
  const host = document.querySelector<HTMLElement>("#ruler")!;
  const W = 560, H = 150, lo = 1.25, hi = 1.55, padL = 16, padR = 16;
  const x = (v: number) => padL + ((v - lo) / (hi - lo)) * (W - padL - padR);
  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, "aria-hidden": "true", focusable: "false" });
  svg.append(el("line", { x1: padL, x2: W - padR, y1: 112, y2: 112, class: "axis" }));
  svg.append(el("line", { x1: x(1.3), x2: x(1.3), y1: 20, y2: 112, class: "rule" }));
  svg.append(el("line", { x1: x(Math.SQRT2), x2: x(Math.SQRT2), y1: 20, y2: 112, class: "rule dashed" }));
  const t = (v: number, y: number, text: string, anchor = "middle") => { const n = el("text", { x: x(v), y, "text-anchor": anchor, class: "lab" }); n.textContent = text; svg.append(n); };
  t(1.3, 14, "1.30");
  t(Math.SQRT2, 14, "1.414");
  const [c0, c1] = data.bleu.ci95;
  bracket(svg, x(c0), x(c1), 86, 10, "ci");
  svg.append(el("circle", { cx: x(data.bleu.mean), cy: 86, r: 5, class: "mean" }));
  t(c0, 146, c0.toFixed(4), "start");
  t(c1, 146, c1.toFixed(4), "end");
  t(data.bleu.mean - 0.006, 90, `mean ${data.bleu.mean.toFixed(3)}`, "end");
  data.seeds.forEach((s, i) => {
    const y = 34 + (i % 2) * 12;
    svg.append(el("circle", { cx: x(s.width_ratio), cy: y, r: 4, class: "seed" }));
  });
  host.append(svg);
}

function mean(xs: number[]): number { return xs.reduce((a, b) => a + b, 0) / xs.length; }

function renderSeed(data: BootData, s: SeedCase): void {
  const host = document.querySelector<HTMLElement>("#brackets")!;
  host.replaceChildren();
  const W = 560, rowH = 56, max = 3, padL = 64, padR = 16;
  const scale = (W - padL - padR) / max;
  const svg = el("svg", { viewBox: `0 0 ${W} ${rowH * 2 + 28}`, role: "img", "aria-label": `Seed ${s.seed}: ` + data.systems.map((n, i) => `${n} ${s.widths_r10[i].toFixed(2)} points at ratio 1.0, ${s.widths_r05[i].toFixed(2)} at ratio 0.5`).join("; ") });
  const cx = padL + (W - padL - padR) / 2;
  data.systems.forEach((name, i) => {
    const y = 28 + i * rowH;
    const lab = el("text", { x: 0, y: y + 5, class: "lab sys" }); lab.textContent = name; svg.append(lab);
    const w05 = s.widths_r05[i] * scale, w10 = s.widths_r10[i] * scale;
    bracket(svg, cx - w05 / 2, cx + w05 / 2, y, 14, "wide");
    bracket(svg, cx - w10 / 2, cx + w10 / 2, y, 8, "narrow");
  });
  const axisY = rowH * 2 + 12;
  svg.append(el("line", { x1: cx - 1.5 * scale, x2: cx + 1.5 * scale, y1: axisY, y2: axisY, class: "axis" }));
  host.append(svg);

  const facts = document.querySelector<HTMLElement>("#facts")!;
  facts.replaceChildren();
  const add = (k: string, v: string) => { const dt = document.createElement("dt"); dt.textContent = k; const dd = document.createElement("dd"); dd.textContent = v; dd.className = "fig"; facts.append(dt, dd); };
  data.systems.forEach((name, i) => add(`${name} width, ratio 1.0 then 0.5`, `${s.widths_r10[i].toFixed(2)} then ${s.widths_r05[i].toFixed(2)} BLEU points`));
  add("Width ratio, this seed", s.width_ratio.toFixed(3));
  const cmp = document.querySelector<HTMLElement>("#compare")!;
  const side = s.width_ratio > data.bleu.mean ? "above" : "below";
  cmp.textContent = `Seed ${s.seed} sits ${side} the mean of 4 of 4 seeds (${data.bleu.mean.toFixed(3)}); the square root of 2 is 1.414.`;
  document.querySelectorAll<HTMLButtonElement>("#seeds button").forEach((b) => {
    const on = Number(b.dataset.seed) === s.seed;
    b.setAttribute("aria-checked", String(on));
    b.tabIndex = on ? 0 : -1;
  });
}

function render(data: BootData): void {
  drawRuler(data);
  const prefs = readPrefs(PREFS_KEY, { seed: 0 });
  let current = data.seeds.find((s) => s.seed === prefs.seed) ?? data.seeds[0];
  const seedsBox = document.querySelector<HTMLElement>("#seeds")!;
  seedsBox.replaceChildren();
  const choose = (s: SeedCase, save = true) => { current = s; renderSeed(data, s); if (save) writePrefs(PREFS_KEY, { seed: s.seed }); };
  data.seeds.forEach((s, i) => {
    const b = document.createElement("button");
    b.type = "button"; b.setAttribute("role", "radio"); b.dataset.seed = String(s.seed);
    b.textContent = `Seed ${s.seed}`;
    b.addEventListener("click", () => choose(s));
    b.addEventListener("keydown", (e) => {
      const step = e.key === "ArrowRight" || e.key === "ArrowDown" ? 1 : e.key === "ArrowLeft" || e.key === "ArrowUp" ? -1 : 0;
      if (!step) return;
      e.preventDefault();
      const next = data.seeds[(i + step + data.seeds.length) % data.seeds.length];
      choose(next);
      seedsBox.querySelector<HTMLButtonElement>(`[data-seed="${next.seed}"]`)!.focus();
    });
    seedsBox.append(b);
  });
  choose(current, false);

  const play = document.querySelector<HTMLButtonElement>("#play")!;
  const playstate = document.querySelector<HTMLElement>("#playstate")!;
  if (reducedMotion.matches) { play.hidden = true; playstate.hidden = true; }
  const pb = new Playback(data.seeds.length, 900, (i) => choose(data.seeds[i], false), (st) => {
    playstate.textContent = st;
    play.textContent = st === "playing" ? "Pause" : st === "done" ? "Replay" : "Play";
  });
  play.addEventListener("click", () => {
    if (play.textContent === "Pause") pb.pause();
    else { if (play.textContent === "Replay") pb.reset(); pb.play(); }
  });

  const claimList = document.querySelector<HTMLElement>("#claim-list")!;
  claimList.replaceChildren(...data.claims.map((c) => { const li = document.createElement("li"); li.textContent = `${c.id}: ${c.text}`; return li; }));

  document.querySelector("#export")!.addEventListener("click", () => {
    downloadJson(`comparemt-seed-${current.seed}.json`, {
      kind: "comparemt-bootstrap-seed", seed: current.seed, systems: data.systems,
      widths_r10: current.widths_r10, widths_r05: current.widths_r05, width_ratio: current.width_ratio,
      recomputed_ratio: mean(current.widths_r05.map((w, i) => w / current.widths_r10[i])),
      four_seed_mean: data.bleu.mean,
    }, data, ["C2", "C4", "C15"]);
  });
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = (await loadData()) as BootData;
    if (!Array.isArray(data.seeds) || !data.bleu) throw new Error("unexpected data shape");
    if (!app.hasAttribute("data-ready")) render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.hidden = true;
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
