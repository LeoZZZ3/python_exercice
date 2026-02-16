<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>💘 Paolo & Tania</title>

<style>
/* =========================
Cute / Pastel Theme
========================= */

:root{
/* Background image placeholder (change this file) */
--bg: url("back.jpeg");

--text: #ffffff;
--muted: rgba(255,255,255,0.85);

/* Pastel accents */
--pink: #ff7ac3;
--pink2:#ffd1ea;
--lav: #bfa8ff;
--mint: #8ff0d7;

/* Glass cards */
--glass: rgba(255, 255, 255, 0.13);
--glass2: rgba(255, 255, 255, 0.20);
--border: rgba(255, 255, 255, 0.25);
--shadow: rgba(0,0,0,0.25);
}

*{box-sizing:border-box;margin:0;padding:0}
body{
font-family: ui-sans-serif, system-ui, -apple-system, Segoe UI, Roboto, Arial;
color: var(--text);
min-height:100vh;
background-image: var(--bg);
background-size: cover;
background-position: center;
background-attachment: fixed;
overflow-x:hidden;
}

/* pastel overlay for readability */
.bg-overlay{
position:fixed; inset:0;
background:
radial-gradient(circle at 20% 20%, rgba(255,122,195,0.35), transparent 45%),
radial-gradient(circle at 80% 30%, rgba(191,168,255,0.30), transparent 45%),
radial-gradient(circle at 35% 85%, rgba(143,240,215,0.25), transparent 45%),
linear-gradient(180deg, rgba(0,0,0,0.35), rgba(0,0,0,0.60));
z-index:0;
}

.hidden{display:none!important;}

/* Top-left navbar (shows after YES) */
header.topbar{
position:fixed;
top:16px; left:16px;
z-index:3;
}

.nav{
display:inline-flex;
gap:8px;
padding:10px;
background: var(--glass);
border: 1px solid var(--border);
border-radius: 16px;
backdrop-filter: blur(10px);
box-shadow: 0 16px 40px var(--shadow);
}

.nav a{
text-decoration:none;
color: var(--text);
font-weight: 800;
font-size: 14px;
padding: 8px 10px;
border-radius: 12px;
transition: transform .12s ease, background .12s ease;
white-space:nowrap;
}
.nav a:hover{
transform: translateY(-1px);
background: rgba(255,255,255,0.14);
}
.nav a.active{
background: rgba(255,255,255,0.22);
border: 1px solid rgba(255,255,255,0.22);
}

/* Layout */
.container{
position:relative;
z-index:2;
min-height:100vh;
display:grid;
place-items:center;
padding: 90px 18px 30px;
}

.card{
width: min(980px, 92vw);
background: var(--glass);
border: 1px solid var(--border);
border-radius: 26px;
padding: 28px;
backdrop-filter: blur(12px);
box-shadow: 0 22px 70px var(--shadow);
}

/* Home */
.hero h1{
font-size: clamp(30px, 5vw, 56px);
line-height: 1.05;
letter-spacing: -0.6px;
text-shadow: 0 10px 40px rgba(0,0,0,0.30);
}
.subtitle{
margin-top: 10px;
color: var(--muted);
font-size: 16px;
}

.btn-row{
margin-top: 18px;
display:flex;
gap: 12px;
flex-wrap:wrap;
align-items:center;
}

.btn{
border: 0;
cursor:pointer;
border-radius: 16px;
padding: 12px 18px;
font-weight: 900;
letter-spacing: 0.4px;
font-size: 16px;
transition: transform .12s ease, filter .12s ease;
user-select:none;
}
.btn:active{ transform: scale(0.98); }

.btn.primary{
background: linear-gradient(135deg, var(--pink), var(--lav));
color: #150312;
filter: drop-shadow(0 12px 28px rgba(255,122,195,0.35));
}
.btn.secondary{
background: rgba(255,255,255,0.18);
color: var(--text);
border: 1px solid rgba(255,255,255,0.25);
}

.tiny{
margin-top: 10px;
font-size: 12px;
color: rgba(255,255,255,0.80);
}

/* Pages */
.page h2{
font-size: 34px;
margin-bottom: 10px;
letter-spacing: -0.3px;
}
.page p{
color: var(--muted);
font-size: 16px;
margin-bottom: 14px;
}

.photo-grid{
display:grid;
grid-template-columns: repeat(7, minmax(0, 1fr));
gap: 10px;
}

.photo{
aspect-ratio: 1 / 1;
border-radius: 16px;
border: 1px solid rgba(255,255,255,0.20);
background-size: cover;
background-position: center;
background-color: rgba(255,255,255,0.06);
box-shadow: 0 10px 25px rgba(0,0,0,0.18);
overflow:hidden;
position:relative;
cursor: pointer; /* NEW: makes it clear it's clickable */
}

.photo::after{
content:"";
position:absolute; inset:0;
background: linear-gradient(180deg, transparent, rgba(0,0,0,0.15));
opacity: 0.9;
}

.section-title{
display:flex;
align-items:center;
gap:10px;
margin-bottom: 10px;
}
.pill{
font-size: 12px;
font-weight: 800;
padding: 6px 10px;
border-radius: 999px;
background: rgba(255,255,255,0.14);
border: 1px solid rgba(255,255,255,0.18);
}

/* Love letter */
.letter{
background: rgba(255,255,255,0.10);
border: 1px solid rgba(255,255,255,0.18);
border-radius: 18px;
padding: 18px;
line-height: 1.7;
color: rgba(255,255,255,0.92);
}
.sign{
margin-top: 10px;
font-weight: 900;
}

/* Floating hearts */
.hearts{
position:fixed; inset:0;
pointer-events:none;
z-index:1;
}
.heart{
position:absolute;
opacity:0.9;
animation: floatUp linear forwards;
filter: drop-shadow(0 10px 16px rgba(0,0,0,0.25));
}
@keyframes floatUp{
from { transform: translateY(0) scale(1); }
to { transform: translateY(-120vh) scale(1.35); opacity:0; }
}

/* Responsive */
@media (max-width: 900px){
.photo-grid{ grid-template-columns: repeat(4, minmax(0, 1fr)); }
}
@media (max-width: 520px){
.photo-grid{ grid-template-columns: repeat(3, minmax(0, 1fr)); }
.nav{ gap:6px; padding:8px; }
.nav a{ font-size:13px; padding:7px 8px; }
}

/* =========================
NEW 1) Big Valentine Title
========================= */
.big-love-title{
text-align:center;
font-weight: 1000;
font-size: clamp(26px, 4vw, 48px);
margin-bottom: 16px;
letter-spacing: -0.6px;
padding: 14px 16px;
border-radius: 18px;
background: rgba(255,255,255,0.14);
border: 1px solid rgba(255,255,255,0.18);
box-shadow: 0 18px 60px rgba(0,0,0,0.18);
}

/* =========================
NEW 2) Lightbox (zoom photo)
========================= */
.lightbox{
position: fixed;
inset: 0;
display: none;
align-items: center;
justify-content: center;
padding: 18px;
background: rgba(0,0,0,0.78);
z-index: 999;
}
.lightbox.open{ display: flex; }

.lightbox-close{
position: absolute;
top: 18px;
right: 18px;
width: 44px;
height: 44px;
border-radius: 14px;
border: 1px solid rgba(255,255,255,0.25);
background: rgba(255,255,255,0.14);
color: white;
font-weight: 900;
cursor: pointer;
backdrop-filter: blur(10px);
}

.lightbox-content{
width: min(1100px, 96vw);
max-height: 86vh;
border-radius: 18px;
overflow: hidden;
border: 1px solid rgba(255,255,255,0.20);
box-shadow: 0 26px 90px rgba(0,0,0,0.35);
background: rgba(255,255,255,0.06);
}
.lightbox-content img{
width: 100%;
height: 100%;
max-height: 86vh;
object-fit: contain;
display: block;
}
</style>
</head>

<body>
<div class="bg-overlay"></div>

<!-- Navbar (shows after YES) -->
<header class="topbar hidden" id="topbar">
<nav class="nav">
<a href="#chine" class="nav-link" data-page="chine">Chine</a>
<a href="#park" class="nav-link" data-page="park">Park</a>
<a href="#paris" class="nav-link" data-page="paris">Paris</a>
<a href="#lettre" class="nav-link" data-page="lettre">Lettre d’amour</a>
</nav>
</header>

<!-- HOME -->
<main class="container" id="home">
<section class="card hero">
<h1>Tania… veux-tu être ma Valentine ? 💖</h1>
<p class="subtitle">— j'ai un beau cadeau pour toi mon amour✨</p>

<div class="btn-row">
<button class="btn primary" id="yesBtn1">OUI</button>
<button class="btn secondary" id="yesBtn2">NON</button>
</div>

<p class="tiny">PS : choisir “OUI” est fortement recommandé 😄</p>
</section>
</main>

<!-- PAGES -->
<main class="container hidden" id="pages">

<!-- CHINE -->
<section class="card page hidden" id="page-chine">
<div class="big-love-title">Joyeuse Saint-Valentin mon amour 💖</div>

<div class="section-title">
<h2>Chine 🇨🇳</h2>
<span class="pill">7 photos</span>
</div>
<p>le début de notre histoire</p>
<div class="photo-grid">
<div class="photo" style="background-image:url('China1.jpeg')"></div>
<div class="photo" style="background-image:url('China2.jpeg')"></div>
<div class="photo" style="background-image:url('China3.jpeg')"></div>
<div class="photo" style="background-image:url('China4.jpeg')"></div>
<div class="photo" style="background-image:url('China5.jpeg')"></div>
<div class="photo" style="background-image:url('China6.jpeg')"></div>
<div class="photo" style="background-image:url('China7.jpeg')"></div>
</div>
</section>

<!-- PARK -->
<section class="card page hidden" id="page-park">
<div class="big-love-title">Joyeuse Saint-Valentin mon amour 💖</div>

<div class="section-title">
<h2>Park 🌿</h2>
<span class="pill">7 photos</span>
</div>
<p>Nos moments d'amour dans les parks d'attraction</p>
<div class="photo-grid">
<div class="photo" style="background-image:url('Park1.jpeg')"></div>
<div class="photo" style="background-image:url('Park2.jpeg')"></div>
<div class="photo" style="background-image:url('Park3.jpeg')"></div>
<div class="photo" style="background-image:url('Park4.jpeg')"></div>
<div class="photo" style="background-image:url('Park5.jpeg')"></div>
<div class="photo" style="background-image:url('Park6.jpeg')"></div>
<div class="photo" style="background-image:url('Park7.jpeg')"></div>
</div>
</section>

<!-- PARIS -->
<section class="card page hidden" id="page-paris">
<div class="big-love-title">Joyeuse Saint-Valentin mon amour 💖</div>

<div class="section-title">
<h2>Paris 🗼</h2>
<span class="pill">7 photos</span>
</div>
<p>Paris = toi + moi + des souvenirs et de l'amour</p>
<div class="photo-grid">
<div class="photo" style="background-image:url('Paris1.jpeg')"></div>
<div class="photo" style="background-image:url('Paris2.jpeg')"></div>
<div class="photo" style="background-image:url('Paris3.jpeg')"></div>
<div class="photo" style="background-image:url('Paris4.jpeg')"></div>
<div class="photo" style="background-image:url('Paris5.jpeg')"></div>
<div class="photo" style="background-image:url('Paris6.jpeg')"></div>
<div class="photo" style="background-image:url('Paris7.jpeg')"></div>
</div>
</section>

<!-- LOVE LETTER -->
<section class="card page hidden" id="page-lettre">
<div class="section-title">
<h2>Lettre d’amour 💌</h2>
</div>

<div class="letter">
<p>Mon amour,</p>
<p>
1 ans et quelques de pure amour, à aimer chaque instant de vie à deux. Je suis plus que
heureux de pouvoir passer cette saint-valentin à tes côtés, en éspèrant que ce soit le
premier d'une longue série.
</p>
<p>
Je sais que beaucoup de moments dure nous attendent, mais je sais surtout
que l'amour nous attend et de l'amour je n'en ai que pour toi.
Je serai toujours la pour te faire sourire
et pour te rappeler à quel point tu es une femme incroyable.
Je t'aime tant mon amour.
</p>
<p>
Joyeuse Saint-Valentin, My Wife. 💖
</p>
<p class="sign">— Ton Valentin</p>
</div>
</section>

</main>

<div class="hearts" id="hearts" aria-hidden="true"></div>

<!-- NEW: Lightbox modal -->
<div class="lightbox" id="lightbox" aria-hidden="true">
<button class="lightbox-close" id="lightboxClose" aria-label="Fermer">✕</button>
<div class="lightbox-content">
<img id="lightboxImg" alt="Photo en grand" src="">
</div>
</div>

<script>
// =========================
// Single-file JS
// =========================

const home = document.getElementById("home");
const pages = document.getElementById("pages");
const topbar = document.getElementById("topbar");
const yesBtn1 = document.getElementById("yesBtn1");
const yesBtn2 = document.getElementById("yesBtn2");

const navLinks = document.querySelectorAll(".nav-link");
const pageIds = ["chine", "park", "paris", "lettre"];

// Fun button: makes YES #2 dodge your mouse a bit (cute effect)
const moveBtn = () => {
const btn = yesBtn2;
const dx = (Math.random() * 160) - 80; // -80..80
const dy = (Math.random() * 90) - 45; // -45..45
btn.style.transform = `translate(${dx}px, ${dy}px)`;
};

// On hover/mousemove: make it move slightly
yesBtn2.addEventListener("mouseenter", moveBtn);
yesBtn2.addEventListener("mousemove", (e) => {
// small random "wiggle" instead of huge jumps
if (Math.random() < 0.25) moveBtn();
});

function showApp() {
home.classList.add("hidden");
pages.classList.remove("hidden");
topbar.classList.remove("hidden");

// reset YES #2 position (so it doesn't stay shifted)
yesBtn2.style.transform = "translate(0,0)";

if (!location.hash) location.hash = "#chine";
renderPageFromHash();
}

function renderPageFromHash() {
const hash = (location.hash || "#chine").replace("#", "");
const target = pageIds.includes(hash) ? hash : "chine";

// Hide all pages
pageIds.forEach(id => {
document.getElementById(`page-${id}`).classList.add("hidden");
});

// Show the target page
document.getElementById(`page-${target}`).classList.remove("hidden");

// Highlight active nav link
navLinks.forEach(a => {
a.classList.toggle("active", a.dataset.page === target);
});
}

yesBtn1.addEventListener("click", showApp);
yesBtn2.addEventListener("click", showApp);
window.addEventListener("hashchange", renderPageFromHash);

// Floating hearts only after YES
const hearts = document.getElementById("hearts");
function spawnHeart() {
// Only when pages are visible
if (pages.classList.contains("hidden")) return;

const h = document.createElement("div");
h.className = "heart";
h.textContent = Math.random() > 0.5 ? "💖" : "💘";

const left = Math.random() * 100;
h.style.left = `${left}vw`;
h.style.bottom = `-24px`;

const size = 14 + Math.random() * 18;
h.style.fontSize = `${size}px`;

const dur = 4 + Math.random() * 4;
h.style.animationDuration = `${dur}s`;

hearts.appendChild(h);
setTimeout(() => h.remove(), 9000);
}
setInterval(spawnHeart, 320);

// =========================
// NEW: Lightbox (click photo => fullscreen)
// =========================
const lightbox = document.getElementById("lightbox");
const lightboxImg = document.getElementById("lightboxImg");
const lightboxClose = document.getElementById("lightboxClose");

function extractUrlFromBackground(bg) {
// bg like: url("China1.jpeg")
const match = bg.match(/url\(["']?(.*?)["']?\)/i);
return match ? match[1] : null;
}

function openLightbox(photoDiv) {
const bg = getComputedStyle(photoDiv).backgroundImage;
const url = extractUrlFromBackground(bg);
if (!url) return;

lightboxImg.src = url;
lightbox.classList.add("open");
lightbox.setAttribute("aria-hidden", "false");
document.body.style.overflow = "hidden";
}

function closeLightbox() {
lightbox.classList.remove("open");
lightbox.setAttribute("aria-hidden", "true");
lightboxImg.src = "";
document.body.style.overflow = "";
}

document.querySelectorAll(".photo").forEach(p => {
p.addEventListener("click", () => openLightbox(p));
});

lightboxClose.addEventListener("click", closeLightbox);

// click outside the image closes
lightbox.addEventListener("click", (e) => {
if (e.target === lightbox) closeLightbox();
});

// Esc closes
window.addEventListener("keydown", (e) => {
if (e.key === "Escape" && lightbox.classList.contains("open")) {
closeLightbox();
}
});
</script>
</body>
</html>

