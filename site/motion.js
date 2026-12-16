const $ = (s) => document.querySelector(s);
const canvas = $("canvas"),
  ctx = canvas.getContext("2d"),
  pause = $("#pause"),
  next = $("#next");
const media = matchMedia("(prefers-reduced-motion: reduce)");
const { sin, cos, PI } = Math,
  T = PI * 2;
const colors = [
  [225, 194, 117],
  [255, 163, 144],
  [107, 215, 175],
  [255, 147, 85],
  [241, 225, 190],
];
let age = 0,
  stopped = media.matches,
  active = 0,
  selected = 0,
  progress = 1,
  raf = 0,
  last = 0;
let spin = 0,
  priorSpin = 0;
let pitch = 0,
  yaw = 0,
  ax = 0,
  ay = 0;
// A rippled halo behind the portrait. Keep the same point order across all five forms.
const points = [];
for (let i = 0; i < 168; i++) {
  const t = (T * i) / 168;
  for (let j = 0; j < 28; j++) {
    const v = (j * T) / 28,
      u = t * 2,
      s = i < 84 ? -1 : 1;
    const radius = 0.92 + 0.17 * cos(v) + 0.055 * sin(16 * t + v),
      halo = [
        radius * cos(t),
        radius * sin(t),
        0.22 * sin(v) + 0.14 * cos(3 * t),
      ];
    const r = 0.575 + 0.16 * cos(v),
      ring = [
        s * 0.345 + r * cos(u),
        r * sin(u) * 0.86 - 0.08 * s,
        0.16 * sin(v) + s * 0.32 * sin(u),
      ];
    const x = i / 84 - 1,
      z = j / 14 - 1;
    const h = Math.max(
      0,
      1.33 - 1.65 * Math.abs(x + 0.17) - 1.1 * Math.abs(z + 0.06),
      0.86 - 1.74 * Math.abs(x - 0.48) - 1.1 * Math.abs(z - 0.12),
    );
    const peak = [
      x * 0.79 - z * 0.32,
      0.33 + z * 0.29 + x * 0.04 - h,
      z * 0.8 + x * 0.2,
    ];
    const a = 0.8 + 0.2 * cos(v);
    const heart = [
      a * sin(t) ** 3,
      (-a * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t))) / 17 -
        0.09,
      0.27 * sin(v),
    ];
    const lat = ((j + 0.5) * PI) / 28;
    const ball = [
      0.84 * sin(lat) * cos(t),
      0.84 * cos(lat),
      0.84 * sin(lat) * sin(t),
    ];
    points.push({
      forms: [halo, ring, peak, heart, ball],
      cur: halo.slice(),
      from: halo.slice(),
    });
  }
}
let color = colors[0].slice(),
  prior = color;
function change(id) {
  if (active === id) return;
  for (const p of points) p.from = p.cur.slice();
  priorSpin = spin;
  prior = color.slice();
  active = id;
  progress = stopped ? 1 : 0;
  $("figure").classList.toggle("preview", id !== 0);
  next.textContent = "0" + (id + 1) + " / 05";
  render(0);
}
function render(dt) {
  age += dt;
  progress = Math.min(1, progress + dt * 1.55);
  const f = progress * progress * (3 - 2 * progress);
  color = colors[active].map((c, i) =>
    Math.round(prior[i] + (c - prior[i]) * f),
  );
  pitch += (ax - pitch) * 0.11;
  yaw += (ay - yaw) * 0.11;
  const angle = age * 0.32,
    scale = canvas.width * 0.36;
  const rx = 0.17 * sin(angle * 1.8) + pitch,
    ry = 0.32 * sin(angle) + yaw,
    rz = angle * 0.42;
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  ctx.fillStyle = "rgb(" + color.join(",") + ")";
  const mobile = canvas.clientWidth < 250;
  spin =
    priorSpin +
    f *
      Math.atan2(
        sin((active === 0 ? rz : 0) - priorSpin),
        cos((active === 0 ? rz : 0) - priorSpin),
      );
  const c = cos(spin),
    s = sin(spin);
  for (let i = 0; i < points.length; i++) {
    const { forms, from, cur } = points[i];
    for (let k = 0; k < 3; k++)
      cur[k] = from[k] + (forms[active][k] - from[k]) * f;
    if (mobile && i % 2) continue;
    const [x, y, z] = cur;
    const X = x * c - y * s,
      Y = x * s + y * c;
    const xx = X * cos(ry) - z * sin(ry),
      zz = X * sin(ry) + z * cos(ry),
      yy = Y * cos(rx) + zz * sin(rx);
    const depth = zz * cos(rx) - Y * sin(rx),
      persp = 1 + 0.12 * depth;
    ctx.globalAlpha = Math.max(0.13, Math.min(0.98, 0.58 + depth * 0.64));
    const size = scale * (mobile ? 0.012 : 0.009) * (1 + depth * 0.45);
    ctx.beginPath();
    ctx.arc(
      canvas.width * 0.5 + xx * persp * scale,
      canvas.height * (mobile ? 0.425 : 0.444) + yy * persp * scale,
      size,
      0,
      T,
    );
    ctx.fill();
  }
  if (!stopped && !raf && !document.hidden) raf = requestAnimationFrame(tick);
}
function tick(t) {
  raf = 0;
  if (stopped) return;
  if (t - last < 30) {
    raf = requestAnimationFrame(tick);
    return;
  }
  const dt = last ? Math.min(0.065, (t - last) / 1000) : 0;
  last = t;
  render(dt);
}
function setPause(flag) {
  stopped = flag;
  pause.setAttribute("aria-label", flag ? "Play animation" : "Pause animation");
  pause.innerHTML =
    '<svg viewBox="0 0 16 16"><path d="' +
    (flag ? "M3 1L15 8 3 15Z" : "M3 2h3v12H3zM10 2h3v12h-3z") +
    '"/></svg>';
  if (flag) {
    cancelAnimationFrame(raf);
    raf = 0;
    progress = 1;
  }
  last = 0;
  render(0);
}
new ResizeObserver(() => {
  canvas.height = canvas.width = Math.round(
    canvas.clientWidth * Math.min(2, devicePixelRatio),
  );
  render(0);
}).observe(canvas);
pause.onclick = () => setPause(!stopped);
media.onchange = () => setPause(media.matches);
document.onvisibilitychange = () => {
  if (!document.hidden) render(0);
};
$("#shape").onclick = next.onclick = () => {
  selected = (active + 1) % 5;
  change(selected);
};
$("#shape").onpointermove = (e) => {
  if (stopped) return;
  ax = (e.offsetY / canvas.clientHeight - 0.5) * 0.85;
  ay = (e.offsetX / canvas.clientWidth - 0.5) * 1.1;
};
$("#shape").onpointerleave = () => {
  ax = ay = 0;
};
document.querySelectorAll("#projects a").forEach((link, i) => {
  link.onpointerenter = (e) => {
    if (e.pointerType === "mouse") change(i + 1);
  };
  link.onfocus = () => change(i + 1);
  link.onblur = () => change(selected);
});
$("#projects").onpointerleave = () => change(selected);
const tabs = [...document.querySelectorAll(".tabs button")];
function showPanel(id) {
  for (const tab of tabs) {
    const panel = document.getElementById(tab.getAttribute("aria-controls"));
    tab.setAttribute("aria-pressed", String(panel.id === id));
    panel.hidden = panel.id !== id;
  }
  selected = 0;
  change(0);
}
function syncPanel() {
  const id = location.hash.slice(1);
  showPanel(["projects", "writing", "snippets"].includes(id) ? id : "about");
}
tabs.forEach(
  (tab) =>
    (tab.onclick = () => {
      const id = tab.getAttribute("aria-controls");
      history.replaceState(null, "", "#" + id);
      showPanel(id);
    }),
);
window.addEventListener("hashchange", syncPanel);
syncPanel();
for (const item of document.querySelectorAll(".controls,.tabs,#shape"))
  item.hidden = false;
setPause(stopped);

const stories = [...document.querySelectorAll("#story p")];
const shuffle = $("#shuffle");
let storyIndex = 0;
shuffle.hidden = false;
shuffle.onclick = () => {
  stories[storyIndex].hidden = true;
  storyIndex = (storyIndex + 1) % stories.length;
  stories[storyIndex].hidden = false;
  if (!stopped) {
    shuffle
      .querySelector("svg")
      .animate(
        [{ transform: "rotate(-12deg)" }, { transform: "rotate(348deg)" }],
        { duration: 460, easing: "ease-out" },
      );
    stories[storyIndex].animate(
      [
        { opacity: 0, transform: "translateY(5px)" },
        { opacity: 1, transform: "translateY(0)" },
      ],
      { duration: 300 },
    );
  }
};
