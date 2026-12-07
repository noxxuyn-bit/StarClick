const tg = window.Telegram?.WebApp;
tg?.ready();
tg?.expand();

const initData = tg?.initData || "";
const headers = {"X-Telegram-Init-Data": initData};
const $ = id => document.getElementById(id);

const balance = $("balance");
const clicks = $("clicks");
const button = $("hit");
const santa = $("santa");
const floating = $("floating");
const progress = $("progress");
const progressText = $("progressText");

let total = 0;

function updateStats(data) {
  balance.textContent = data.balance;
  clicks.textContent = data.clicks;
  total = Number(data.clicks) || 0;
  const stage = total % 100;
  progress.style.width = stage + "%";
  progressText.textContent = `${stage} / 100`;
  $("profileBalance").textContent = data.balance;
  $("profileClicks").textContent = data.clicks;
}

if (tg?.initDataUnsafe?.user) {
  const name = tg.initDataUnsafe.user.first_name || "Player";
  $("profile").textContent = name;
  $("profileName").textContent = name;
}

async function loadState() {
  try {
    const response = await fetch("/api/state", {headers});
    if (!response.ok) {
      button.disabled = true;
      button.innerHTML = "BOT ORQALI OCHING";
      return;
    }
    updateStats(await response.json());
  } catch (error) {
    button.disabled = true;
    button.innerHTML = "ULANISHDA XATOLIK";
  }
}

button.addEventListener("click", async () => {
  if (button.disabled) return;
  button.disabled = true;
  try {
    const response = await fetch("/api/click", {
      method: "POST",
      headers: {...headers, "Content-Type": "application/json"},
      body: "{}"
    });
    if (!response.ok) throw new Error("Authentication error");
    const data = await response.json();
    updateStats(data);

    santa.style.animation = "none";
    santa.style.transform = "scale(.9) rotate(-7deg)";
    setTimeout(() => {
      santa.style.transform = "";
      santa.style.animation = "";
    }, 160);

    floating.textContent = "+1 ⭐";
    floating.classList.remove("show");
    void floating.offsetWidth;
    floating.classList.add("show");
    tg?.HapticFeedback?.impactOccurred("medium");
  } catch (error) {
    tg?.showAlert?.("O‘yinni Telegram bot orqali oching.");
  } finally {
    button.disabled = false;
  }
});

document.querySelectorAll(".nav-item").forEach(item => {
  item.addEventListener("click", () => {
    const page = item.dataset.page;
    document.querySelectorAll(".page").forEach(p => p.classList.remove("active"));
    $("page-" + page)?.classList.add("active");
    document.querySelectorAll(".nav-item").forEach(n => n.classList.remove("active"));
    document.querySelectorAll(`.nav-item[data-page="${page}"]`).forEach(n => n.classList.add("active"));
    tg?.HapticFeedback?.selectionChanged();
    window.scrollTo({top: 0, behavior: "smooth"});
  });
});

loadState();
