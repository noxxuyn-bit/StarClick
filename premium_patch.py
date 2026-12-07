from pathlib import Path

html = r'''<!DOCTYPE html>
<html lang="uz">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1,maximum-scale=1,user-scalable=no">
<meta name="theme-color" content="#080d20">
<title>StarClick — Santa Boss</title>
<script src="https://telegram.org/js/telegram-web-app.js"></script>
<link rel="stylesheet" href="/static/style.css">
</head>
<body>
<div class="ambient"></div>
<div class="snow" id="snow"></div>

<div class="app-shell">
  <header class="topbar">
    <div class="brand">
      <div class="brand-icon">✦</div>
      <div><b>STAR<span>CLICK</span></b><small>WINTER EDITION</small></div>
    </div>
    <div class="online"><i></i> LIVE GAME</div>
  </header>

  <section class="welcome">
    <div><small class="eyebrow">XUSH KELIBSIZ</small>
      <h1>Salom, <span id="profile">Player</span> 👋</h1>
      <p>Santa Boss bilan sarguzasht boshlanadi!</p>
    </div>
    <div class="avatar">🎅</div>
  </section>

  <section class="wallet glass">
    <div class="wallet-top"><span>⭐ SIZNING YULDUZLARINGIZ</span><span class="wallet-tag">MY BALANCE</span></div>
    <div class="wallet-value"><span>✦</span><strong id="balance">0</strong></div>
    <div class="wallet-bottom"><span>Virtual o‘yin ballari</span><span>⭐ STAR POINTS</span></div>
  </section>

  <main>
    <section class="page active" id="page-home">
      <div class="section-heading"><div><small class="eyebrow">ASOSIY MAYDON</small><h2>Santa Boss 🎅</h2></div><span class="season">❄ WINTER EVENT</span></div>
      <div class="arena">
        <div class="arena-glow"></div><div class="moon">🌕</div>
        <div class="orbit orbit-one"></div><div class="orbit orbit-two"></div>
        <div class="sparkles">✦　✧　✦　✧</div>
        <div class="scene">
          <img class="santa" id="santa" src="/static/images/santa.png" alt="Santa Boss">
          <div id="floating" class="floating"></div>
        </div>
        <div class="boss-label"><span class="boss-dot"></span> FINAL BOSS <span>• LVL 01</span></div>
      </div>

      <div class="progress-card glass">
        <div class="progress-info"><span>⭐ KEYINGI BOSQICH</span><b id="progressText">0 / 100</b></div>
        <div class="progress"><div class="progress-fill" id="progress"></div></div>
        <small>Har 100 ta bosishda progress to‘ladi</small>
      </div>

      <button id="hit" class="hit"><span>⭐</span> BOSSNI UR! <span>⭐</span><small>+1 VIRTUAL YULDUZ</small></button>

      <div class="stats-grid">
        <div class="stat glass"><span>👊</span><small>JAMI BOSISHLAR</small><b id="clicks">0</b></div>
        <div class="stat glass"><span>🔥</span><small>O‘YIN HOLATI</small><b>ACTIVE</b></div>
      </div>
    </section>

    <section class="page" id="page-missions">
      <div class="section-heading"><div><small class="eyebrow">YANGI MAQSADLAR</small><h2>Missiyalar 🎯</h2></div></div>
      <div class="feature-card glass"><div class="feature-icon">🚀</div><h3>Missiyalar tayyorlanmoqda</h3><p>Tez orada kundalik vazifalar va bajarilgan topshiriqlar uchun virtual yulduzlar qo‘shiladi.</p><span class="coming">TEZ KUNDA</span></div>
    </section>

    <section class="page" id="page-leaderboard">
      <div class="section-heading"><div><small class="eyebrow">ENG FAOL O‘YINCHILAR</small><h2>Reyting 🏆</h2></div></div>
      <div class="feature-card glass"><div class="feature-icon">🏆</div><h3>Reyting jadvali</h3><p>O‘yinchilar reytingi server bazasiga ulanmoqda. Reyting tayyor bo‘lgach, haqiqiy natijalar ko‘rsatiladi.</p><span class="coming">TEZ KUNDA</span></div>
    </section>

    <section class="page" id="page-rewards">
      <div class="section-heading"><div><small class="eyebrow">VIRTUAL SOVG‘ALAR</small><h2>Mukofotlar 🎁</h2></div></div>
      <div class="feature-card glass"><div class="feature-icon">🎁</div><h3>Mukofotlar markazi</h3><p>O‘yin ichidagi virtual sovg‘alar va yutuqlar tizimi keyingi bosqichda qo‘shiladi.</p><span class="coming">TEZ KUNDA</span></div>
    </section>

    <section class="page" id="page-profile">
      <div class="section-heading"><div><small class="eyebrow">O‘YINCHI MA’LUMOTLARI</small><h2>Profil 👤</h2></div></div>
      <div class="profile-card glass"><div class="profile-avatar">🎅</div><h3 id="profileName">Player</h3><span class="coming">STARCLICK PLAYER</span>
        <div class="profile-stats"><div><b id="profileBalance">0</b><small>YULDUZLAR</small></div><div><b id="profileClicks">0</b><small>BOSISHLAR</small></div></div>
      </div>
    </section>
  </main>

  <nav class="bottom-nav">
    <button class="nav-item active" data-page="home"><span>🏠</span><small>Home</small></button>
    <button class="nav-item" data-page="missions"><span>🎯</span><small>Missiya</small></button>
    <button class="nav-item nav-main" data-page="home"><span>⭐</span><small>Play</small></button>
    <button class="nav-item" data-page="leaderboard"><span>🏆</span><small>Reyting</small></button>
    <button class="nav-item" data-page="profile"><span>👤</span><small>Profil</small></button>
  </nav>
  <footer>❄ STARCLICK <span>•</span> VIRTUAL GAME EXPERIENCE ❄</footer>
</div>
<script src="/static/app.js"></script>
</body>
</html>'''

css = r'''@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
:root{color-scheme:dark;--bg:#080d20;--panel:#111b35;--gold:#ffd76a;--cyan:#73dcff;--muted:#91a2c4;--line:#ffffff13}
*{box-sizing:border-box}
body{margin:0;min-height:100vh;background:radial-gradient(ellipse at 50% -10%,#263d70 0,#101b38 38%,#080d20 75%);color:#f7f8ff;font-family:Inter,system-ui,sans-serif;overflow-x:hidden}
button{font:inherit}
.ambient{position:fixed;inset:0;pointer-events:none;background:radial-gradient(circle at 10% 35%,#31a8ff12,transparent 30%),radial-gradient(circle at 90% 55%,#a855f712,transparent 32%);z-index:-1}
.snow{position:fixed;inset:0;pointer-events:none;opacity:.22;background-image:radial-gradient(#fff 1px,transparent 1px),radial-gradient(#bceaff 1px,transparent 1px);background-size:73px 73px,113px 113px;background-position:0 0,35px 45px;animation:snowfall 22s linear infinite}
@keyframes snowfall{to{background-position:0 500px,35px 545px}}
.app-shell{width:min(100%,520px);margin:auto;padding:env(safe-area-inset-top) 17px calc(100px + env(safe-area-inset-bottom))}
.topbar{height:65px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--line)}
.brand{display:flex;align-items:center;gap:10px}.brand-icon{width:37px;height:37px;border-radius:13px;background:linear-gradient(145deg,#ffe68d,#e99c2c);display:grid;place-items:center;color:#56350b;font-size:24px;box-shadow:0 5px 22px #f6b83c44}
.brand b{font-size:16px;letter-spacing:1.5px}.brand b span{color:var(--gold)}.brand small{display:block;color:#8295bc;font-size:8px;letter-spacing:2px;margin-top:3px}
.online{font-size:9px;letter-spacing:1px;color:#9de8c5;border:1px solid #55d89b38;border-radius:20px;padding:8px 10px}.online i,.boss-dot{display:inline-block;width:6px;height:6px;border-radius:50%;background:#5be3a0;box-shadow:0 0 9px #5be3a0;margin-right:5px}
.welcome{display:flex;align-items:center;justify-content:space-between;padding:22px 2px 17px}.eyebrow{font-size:9px;letter-spacing:1.8px;color:#8ca4d0;font-weight:800}.welcome h1{font-size:21px;margin:6px 0}.welcome h1 span{color:var(--gold)}.welcome p{margin:0;color:var(--muted);font-size:11px}.avatar{width:46px;height:46px;border-radius:16px;background:linear-gradient(145deg,#233d6a,#172440);display:grid;place-items:center;font-size:26px;border:1px solid #ffffff20}
.glass{background:linear-gradient(135deg,#1a2a4bdb,#101a32e8);border:1px solid #ffffff16;box-shadow:0 12px 35px #0003,inset 0 1px #ffffff0b;backdrop-filter:blur(15px)}
.wallet{padding:16px 18px;border-radius:19px;background:linear-gradient(115deg,#273b62,#172443 60%,#26314e);position:relative;overflow:hidden}.wallet:after{content:"✦";position:absolute;right:25px;top:12px;font-size:80px;color:#ffffff09}
.wallet-top,.wallet-bottom{display:flex;justify-content:space-between;align-items:center;font-size:9px;letter-spacing:1px;color:#bdcce8}.wallet-tag{color:var(--gold);font-weight:800}.wallet-value{display:flex;align-items:center;gap:10px;margin:8px 0}.wallet-value span{font-size:25px;color:var(--gold);text-shadow:0 0 15px #ffd76a66}.wallet-value strong{font-size:34px;letter-spacing:-1px}.wallet-bottom{font-size:9px;color:#94a8ca}
main{padding-top:24px}.section-heading{display:flex;align-items:center;justify-content:space-between;margin-bottom:13px}.section-heading h2{font-size:20px;margin:5px 0 0}.season{font-size:8px;letter-spacing:1px;color:#a6ddff;border:1px solid #6ecfff35;padding:7px 9px;border-radius:20px}
.arena{height:330px;position:relative;overflow:hidden;border-radius:23px;border:1px solid #ffffff18;background:radial-gradient(ellipse at 50% 72%,#376da7 0,#18345c 36%,#101a36 72%,#10162b);box-shadow:inset 0 -35px 65px #050b1c99,0 15px 35px #0004}
.arena:after{content:"";position:absolute;bottom:0;left:0;right:0;height:58px;background:linear-gradient(transparent,#e2f4ff15);pointer-events:none}
.arena-glow{position:absolute;width:260px;height:260px;left:50%;top:45px;transform:translateX(-50%);border-radius:50%;background:#55baff1b;filter:blur(28px)}
.moon{position:absolute;right:25px;top:20px;font-size:28px;filter:drop-shadow(0 0 13px #fff8)}
.orbit{position:absolute;border:1px solid #9bdcff18;border-radius:50%;left:50%;top:50%;transform:translate(-50%,-50%)}
.orbit-one{width:285px;height:285px}.orbit-two{width:225px;height:225px;border-style:dashed}
.sparkles{position:absolute;top:38px;left:0;right:0;text-align:center;color:#ffe8a4;letter-spacing:7px;animation:twinkle 2s ease-in-out infinite alternate}
@keyframes twinkle{to{opacity:.4;transform:scale(.95)}}
.scene{position:absolute;inset:12px 0 20px;display:flex;justify-content:center;align-items:center}
.santa{position:relative;z-index:2;width:min(88%,330px);height:100%;object-fit:contain;filter:drop-shadow(0 16px 20px #0009);animation:santaIdle 3s ease-in-out infinite;user-select:none;-webkit-user-drag:none}
@keyframes santaIdle{0%,100%{transform:translateY(0) rotate(-1deg)}50%{transform:translateY(-8px) rotate(1deg)}}
.floating{position:absolute;z-index:5;top:26%;left:50%;font-size:25px;font-weight:900;color:#ffe17c;text-shadow:0 2px 15px #ffb72e;opacity:0;pointer-events:none}
.floating.show{animation:floatUp .75s ease-out forwards}
@keyframes floatUp{0%{opacity:0;transform:translate(-50%,15px) scale(.7)}20%{opacity:1}100%{opacity:0;transform:translate(20px,-85px) scale(1.2)}}
.boss-label{position:absolute;z-index:3;bottom:13px;left:50%;transform:translateX(-50%);white-space:nowrap;padding:8px 13px;border-radius:20px;background:#081329bd;border:1px solid #ffffff1c;font-size:8px;font-weight:800;letter-spacing:1.2px}.boss-label>span:last-child{color:#a9bad8}
.progress-card{margin-top:13px;padding:13px 15px;border-radius:16px}.progress-info{display:flex;justify-content:space-between;font-size:9px;color:#c2d2ec;font-weight:700;letter-spacing:.7px}.progress-info b{color:var(--gold)}
.progress{height:7px;background:#080f22;border-radius:20px;margin:10px 0 7px;overflow:hidden}.progress-fill{height:100%;width:0;background:linear-gradient(90deg,#4acaff,#ffe078);border-radius:20px;box-shadow:0 0 12px #55cfff88;transition:width .3s}
.progress-card>small{font-size:9px;color:#8194b8}
.hit{width:100%;margin-top:14px;padding:14px 12px;border:1px solid #ffe49a88;border-radius:16px;color:#492c08;background:linear-gradient(110deg,#ffe99a,#ffbf48 55%,#ffdf80);font-weight:900;font-size:16px;letter-spacing:1px;box-shadow:0 7px 0 #a96920,0 12px 24px #ffbd4b35;cursor:pointer;transition:transform .12s,filter .12s}
.hit:active{transform:translateY(5px);box-shadow:0 2px 0 #a96920}.hit:disabled{opacity:.55;cursor:not-allowed}.hit small{display:block;font-size:8px;letter-spacing:2px;margin-top:4px;opacity:.7}
.stats-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:14px}.stat{border-radius:15px;padding:13px;display:grid;grid-template-columns:30px 1fr;align-items:center}.stat>span{grid-row:span 2;font-size:22px}.stat small{font-size:8px;color:#91a6ca;letter-spacing:.8px}.stat b{font-size:16px;margin-top:3px}
.page{display:none;min-height:330px}.page.active{display:block;animation:pageIn .25s ease}@keyframes pageIn{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}
.feature-card{text-align:center;padding:32px 23px;border-radius:22px;margin-top:18px}.feature-icon{font-size:48px;filter:drop-shadow(0 5px 15px #f7c85b44)}.feature-card h3{font-size:17px;margin:14px 0 8px}.feature-card p{font-size:12px;line-height:1.7;color:#9eafce;margin:0 auto 17px;max-width:290px}.coming{display:inline-block;padding:7px 12px;border-radius:20px;background:#ffd76a16;border:1px solid #ffd76a45;color:var(--gold);font-size:8px;font-weight:900;letter-spacing:1.5px}
.profile-card{text-align:center;padding:25px;border-radius:22px}.profile-avatar{font-size:55px}.profile-card h3{margin:8px 0 12px}.profile-stats{display:grid;grid-template-columns:1fr 1fr;margin-top:25px;padding-top:17px;border-top:1px solid var(--line)}.profile-stats b,.profile-stats small{display:block}.profile-stats b{font-size:22px}.profile-stats small{font-size:8px;color:#91a6ca;letter-spacing:1px;margin-top:5px}
.bottom-nav{position:fixed;z-index:10;bottom:env(safe-area-inset-bottom);left:50%;transform:translateX(-50%);width:min(100%,520px);padding:9px 10px calc(9px + env(safe-area-inset-bottom));display:flex;justify-content:space-around;background:#0b1428ed;border:1px solid #ffffff17;border-bottom:0;border-radius:20px 20px 0 0;backdrop-filter:blur(20px)}
.nav-item{min-width:53px;border:0;background:none;color:#8193b6;display:flex;flex-direction:column;align-items:center;gap:4px;cursor:pointer}.nav-item span{font-size:19px}.nav-item small{font-size:8px;font-weight:700}.nav-item.active{color:var(--gold)}.nav-main span{width:39px;height:39px;border-radius:14px;background:linear-gradient(145deg,#ffe89a,#f5ae37);display:grid;place-items:center;color:#55340c;box-shadow:0 4px 17px #ffca5840}.nav-main small{color:var(--gold)}
footer{text-align:center;color:#64799f;font-size:8px;letter-spacing:2px;margin-top:28px}footer span{color:var(--gold)}
@media(min-width:500px){.app-shell{padding-left:22px;padding-right:22px}.arena{height:365px}}
'''

js = r'''const tg = window.Telegram?.WebApp;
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
'''

Path("templates/index.html").write_text(html, encoding="utf-8")
Path("static/style.css").write_text(css, encoding="utf-8")
Path("static/app.js").write_text(js, encoding="utf-8")
print("STARCLICK PREMIUM PATCH APPLIED")
