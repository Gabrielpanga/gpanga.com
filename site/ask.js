const question = document.querySelector("#question");
const answers = document.querySelector("#answers");
const reset = document.querySelector("#reset");
const statusLine = document.querySelector("#status");
const entries = Array.from(answers.children, (element) => ({
  element,
  tags: new Set(element.dataset.terms.split(" ")),
}));
function search(value) {
  const terms = new Set(
    value
      .toLowerCase()
      .normalize("NFD")
      .replace(/\p{M}/gu, "")
      .replace(/pre[\s-]+ai\b/g, "preai")
      .match(/[a-z0-9]+/g) || [],
  );
  const ranked = entries
    .map(({ element, tags }) => ({
      element,
      score: [...terms].filter((t) => tags.has(t)).length,
    }))
    .sort((a, b) => b.score - a.score);
  const all = !value.trim();
  let count = 0;
  for (const { element, score } of ranked) {
    element.hidden = !all && (!score || score < ranked[0].score);
    if (!element.hidden) count++;
    answers.append(element);
  }
  reset.hidden = all;
  statusLine.textContent = all
    ? "All questions"
    : count
      ? count === 1
        ? "Closest match"
        : count + " matches"
      : "No matching note. Try a topic above.";
}
document.querySelector("#find").onclick = () => search(question.value);
question.onkeydown = (e) => {
  if (e.key === "Enter") search(question.value);
};
question.oninput = () => {
  if (!question.value.trim()) search("");
};
for (const button of document.querySelectorAll(".suggest button")) {
  button.onclick = () => {
    question.value = button.textContent;
    search(question.value);
  };
}
reset.onclick = () => {
  question.value = "";
  search("");
  question.focus();
};
document.querySelector("#search").hidden = false;
search("");
