const $ = (s) => document.querySelector(s);
const media = matchMedia("(prefers-reduced-motion: reduce)");

// Render the dotted halo once per size. Only the canvas rotates.
const canvas = $("figure canvas");
const ctx = canvas.getContext("2d");
function drawHalo() {
  const width = canvas.clientWidth;
  const size = Math.round(width * Math.min(2, devicePixelRatio));
  canvas.width = canvas.height = size;
  const scale = size * 0.36;
  const { sin, cos, PI } = Math;
  ctx.fillStyle = "#e1c275";
  for (let i = 0; i < 168; i++) {
    const t = (2 * PI * i) / 168;
    for (let j = 0; j < 28; j += width < 250 ? 2 : 1) {
      const v = (2 * PI * j) / 28;
      const depth = 0.22 * sin(v) + 0.14 * cos(3 * t);
      const radius = 0.92 + 0.17 * cos(v) + 0.055 * sin(16 * t + v);
      const distance = radius * scale * (1 + 0.12 * depth);
      const dot = scale * (width < 250 ? 0.012 : 0.009) * (1 + depth * 0.45);
      ctx.globalAlpha = 0.58 + depth * 0.64;
      ctx.beginPath();
      ctx.arc(
        size / 2 + distance * cos(t),
        size / 2 + distance * sin(t),
        dot,
        0,
        2 * PI,
      );
      ctx.fill();
    }
  }
}
if (ctx) new ResizeObserver(drawHalo).observe(canvas);

const tabs = [...document.querySelectorAll(".tabs button")];
function showPanel(id) {
  for (const tab of tabs) {
    const panel = document.getElementById(tab.getAttribute("aria-controls"));
    tab.setAttribute("aria-pressed", String(panel.id === id));
    panel.hidden = panel.id !== id;
  }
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
$(".tabs").hidden = false;

const stories = [...document.querySelectorAll("#story p")];
const shuffle = $("#shuffle");
let storyIndex = 0;
shuffle.hidden = false;
shuffle.onclick = () => {
  stories[storyIndex].hidden = true;
  storyIndex = (storyIndex + 1) % stories.length;
  stories[storyIndex].hidden = false;
  if (!media.matches) {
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
