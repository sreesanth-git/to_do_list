const csrftoken = document.cookie
  .split("; ")
  .find((row) => row.startsWith("csrftoken="))
  ?.split("=")[1];

document.querySelector("[data-mobile-menu]")?.addEventListener("click", () => {
  document.querySelector("[data-sidebar]")?.classList.toggle("open");
});

document.querySelector("[data-theme-toggle]")?.addEventListener("click", () => {
  const next = document.body.dataset.theme === "dark" ? "light" : "dark";
  document.body.dataset.theme = next;
  localStorage.setItem("todo-theme", next);
});

const savedTheme = localStorage.getItem("todo-theme");
if (savedTheme) document.body.dataset.theme = savedTheme;

document.querySelectorAll("[data-toggle-task]").forEach((form) => {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const response = await fetch(form.action, {
      method: "POST",
      headers: { "X-CSRFToken": csrftoken || "" },
    });
    if (!response.ok) return;
    const data = await response.json();
    const card = form.closest(".task-card");
    card?.classList.toggle("is-complete", data.completed);
    if (data.completed) burstConfetti();
  });
});

async function loadReminders() {
  const stack = document.querySelector("[data-reminder-stack]");
  if (!stack || !document.body.querySelector(".topbar")) return;
  try {
    const response = await fetch("/api/reminders/due/");
    if (!response.ok) return;
    const data = await response.json();
    stack.innerHTML = "";
    data.reminders.forEach((reminder) => {
      const toast = document.createElement("div");
      toast.className = "toast";
      toast.innerHTML = `<strong>${reminder.kind}: ${reminder.title}</strong><span>${reminder.time}</span>`;
      stack.appendChild(toast);
    });
  } catch (error) {
    return;
  }
}
loadReminders();
setInterval(loadReminders, 60000);

let timerSeconds = 25 * 60;
let timerId = null;
const timerEl = document.querySelector("[data-timer]");

function renderTimer() {
  if (!timerEl) return;
  const minutes = String(Math.floor(timerSeconds / 60)).padStart(2, "0");
  const seconds = String(timerSeconds % 60).padStart(2, "0");
  timerEl.textContent = `${minutes}:${seconds}`;
}

document.querySelector("[data-timer-start]")?.addEventListener("click", () => {
  if (timerId) return;
  timerId = setInterval(() => {
    timerSeconds = Math.max(0, timerSeconds - 1);
    renderTimer();
    if (timerSeconds === 0) {
      clearInterval(timerId);
      timerId = null;
      burstConfetti();
    }
  }, 1000);
});

document.querySelector("[data-timer-reset]")?.addEventListener("click", () => {
  clearInterval(timerId);
  timerId = null;
  timerSeconds = 25 * 60;
  renderTimer();
});

function burstConfetti() {
  const canvas = document.querySelector("[data-confetti]");
  if (!canvas) return;
  const ctx = canvas.getContext("2d");
  canvas.width = window.innerWidth;
  canvas.height = window.innerHeight;
  const colors = ["#2563eb", "#14b8a6", "#f97316", "#ef4444", "#facc15"];
  const pieces = Array.from({ length: 90 }, () => ({
    x: canvas.width / 2,
    y: canvas.height / 3,
    vx: (Math.random() - 0.5) * 12,
    vy: Math.random() * -9 - 3,
    size: Math.random() * 7 + 4,
    color: colors[Math.floor(Math.random() * colors.length)],
    life: 80,
  }));
  function draw() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    pieces.forEach((piece) => {
      piece.x += piece.vx;
      piece.y += piece.vy;
      piece.vy += 0.28;
      piece.life -= 1;
      ctx.fillStyle = piece.color;
      ctx.fillRect(piece.x, piece.y, piece.size, piece.size * 0.65);
    });
    if (pieces.some((piece) => piece.life > 0)) requestAnimationFrame(draw);
    else ctx.clearRect(0, 0, canvas.width, canvas.height);
  }
  draw();
}
