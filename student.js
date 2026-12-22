// बच्चों वाली साइट: Login → कक्षा → (11–12 में संकाय) → विषय → चैप्टर → वीडियो
import { SCHOOL_NAME, TAGLINE, CLASSES, STREAMS, hasStreams, subjectGroups, subjectById, subjLabel, DEMO } from "./config.js";
import * as S from "./store.js";
import { ask } from "./dialog.js";

const app = document.getElementById("app");
let me = null;
const cache = {};
let wmTimer = null;

const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const streamOf = (id) => STREAMS.find((s) => s.id === id);
document.body.classList.add("stu");

// ---------- रंग (हर विषय का अपना) ----------
const PAL = [["#6366f1","#8b5cf6"],["#10b981","#34d399"],["#f97316","#fb923c"],["#ec4899","#f472b6"],["#0ea5e9","#38bdf8"],
  ["#eab308","#f59e0b"],["#ef4444","#f87171"],["#14b8a6","#2dd4bf"],["#a855f7","#c084fc"],["#3b82f6","#60a5fa"]];
const FIX = { maths: 0, science: 1, social: 2, english: 4, hindi: 6, sanskrit: 5, physics: 9, chemistry: 1, biology: 7, history: 2, geography: 7, polsci: 8, economics: 5 };
function colorOf(id) {
  let i = FIX[id];
  if (i === undefined) { i = 0; for (const ch of String(id)) i = (i * 31 + ch.charCodeAt(0)) % PAL.length; }
  return PAL[i];
}
const cvars = (id) => { const [a, b] = colorOf(id); return `--c1:${a};--c2:${b}`; };

// ---------- पढ़ाई की प्रगति (इसी फ़ोन/कंप्यूटर में सहेजी जाती है) ----------
const pkey = () => (me ? `dc-prog:${me.class}:${String(me.name).trim().toLowerCase()}` : "dc-prog");
function loadProg() { try { return JSON.parse(localStorage.getItem(pkey())) || { p: {}, t: {} }; } catch { return { p: {}, t: {} }; } }
function saveProg(o) { try { localStorage.setItem(pkey(), JSON.stringify(o)); } catch {} }
const pctOf = (id) => Math.min(100, Math.max(0, Math.round(loadProg().p[id] || 0)));

// गोल प्रगति: 0–99% पर % लिखा, 100% पर हरा ✓
function ring(pct, size = 46, stroke = 5) {
  const r = (size - stroke) / 2, c = 2 * Math.PI * r, done = pct >= 100;
  const off = c * (1 - Math.min(pct, 100) / 100);
  return `<span class="ring${done ? " done" : ""}" style="width:${size}px;height:${size}px;font-size:${Math.round(size / 3.6)}px">
    <svg width="${size}" height="${size}"><circle class="bg" cx="${size / 2}" cy="${size / 2}" r="${r}" stroke-width="${stroke}"/>
    <circle class="fg" cx="${size / 2}" cy="${size / 2}" r="${r}" stroke-width="${stroke}" stroke-dasharray="${c.toFixed(1)}" stroke-dashoffset="${off.toFixed(1)}"/></svg>
    <span class="rt">${done ? "✓" : pct + "%"}</span></span>`;
}
function pdfLabel(c, p) { return !c.video || p >= 100 ? "📄 PDF डाउनलोड करें" : `🔒 PDF · पूरी क्लास देखने पर खुलेगा · ${p}%`; }

// ---------- PDF (प्रिंट) का रंगीन रूप: बैनर + रंगीन सेक्शन + फ़ोटो ----------
const PD_COL = [["#eef2ff", "#6366f1"], ["#ecfeff", "#06b6d4"], ["#fff7e0", "#f59e0b"], ["#fdf2f8", "#ec4899"], ["#ecfdf5", "#16a34a"], ["#f5f3ff", "#8b5cf6"]];
function buildPdfDoc(c, cls, subName) {
  const paras = String(c.notes || "").split(/\n\s*\n/).filter((p) => p.trim());
  const pics = (c.pics || []).slice(0, 4), n = paras.length, at = new Set(pics.map((_, j) => Math.max(0, Math.round(((j + 1) * n) / (pics.length + 1)) - 1)));
  let pj = 0, body = "";
  paras.forEach((p, i) => {
    const lines = p.split("\n"), head = lines.shift().replace(/:\s*$/, ""), [bg, ac] = PD_COL[i % PD_COL.length];
    if (head.startsWith("##")) { body += `<section class="pd-year" style="${i ? "page-break-before:always;break-before:page;" : ""}margin:18px 0;padding:22px 16px;border-radius:16px;background:linear-gradient(135deg,#f59e0b,#ef4444);color:#fff;text-align:center"><div style="font-size:44px;font-weight:900;letter-spacing:1px">${esc(head.slice(2).trim())}</div><div style="font-size:16px;margin-top:4px">${esc(lines.join(" ").trim())}</div></section>`; return; }
    const ls = lines.filter((l) => l.trim()); let li = "", k = 0;
    while (k < ls.length) {
      if (ls[k].includes(" | ")) { let rows = ""; let first = true; while (k < ls.length && ls[k].includes(" | ")) { rows += "<tr>" + ls[k].split(" | ").map((x) => `<${first ? "th" : "td"} style="border:1px solid #c7d2fe;padding:4px 8px;text-align:left">${esc(x.trim())}</${first ? "th" : "td"}>`).join("") + "</tr>"; first = false; k++; } li += `<table style="border-collapse:collapse;width:100%;margin:6px 0;font-size:.95em">${rows}</table>`; }
      else { li += `<li>${esc(ls[k].replace(/^\s*[•·\-]\s*/, ""))}</li>`; k++; }
    }
    body += `<section class="pd-sec" style="--bg:${bg};--ac:${ac}"><h4>${esc(head)}</h4><ul>${li}</ul></section>`;
    if (at.has(i) && pics[pj]) { const q = pics[pj++]; body += `<figure class="pd-fig"><img src="${esc(q.u)}" alt=""><figcaption>${esc(q.c || "")}</figcaption></figure>`; }
  });
  const d = document.createElement("div"); d.className = "pdfdoc";
  d.innerHTML = `<div class="pd-banner"><img src="school-logo.jpg" alt=""><div><div class="pd-uhs">UHS DHAMUCHAK</div><div class="pd-sub">Smart Classroom · Class 9–12 · Free for All</div><div class="pd-loc">Rajauli, Nawada (Bihar)</div></div></div>
    <div class="pd-title"><span class="pd-chip">Class ${esc(cls)} · ${esc(subName)}</span><h1>${esc(c.title)}</h1>${c.title_en ? `<div class="pd-en">${esc(c.title_en)}</div>` : ""}<div class="pd-ch">Chapter ${esc(c.number)}</div></div>
    ${body}<div class="pd-foot">UHS DHAMUCHAK · dhamuchakonline.github.io · Created by Ankush Sir</div>`;
  return d;
}
function water(pct) {
  const p = Math.max(0, Math.min(100, Math.round(pct))), done = p >= 100;
  return `<span class="wat${done ? " done" : ""}" aria-label="${p}%"><i style="height:${p}%"></i><b>${done ? "✓" : p + "%"}</b></span>`;
}
const avg = (arr) => (arr.length ? Math.round(arr.reduce((a, c) => a + pctOf(c.id), 0) / arr.length) : 0);

const TICK = ["🎓 कक्षा 9–12 · सभी विषयों की वीडियो क्लास", "📚 Bihar Board के अनुसार पढ़ाई", "🏫 UHS धामुचक · निःशुल्क", "🔥 नए वीडियो रोज़ जुड़ रहे हैं"];
const ticker = () => { const t = TICK.map((x) => `<span>${x}</span>`).join(""); return `<div class="ticker" aria-hidden="true"><div class="tk-in">${t}${t}</div></div>`; };


// ---------- डार्क मोड ----------
const isDark = () => { try { return localStorage.getItem("dc-theme") !== "light"; } catch { return true; } };
document.body.classList.toggle("dark", isDark());
function toggleTheme() {
  const d = !document.body.classList.contains("dark");
  document.body.classList.toggle("dark", d);
  try { localStorage.setItem("dc-theme", d ? "dark" : "light"); } catch {}
  const b = document.getElementById("themebtn"); if (b) b.textContent = d ? "☀️ Light Mode" : "🌙 Dark Mode";
}

// ---------- त्योहार थीम (तारीख़ के हिसाब से अपने-आप) ----------
const FESTS = [
  ["01-01", "01-02", "newyear", "🎉", "नया साल मुबारक! इस साल और आगे बढ़ना है"],
  ["01-24", "01-27", "tiranga", "🇮🇳", "गणतंत्र दिवस की शुभकामनाएँ! जय हिंद"],
  ["2027-02-10", "2027-02-12", "saraswati", "🪷", "सरस्वती पूजा की शुभकामनाएँ! माँ सरस्वती का आशीर्वाद बना रहे"],
  ["2027-03-20", "2027-03-23", "holi", "🎨", "होली की रंग-भरी शुभकामनाएँ! रंग खेलो, पढ़ाई भी करो"],
  ["08-13", "08-16", "tiranga", "🇮🇳", "स्वतंत्रता दिवस की शुभकामनाएँ! जय हिंद"],
  ["09-05", "09-05", "teacher", "🍎", "शिक्षक दिवस की शुभकामनाएँ! अपने गुरुजनों को धन्यवाद कहो"],
  ["10-02", "10-02", "gandhi", "🕊️", "गांधी जयंती — सत्य और अहिंसा का दिन"],
  ["2027-10-26", "2027-10-31", "diwali", "🪔", "शुभ दीपावली! ज्ञान का दीया हमेशा जलता रहे"],
  ["2027-11-02", "2027-11-05", "chhath", "🌅", "छठ पूजा की हार्दिक शुभकामनाएँ! जय छठी मइया"],
  ["11-14", "11-14", "children", "🎈", "बाल दिवस की ढेरों शुभकामनाएँ!"],
];
function festToday(d = new Date()) {
  const ymd = d.toISOString ? new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 10) : "";
  const md = ymd.slice(5);
  for (const [a, b, cls, ic, txt] of FESTS) {
    const x = a.length === 5 ? md : ymd;
    if (x >= a && x <= b) return { cls, ic, txt };
  }
  return null;
}
const FEST = festToday();
if (FEST) document.body.classList.add("fest-" + FEST.cls);
function festRain() {
  if (!FEST || document.getElementById("fxrain")) return;
  const em = { diwali: ["🪔", "✨", "🎆"], holi: ["🟣", "🟡", "🟢", "🔴", "🔵"], tiranga: ["🟧", "⚪", "🟩"], chhath: ["🌅", "🪔", "🌾"],
    saraswati: ["🪷", "📚", "🌼"], newyear: ["🎉", "✨", "🎊"], children: ["🎈", "⭐", "🎈"], teacher: ["🍎", "📚", "⭐"], gandhi: ["🕊️", "🤍"] }[FEST.cls] || ["✨"];
  const box = document.createElement("div"); box.id = "fxrain"; box.setAttribute("aria-hidden", "true");
  for (let i = 0; i < 22; i++) {
    const sp = document.createElement("span"); sp.textContent = em[i % em.length];
    sp.style.left = Math.random() * 100 + "%"; sp.style.animationDelay = (Math.random() * 2.5).toFixed(2) + "s";
    sp.style.animationDuration = (3 + Math.random() * 2.5).toFixed(2) + "s"; sp.style.fontSize = (14 + Math.random() * 16) + "px";
    box.appendChild(sp);
  }
  document.body.appendChild(box); setTimeout(() => box.remove(), 8000);
}

// ---------- आज का विचार / आज का सवाल (रोज़ बदलेगा) ----------
const DAILY = [
  "रोज़ थोड़ा-थोड़ा पढ़ना, एक दिन बहुत पढ़ने से अच्छा है।",
  { q: "भारत का राष्ट्रीय पशु कौन है?", a: "बाघ 🐅" },
  "गलती करना बुरा नहीं, उससे न सीखना बुरा है।",
  { q: "बिहार की राजधानी कौन सी है?", a: "पटना" },
  "सपने वो नहीं जो सोते में आएँ, सपने वो हैं जो सोने न दें। मेहनत करो!",
  { q: "पृथ्वी सूर्य का एक चक्कर कितने दिन में लगाती है?", a: "लगभग 365 दिन" },
  "जो सवाल समझ न आए, उसे पूछने में शर्म मत करो।",
  { q: "पानी का रासायनिक सूत्र क्या है?", a: "H₂O" },
  "किताब सबसे अच्छी दोस्त है — कभी धोखा नहीं देती।",
  { q: "नालंदा विश्वविद्यालय किस राज्य में है?", a: "बिहार" },
  "आज की मेहनत, कल की कामयाबी।",
  { q: "प्रकाश की गति लगभग कितनी है?", a: "3 लाख किलोमीटर प्रति सेकंड" },
  "मोबाइल को पढ़ाई का साथी बनाओ, समय बर्बाद करने का नहीं।",
  { q: "हमारे शरीर की सबसे बड़ी हड्डी कौन सी है?", a: "फीमर (जांघ की हड्डी)" },
  "छोटे-छोटे कदम भी मंज़िल तक पहुँचाते हैं।",
  { q: "भारत का राष्ट्रीय गान किसने लिखा?", a: "रवीन्द्रनाथ टैगोर" },
  "पढ़ाई में सबसे बड़ा हथियार है — दोहराना (Revision)।",
  { q: "सौरमंडल का सबसे बड़ा ग्रह कौन सा है?", a: "बृहस्पति (Jupiter)" },
  "दूसरों से नहीं, कल वाले खुद से आगे निकलो।",
  { q: "1 किलोमीटर में कितने मीटर होते हैं?", a: "1000 मीटर" },
  "समय की कद्र करो, समय तुम्हारी कद्र करेगा।",
  { q: "पौधे भोजन किस क्रिया से बनाते हैं?", a: "प्रकाश-संश्लेषण (Photosynthesis)" },
  "हार मान लेना ही असली हार है।",
  { q: "भारत के पहले राष्ट्रपति कौन थे?", a: "डॉ. राजेन्द्र प्रसाद (बिहार से!)" },
  "अच्छी नींद और अच्छा खाना भी पढ़ाई का हिस्सा है।",
  { q: "गंगा नदी किस जगह से निकलती है?", a: "गंगोत्री (गोमुख)" },
  "जो आज सीखा, उसे किसी दोस्त को समझाओ — पक्का याद रहेगा।",
  { q: "एक वर्ग (square) की कितनी भुजाएँ होती हैं?", a: "4" },
  "बड़ा सोचो, छोटे से शुरू करो, अभी शुरू करो।",
  { q: "वायुमंडल में सबसे ज़्यादा कौन सी गैस है?", a: "नाइट्रोजन (लगभग 78%)" },
  "हर दिन कुछ नया सीखो — यही असली कमाई है।",
];
function dailyCard() {
  const d = new Date(), day = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);
  const x = DAILY[day % DAILY.length];
  if (typeof x === "string") return `<section class="daily"><div class="dy-h">💡 आज का विचार</div><p>${esc(x)}</p></section>`;
  return `<section class="daily q"><div class="dy-h">🧠 आज का सवाल</div><p>${esc(x.q)}</p>
    <button class="dy-btn" onclick="this.nextElementSibling.hidden=false;this.remove()">जवाब देखें 👀</button><div class="dy-a" hidden>✅ ${esc(x.a)}</div></section>`;
}

// ---------- पिछली बार कहाँ थे ----------
const lkey = () => (me ? `dc-last:${me.class}:${String(me.name).trim().toLowerCase()}` : "dc-last");
function saveLast(o) { try { localStorage.setItem(lkey(), JSON.stringify(o)); } catch {} }
function loadLast() { try { return JSON.parse(localStorage.getItem(lkey())); } catch { return null; } }
function continueCard(list) {
  const L = loadLast(); if (!L || !L.h) return "";
  const c = list.find((x) => x.id === L.id); if (!c) return "";
  const p = pctOf(c.id); if (p >= 100) return "";
  return `<a class="contcard" href="${esc(L.h)}" style="${cvars(c.subject)}"><div class="cc-ic">▶</div>
    <div class="cc-t"><small>पिछली बार यहाँ थे · ${esc(L.s || "")}</small><b>${esc(c.title)}</b><span>${p ? `${p}% हो गया — आगे देखो` : "जहाँ छोड़ा था वहीं से शुरू करो"}</span></div>${ring(p, 46, 5)}</a>`;
}

// ---------- खोज ----------
function searchBox() { return `<div class="srch"><span>🔍</span><input id="srch" type="search" placeholder="कोई भी चैप्टर खोजें…" autocomplete="off"><div class="srch-r" id="srchr"></div></div>`; }
function wireSearch(list, cls, stream) {
  const inp = document.getElementById("srch"), out = document.getElementById("srchr"); if (!inp) return;
  const ok = new Set(subjectGroups(cls, stream).flatMap((g) => g.items.map((x) => x.id)));
  const pool = list.filter((c) => ok.has(c.subject));
  const norm = (t) => String(t || "").toLowerCase();
  inp.oninput = () => {
    const q = norm(inp.value).trim();
    if (q.length < 2) { out.innerHTML = ""; return; }
    const hits = pool.filter((c) => { const sb = subjectById(cls, c.subject); return norm(c.title + " " + c.title_en + " " + (sb ? sb.name + " " + sb.en : "")).includes(q); }).slice(0, 12);
    out.innerHTML = hits.length ? hits.map((c) => { const sb = subjectById(cls, c.subject);
      return `<a href="#c${cls}-${stream}-${c.subject}-${encodeURIComponent(c.id)}" style="${cvars(c.subject)}"><i>${sb ? sb.icon : "📘"}</i><span><b>${esc(c.title)}</b><small>${esc(sb ? subjLabel(sb) : "")} · अध्याय ${esc(c.number)}</small></span></a>`; }).join("")
      : `<div class="srch-no">कुछ नहीं मिला 🤔 दूसरा शब्द लिखकर देखो</div>`;
  };
}

// ---------- विषय-कार्ड पर 3D झुकाव ----------
function tilt3d(el) {
  if (el.dataset.t3) return; el.dataset.t3 = 1;
  const sh = document.createElement("span"); sh.className = "shine"; el.appendChild(sh);
  el.addEventListener("pointermove", (e) => {
    const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
    el.style.transform = `perspective(700px) rotateX(${(0.5 - y) * 14}deg) rotateY(${(x - 0.5) * 16}deg) translateY(-4px) scale(1.03)`;
    el.style.setProperty("--mx", x * 100 + "%"); el.style.setProperty("--my", y * 100 + "%"); el.classList.add("t3on");
  });
  const off = () => { el.style.transform = ""; el.classList.remove("t3on"); };
  el.addEventListener("pointerleave", off); el.addEventListener("pointercancel", off); el.addEventListener("pointerup", () => setTimeout(off, 150));
}


// ---------- चैप्टर क्विज़ (quiz/c9.json … हर चैप्टर के 5 सवाल) ----------
const quizCache = {};
async function quizFor(cls, id) {
  try {
    if (!quizCache[cls]) quizCache[cls] = fetch(`quiz/c${cls}.json?v=` + Math.floor(Date.now() / 600000)).then((r) => (r.ok ? r.json() : {})).catch(() => ({}));
    const all = await quizCache[cls];
    return Array.isArray(all[id]) && all[id].length ? all[id] : null;
  } catch { return null; }
}
const qScore = (id) => { const q = loadProg().q || {}; return q[id]; };
function confetti() {
  const box = document.createElement("div"); box.className = "qconf"; box.setAttribute("aria-hidden", "true");
  const col = ["#f43f5e", "#f59e0b", "#22c55e", "#3b82f6", "#a855f7", "#14b8a6"];
  for (let i = 0; i < 60; i++) { const b = document.createElement("i"); b.style.left = Math.random() * 100 + "%"; b.style.background = col[i % col.length];
    b.style.animationDelay = (Math.random() * .6).toFixed(2) + "s"; b.style.animationDuration = (1.6 + Math.random() * 1.4).toFixed(2) + "s"; box.appendChild(b); }
  document.body.appendChild(box); setTimeout(() => box.remove(), 3500);
}
async function startQuiz({ cls, c, next, onNext }) {
  if (document.getElementById("quizov")) return;
  const ov = document.createElement("div"); ov.id = "quizov";
  ov.innerHTML = `<div class="qz"><div class="qz-load"><div class="qz-spin"></div><b>Quiz लोड हो रहा है…</b><small>${esc(c.title)}</small></div></div>`;
  document.body.appendChild(ov); document.body.classList.add("noscroll");
  const close = () => { ov.remove(); document.body.classList.remove("noscroll"); };
  const [qs] = await Promise.all([quizFor(cls, c.id), new Promise((r) => setTimeout(r, 1400))]);
  const box = ov.querySelector(".qz");
  if (!qs) { box.innerHTML = `<div class="qz-end"><div class="qz-big">📝</div><b>इस चैप्टर का Quiz जल्द आएगा</b><div class="qz-acts">${next ? `<button class="un-btn" id="qzNext">▶ Play Next Chapter</button>` : ""}<button class="qz-ghost" id="qzClose">Close</button></div></div>`;
    box.querySelector("#qzClose").onclick = close; const nb = box.querySelector("#qzNext"); if (nb) nb.onclick = () => { close(); onNext(); }; return; }
  const list = qs.slice(0, 5).map((q) => { const opts = q.slice(1, 5).map((t, i) => ({ t, ok: i === q[5] })); for (let i = opts.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [opts[i], opts[j]] = [opts[j], opts[i]]; } return { q: q[0], opts }; });
  let i = 0, score = 0;
  const show = () => {
    const Q = list[i];
    box.innerHTML = `<div class="qz-top"><span>📝 Chapter Quiz</span><button class="qz-x" aria-label="बंद करें">✕</button></div>
      <div class="qz-dots">${list.map((_, k) => `<i class="${k < i ? "done" : k === i ? "cur" : ""}"></i>`).join("")}</div>
      <div class="qz-n">Question ${i + 1} of ${list.length}</div><div class="qz-q">${esc(Q.q)}</div>
      <div class="qz-opts">${Q.opts.map((o, k) => `<button class="qz-o" data-k="${k}"><span>${"ABCD"[k]}</span>${esc(o.t)}</button>`).join("")}</div><div class="qz-fb"></div>`;
    box.querySelector(".qz-x").onclick = close;
    box.querySelectorAll(".qz-o").forEach((b) => (b.onclick = () => {
      const k = +b.dataset.k, ok = Q.opts[k].ok;
      box.querySelectorAll(".qz-o").forEach((x, n) => { x.disabled = true; if (Q.opts[n].ok) x.classList.add("right"); });
      if (!ok) b.classList.add("wrong"); else score++;
      const fb = box.querySelector(".qz-fb");
      fb.innerHTML = `<div class="${ok ? "yes" : "no"}">${ok ? ["🎉 Correct! शाबाश!", "✅ बिल्कुल सही!", "🌟 Great job!"][i % 3] : "❌ ग़लत — सही जवाब हरे रंग में है"}</div><button class="un-btn" id="qzGo">${i + 1 < list.length ? "Next Question →" : "See Result 🏆"}</button>`;
      box.querySelector("#qzGo").onclick = () => { i++; i < list.length ? show() : result(); };
    }));
  };
  const result = () => {
    const o = loadProg(); o.q = o.q || {}; o.q[c.id] = Math.max(o.q[c.id] || 0, score); saveProg(o);
    const n = list.length, stars = score >= n ? 3 : score >= Math.ceil(n * .6) ? 2 : score > 0 ? 1 : 0;
    const msg = score >= n ? "Perfect Score! आप तो स्टार हो! 🌟" : score >= Math.ceil(n * .6) ? "बहुत बढ़िया! ऐसे ही आगे बढ़ो 💪" : "कोई बात नहीं, वीडियो दोबारा देखो और फिर कोशिश करो 📖";
    box.innerHTML = `<div class="qz-end"><div class="qz-stars">${[0, 1, 2].map((k) => `<span class="${k < stars ? "on" : ""}" style="animation-delay:${k * .25}s">★</span>`).join("")}</div>
      <div class="qz-score"><b>${score}</b>/${n}</div><div class="qz-msg">${msg}</div>
      <div class="qz-acts">${next ? `<button class="un-btn" id="qzNext">▶ Play Next Chapter</button>` : ""}<button class="qz-ghost" id="qzRe">↻ Retry Quiz</button><button class="qz-ghost" id="qzClose">Close</button></div></div>`;
    if (stars >= 2) confetti();
    box.querySelector("#qzClose").onclick = () => { close(); route(); };
    box.querySelector("#qzRe").onclick = () => { i = 0; score = 0; list.forEach((Q) => Q.opts.sort(() => Math.random() - .5)); show(); };
    const nb = box.querySelector("#qzNext"); if (nb) nb.onclick = () => { close(); onNext(); };
  };
  show();
}


// ---------- English Test Series + Word Meaning (हर पेज पर प्रचार) ----------
const ENG_TEST = "https://enguhsdhamuchak.netlify.app";
const ENG_VOCAB = "https://vocabuhsdhamuchak.netlify.app";
const engPromo = () => `<section class="engpromo"><div class="ep-h">📘 English सीखें — बिल्कुल फ्री</div>
  <a class="ep-btn ep-t" href="${ENG_TEST}" target="_blank" rel="noopener"><span class="ep-i">📝</span><span class="ep-x"><b>English Test Series</b><small>कक्षा 9–12 · चैप्टर के टेस्ट, ग्रामर, पुराने बोर्ड प्रश्न</small></span><span class="ep-go">Click Here ›</span></a>
  <a class="ep-btn ep-v" href="${ENG_VOCAB}" target="_blank" rel="noopener"><span class="ep-i">📖</span><span class="ep-x"><b>English Word Meaning</b><small>Vocabulary — शब्दों के अर्थ आसान भाषा में</small></span><span class="ep-go">Click Here ›</span></a>
  <p class="ep-n">अगर ऊपर के बटन से न खुले, तो नीचे का लिंक कॉपी करके ब्राउज़र में पेस्ट करें:</p>
  <div class="ep-u"><span>Test Series:</span> <code>${ENG_TEST}</code></div>
  <div class="ep-u"><span>Word Meaning:</span> <code>${ENG_VOCAB}</code></div></section>`;

// ---------- वेबसाइट बनाने वाले का कार्ड ----------
const devCard = () => `<div class="devcard"><div class="dv-av">👨‍🏫</div><div class="dv-t">
  <small>Website Created &amp; Managed by:</small><b>Ankush Sir</b><span>English Teacher · UHS Dhamuchak</span>
  <em>✨ Designed with ❤️ for every student of Dhamuchak</em></div></div>`;

function deepLink(e) {
  const a = e.target.closest && e.target.closest("a.contcard, .srch-r a");
  if (!a) return;
  const h = a.getAttribute("href"), m = h.match(/^(#c\d+-[a-z]+-[a-z]+)-.+$/);
  if (!m) return;
  e.preventDefault();
  history.pushState(null, "", m[1]);
  location.hash = h;
}


// ---------- समय के हिसाब से स्वागत (सुबह / दोपहर / शाम / रात) ----------
function dayPart(d = new Date()) {
  const h = d.getHours();
  if (h >= 5 && h < 12) return { k: "morning", g: "सुप्रभात", ic: "☀️", m: "नई सुबह, नई पढ़ाई — चलो शुरू करें!" };
  if (h >= 12 && h < 17) return { k: "noon", g: "शुभ दोपहर", ic: "🌤️", m: "खाना खाकर थोड़ा आराम, फिर थोड़ी पढ़ाई 📚" };
  if (h >= 17 && h < 20) return { k: "evening", g: "शुभ संध्या", ic: "🌆", m: "शाम की पढ़ाई सबसे अच्छी याद रहती है ✨" };
  return { k: "night", g: "शुभ रात्रि", ic: "🌙", m: "थोड़ा पढ़कर समय पर सो जाना 😴" };
}
function applyDayPart() {
  const P = dayPart();
  ["morning", "noon", "evening", "night"].forEach((k) => document.body.classList.toggle("tod-" + k, k === P.k));
  return P;
}
applyDayPart();


// ---------- पंकज सर (प्रधानाध्यापक) की रोज़ नई प्रेरक बात ----------
const HM_LINES = [
  "विद्या सबसे बड़ा धन है। हर दिन थोड़ा सीखिए, कल आप खुद पर गर्व करेंगे। 🌟",
  "मेहनत का कोई शॉर्टकट नहीं होता। रोज़ एक चैप्टर, और सफलता पक्की। 💪",
  "गलतियों से डरो मत, उनसे सीखो — यही असली पढ़ाई है। 📘",
  "मोबाइल को खेल का नहीं, ज्ञान का साधन बनाइए। 📱✨",
  "आज का छोटा कदम, कल की बड़ी जीत बनेगा। 🚶‍♂️🏆",
  "जो रोज़ दोहराता है, वही परीक्षा में मुस्कुराता है। 😊",
  "माता-पिता के सपनों को अपनी मेहनत से सच कीजिए। 🙏",
  "समय की कद्र करो — बीता समय लौटकर नहीं आता। ⏳",
  "पढ़ाई बोझ नहीं, अपने भविष्य में निवेश है। 🌱",
  "जिस सवाल पर अटके हो, उसे पूछो — पूछना समझदारी है। 🙋",
  "धामुचक के बच्चे किसी से कम नहीं — खुद पर भरोसा रखो! 🇮🇳",
  "अच्छी आदतें बनाओ: समय पर उठो, समय पर पढ़ो, समय पर सोओ। ⏰",
  "किताब और मेहनत — ये दो दोस्त कभी धोखा नहीं देते। 📚",
  "हार मान लेना ही असली हार है, कोशिश जारी रखो। 🔥",
  "आज जो सीखा, उसे किसी दोस्त को समझाओ — दोनों की पढ़ाई पक्की। 🤝",
  "बड़े सपने देखो, पर शुरुआत आज के छोटे काम से करो। 🌄",
  "अनुशासन ही सफलता की पहली सीढ़ी है। 🪜",
  "हर दिन खुद से एक वादा: कल से थोड़ा बेहतर बनूँगा। 🌟",
  "ध्यान से पढ़ा एक घंटा, बिना ध्यान के पाँच घंटों से बेहतर है। 🎯",
  "शिक्षा वह दीपक है जो जीवन भर रास्ता दिखाता है। 🪔",
  "अपने गुरुजनों का सम्मान करो, ज्ञान अपने आप आएगा। 🙏",
  "स्वस्थ शरीर में ही स्वस्थ मन रहता है — खेलो भी, पढ़ो भी। ⚽📖",
  "कठिन चैप्टर से भागो मत, उसे दो बार पढ़ो — आसान लगेगा। 🔁",
  "परीक्षा से डरना नहीं, तैयारी से उसे जीतना है। 🏅",
  "सच्चाई और ईमानदारी — यही सबसे बड़ी डिग्री है। 🤍",
  "रोज़ थोड़ा-थोड़ा, बूँद-बूँद से सागर भरता है। 🌊",
  "आपकी मेहनत ही आपकी पहचान बनेगी। ✨",
  "पढ़ाई के साथ अच्छे इंसान बनना भी ज़रूरी है। 💛",
  "जो आज पढ़ेगा, वही कल आगे बढ़ेगा। 🚀",
  "स्कूल आपका परिवार है — हम सब आपके साथ हैं। 🏫",
  "मंज़िल दूर लगे तो मुड़कर देखो, कितना आगे आ चुके हो! 🌈",
];
function hmLine() {
  const d = new Date(), day = Math.floor((d - new Date(d.getFullYear(), 0, 0)) / 864e5);
  return HM_LINES[day % HM_LINES.length];
}


// ---------- Dark Mode के तारे (इंट्रो/वेलकम ख़त्म होने के बाद ही) ----------
function ensureStars() {
  if (document.getElementById("starsbg") || document.documentElement.classList.contains("intro-lock")) return;
  const sg = document.createElement("div"); sg.id = "starsbg"; sg.setAttribute("aria-hidden", "true");
  sg.innerHTML = '<i class="s1"></i><i class="s2"></i><i class="s3"></i>'; document.body.prepend(sg);
}
window.addEventListener("introdone", ensureStars);

// ---------- घड़ी: दिन, तारीख़, साल, समय ----------
function clockText() {
  const d = new Date();
  const day = d.toLocaleDateString("hi-IN", { weekday: "long" });
  const dt = d.toLocaleDateString("hi-IN", { day: "numeric", month: "long", year: "numeric" });
  const tm = d.toLocaleTimeString("en-IN", { hour: "numeric", minute: "2-digit", second: "2-digit", hour12: true }).toUpperCase();
  const P = dayPart(d);
  return `<span>📅 ${day}, ${dt}</span>`;
}
setInterval(() => { const c = document.getElementById("clockbar"); if (c) c.innerHTML = clockText(); if (new Date().getSeconds() === 0) applyDayPart(); }, 1000);

// ---------- Back बटन (फ़ोन का भी) ----------
// History ऐसे बनती है: #root → #home → #c10 → ... ; फ़ोन से Back दबाने पर एक-एक पन्ना पीछे जाएगा।
// होम पेज पर पहुँचकर Back दबाने पर साइट वहीं रहेगी, login पेज पर वापस नहीं जाएगी।
function setupHistory() {
  const target = location.hash && !["#root", "#home", "#login", ""].includes(location.hash) ? location.hash : null;
  history.replaceState(null, "", "#root");
  history.pushState(null, "", "#home");
  if (target) history.pushState(null, "", target);
}
function go(hash) { location.hash = hash; }
function back() { history.back(); }

// नाम के हर शब्द का पहला अक्षर अपने-आप बड़ा (English नाम के लिए)
function capName(v) { return String(v).replace(/\s+/g, " ").replace(/(^|\s)([a-z])/g, (m, a, b) => a + b.toUpperCase()); }
function header(showBack) {
  if (showBack) return DEMO ? `<div class="demo">डेमो मोड — Firebase जोड़ने पर असली साइट चालू होगी</div>` : "";
  return `<header class="top"><div class="top-in">
    <div class="brand"><div class="brand-row"><img class="logo blogo" src="school-logo.jpg" alt="शिक्षा विभाग, बिहार सरकार"><div class="school"><span class="sn">${esc(SCHOOL_NAME)}</span><small class="sd">🏫 धामुचक विद्यालय की ओर से · निःशुल्क ऑनलाइन कक्षा</small></div><img class="logo blogo blogo2" src="school-logo.jpg" alt="" aria-hidden="true"></div></div>
  </div>${ticker()}<div class="langsw" role="group" aria-label="Language"><span>🌐 भाषा / Language:</span><button type="button" data-l="hi">हिन्दी</button><button type="button" data-l="en">English</button></div></header>
  ${DEMO ? `<div class="demo">डेमो मोड — Firebase जोड़ने पर असली साइट चालू होगी</div>` : ""}`;
}
function actrow(showBack) {
  return `<div class="actrow"><span class="actl">${me ? `<a class="homebtn" href="#home" aria-label="Home Page">🏠 Home Page</a>` : ""}${showBack ? `<button class="back" id="backbtn" aria-label="पीछे">← पीछे</button>` : ""}</span>${me ? `<span class="actr"><button class="logoutbtn" id="logout" aria-label="Logout">Logout</button></span>` : ""}</div>`;
}

async function doLogout(skipAsk) {
  if (!skipAsk && !(await ask("Logout करें?", "हाँ", "नहीं"))) return;
  await S.logout();
  me = null;
  Object.keys(cache).forEach((k) => delete cache[k]);
  history.replaceState(null, "", "#login");
  loginView();
}

// विज़िटर गिनती — मुफ़्त Abacus counter (counterapi.dev v1 अगस्त 2026 में बंद हो गई थी, इसलिए गिनती रुकी थी)
// हर बार साइट खुलने/रिफ्रेश होने पर Total +1; "Online Now" = पिछले ~10 मिनट में खोलने वाले
const VC = "https://abacus.jasoncameron.dev", VNS = "uhsdhamuchak-online-class";
const vBucket = () => Math.floor(Date.now() / 300000); // 5 मिनट की खिड़की
const vCall = (op, key) => fetch(`${VC}/${op}/${VNS}/${key}`).then((r) => (r.ok ? r.json() : { value: 0 })).then((j) => +j.value || 0).catch(() => 0);
const VSTATE = { tot: vCall("hit", "total"), lastB: vBucket(), on: vCall("hit", "on" + vBucket()) };
setInterval(() => { const b = vBucket(); if (b !== VSTATE.lastB) { VSTATE.lastB = b; VSTATE.on = vCall("hit", "on" + b); } }, 60000);
function visitorStats() {
  const el = (id) => document.getElementById(id);
  const run = async () => {
    if (!el("visfoot")) { clearInterval(tm); return; }
    const b = vBucket();
    const [cur, prev, tot] = await Promise.all([VSTATE.on, vCall("get", "on" + (b - 1)), VSTATE.tot]);
    if (el("vOn")) el("vOn").textContent = Math.max(cur, prev, 1);
    if (el("vTot")) el("vTot").textContent = tot ? tot.toLocaleString("en-IN") : "–";
    VSTATE.on = vCall("get", "on" + b); VSTATE.tot = vCall("get", "total");
  };
  const tm = setInterval(run, 60000); run();
}

function render(html, showBack = true) {
  clearInterval(wmTimer);
  app.innerHTML = header(showBack) + `<main class="wrap">${actrow(showBack)}${html}</main>${showBack ? `<footer class="sitefoot">${engPromo()}${devCard()}<div class="copyr"><span>©</span> कॉपीराइट उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक <i>•</i> सर्वाधिकार सुरक्षित</div></footer>` : ""}`;
  const lo = document.getElementById("logout");
  if (lo) lo.onclick = () => doLogout();
  app.querySelectorAll("[data-logout]").forEach((b) => (b.onclick = () => doLogout()));
  const bb = document.getElementById("backbtn");
  if (bb) bb.onclick = back;
  ensureStars();
  if (!document.getElementById("themebtn")) {
    const tb = document.createElement("button"); tb.id = "themebtn"; tb.setAttribute("aria-label", "डार्क / लाइट मोड");
    tb.textContent = isDark() ? "☀️ Light Mode" : "🌙 Dark Mode"; tb.onclick = toggleTheme; document.body.appendChild(tb);
  }
  app.querySelectorAll(".tile").forEach(tilt3d);
  window.scrollTo(0, 0);
}

// ---------- स्कूल फोटो ----------
const schoolPic = (small) => `<figure class="schoolpic${small ? " sm" : ""}"><img src="school.jpg" alt="उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक" loading="lazy" decoding="async">
  <figcaption><b>उत्क्रमित उच्च माध्यमिक (+2) विद्यालय, धामुचक</b><span>अंचल रजौली · जिला नवादा · बिहार</span></figcaption></figure>`;

// ---------- Login ----------

const WC_MSG = ["⏳ आपका समय कीमती है — इसे बर्बाद न करें!", "📖 जितना जल्दी हो सके, अपनी पढ़ाई शुरू करें।", "🚀 आज का एक चैप्टर, कल की बड़ी जीत!", "🎯 हर बीतता सेकंड आपको सफलता के क़रीब ले जा सकता है।", "💡 अभी शुरू करें — नाम, कक्षा और UDISE कोड डालें।"];
let wcTimer = null;
function startWallClock() {
  clearInterval(wcTimer);
  let mi = 0;
  const tick = () => {
    const h = document.getElementById("wcH");
    if (!h) { clearInterval(wcTimer); return; }
    const d = new Date(), sec = d.getSeconds() + d.getMilliseconds() / 1000, mn = d.getMinutes() + sec / 60, hr = (d.getHours() % 12) + mn / 60;
    h.setAttribute("transform", `rotate(${hr * 30} 100 100)`);
    document.getElementById("wcM").setAttribute("transform", `rotate(${mn * 6} 100 100)`);
    document.getElementById("wcS").setAttribute("transform", `rotate(${sec * 6} 100 100)`);
    document.getElementById("wcDig").textContent = d.toLocaleTimeString("en-IN", { hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: true }).toUpperCase();
    document.getElementById("wcDate").textContent = d.toLocaleDateString("hi-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" });
  };
  const msg = () => { const m = document.getElementById("wcMsg"); if (!m) return; m.classList.remove("in"); void m.offsetWidth; m.textContent = WC_MSG[mi++ % WC_MSG.length]; m.classList.add("in"); };
  tick(); msg();
  wcTimer = setInterval(tick, 100);
  setInterval(() => { if (document.getElementById("wcMsg")) msg(); }, 4500);
}
function loginView(msg = "") {
  render(`<div class="login-wrap">
  <div class="lcol"><section class="hero hero-slides">
    <div class="slides" id="slides">
      <img src="slides/s1.jpg?v=1" alt="हर अध्याय की वीडियो क्लास" width="1280" height="720" class="on">
      <img src="slides/s2.jpg?v=1" alt="हर चैप्टर की PDF" width="1280" height="720">
      <img src="slides/s3.jpg?v=1" alt="अभ्यास प्रश्न और सार" width="1280" height="720">
      <img src="slides/s4.jpg?v=1" alt="हर चैप्टर का क्विज़" width="1280" height="720">
      <img src="slides/s5.jpg?v=1" alt="100% फ्री" width="1280" height="720">
      <img src="slides/s6.jpg?v=1" alt="हिन्दी / English" width="1280" height="720">
    </div>
  </section>
  <section class="wclock" aria-label="लाइव घड़ी"><div class="wc-face"><svg viewBox="0 0 200 200" id="wcSvg"><circle cx="100" cy="100" r="96" class="wc-rim"/><circle cx="100" cy="100" r="88" class="wc-bg"/>${Array.from({length:60},(_,i)=>{const a=i*6*Math.PI/180,l=i%5?4:9,r1=84,r2=r1-l;return `<line x1="${100+r1*Math.sin(a)}" y1="${100-r1*Math.cos(a)}" x2="${100+r2*Math.sin(a)}" y2="${100-r2*Math.cos(a)}" class="${i%5?"wc-t":"wc-T"}"/>`}).join("")}${Array.from({length:12},(_,i)=>{const n=i+1,a=n*30*Math.PI/180;return `<text x="${100+66*Math.sin(a)}" y="${100-66*Math.cos(a)+6}" class="wc-n" text-anchor="middle">${n}</text>`}).join("")}<line id="wcH" x1="100" y1="100" x2="100" y2="56" class="wc-h"/><line id="wcM" x1="100" y1="100" x2="100" y2="38" class="wc-m"/><line id="wcS" x1="100" y1="112" x2="100" y2="26" class="wc-s"/><circle cx="100" cy="100" r="5" class="wc-c"/></svg></div>
  <div class="wc-txt"><div class="wc-dig" id="wcDig">--:--:--</div><div class="wc-date" id="wcDate"></div><div class="wc-msg" id="wcMsg"></div></div></section></div>
  ${FEST ? `<div class="festban">${FEST.ic} ${esc(FEST.txt)} ${FEST.ic}</div>` : ""}
  <section class="card login">
    <h2>Hello Student 👋🏻</h2>
    <form id="f">
      <label>👤 Your Name<input name="sname" required autocomplete="name" autocapitalize="words" placeholder="Ex: Rahul Kumar" maxlength="50"></label>
      <div class="fld"><span class="fl">🎒 Click on your Class</span>
        <select name="cls" required class="clsel" tabindex="-1" aria-hidden="true"><option value="">चुनें</option>${CLASSES.map((c) => `<option value="${c}">कक्षा ${c}</option>`).join("")}</select>
        <div class="chips" id="chips" role="radiogroup" aria-label="कक्षा चुनें">${CLASSES.map((c, i) => `<button type="button" class="chip c${i % 4}" data-c="${c}" role="radio" aria-checked="false"><span class="ci">${["📘", "📗", "📙", "📕"][i % 4]}</span><b>${c}</b><small>Class</small></button>`).join("")}</div></div>
      <label>🏫 School UDISE Code<input name="code" inputmode="numeric" required autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="14"></label>
      <div class="err">${esc(msg)}</div>
      <button class="primary" type="submit">पढ़ाई शुरू करें →</button>
    </form>
    <div class="sir"><div class="av">👨‍🏫</div><p><b>पंकज सर</b> (प्रधानाध्यापक) · <small>आज का संदेश</small><br>${esc(hmLine())}</p></div>
    ${DEMO ? `<p class="hint">डेमो के लिए: कोई भी नाम, कोई भी कक्षा, UDISE कोड 10010203040<br><a href="teacher.html">→ टीचर पैनल का डेमो देखें</a></p>` : ""}
  </section></div>
  ${engPromo()}<p class="credit">🏫 प्रस्तुति: <b>उत्क्रमित उच्च माध्यमिक विद्यालय, धामुचक</b></p>${devCard()}
  <div class="visfoot" id="visfoot"><div class="vf-row"><span class="vf-i"><b id="vOn">–</b><small>Online Now</small></span><span class="vf-i"><b id="vTot">–</b><small>Total Visitors</small></span></div>
  <div class="vf-c">📧 Contact: <a href="mailto:uhsdhamuchak2000@gmail.com">uhsdhamuchak2000@gmail.com</a></div></div>`, false);
  startWallClock();
  visitorStats();
  const f = document.getElementById("f");
  // तस्वीरें बारी-बारी से बदलें
  const sl = document.querySelectorAll("#slides img"); let si = 0;
  const tm = setInterval(() => {
    if (!sl[0].isConnected) return clearInterval(tm);
    sl[si].classList.remove("on"); si = (si + 1) % sl.length; sl[si].classList.add("on");
  }, 3500);
  f.sname.addEventListener("input", () => {
    const el = f.sname, a = el.selectionStart, b = el.selectionEnd, nv = el.value.replace(/(^|\s)([a-z])/g, (m, x, y) => x + y.toUpperCase());
    if (nv !== el.value) { el.value = nv; try { el.setSelectionRange(a, b); } catch {} }
  });
  f.querySelectorAll(".chip").forEach((b) => b.onclick = () => {
    f.cls.value = b.dataset.c; f.cls.setCustomValidity("");
    f.querySelectorAll(".chip").forEach((x) => { const on = x === b; x.classList.toggle("on", on); x.setAttribute("aria-checked", on); });
    document.getElementById("chips").classList.remove("need");
  });
  f.cls.setCustomValidity("Click on your Class 👆");
  [[f.sname, "Write your Name 👆"], [f.code, "Write School UDISE Code 👆"]].forEach(([el, m]) => {
    el.addEventListener("invalid", () => el.setCustomValidity(el.value ? "" : m));
    el.addEventListener("input", () => el.setCustomValidity(""));
  });
  f.cls.addEventListener("invalid", () => { const c = document.getElementById("chips"); c.classList.add("need"); c.scrollIntoView({ block: "center", behavior: "smooth" }); });
  { // UDISE: नया अंक आधा सेकंड दिखे, फिर ● बन जाए (पासवर्ड जैसा)
    const c = f.code; let real = "", t = null; c.dataset.real = "";
    c.addEventListener("input", () => {
      const v = c.value;
      if (v.length > real.length) real += v.slice(real.length).replace(/[^0-9]/g, "");
      else real = real.slice(0, v.length);
      real = real.slice(0, 14); c.dataset.real = real;
      clearTimeout(t);
      c.value = "●".repeat(Math.max(0, real.length - 1)) + real.slice(-1);
      if (real.length && v.length > 0) t = setTimeout(() => { c.value = "●".repeat(real.length); }, 500);
      try { c.setSelectionRange(c.value.length, c.value.length); } catch {}
    });
  }
  f.onsubmit = async (e) => {
    e.preventDefault();
    const btn = f.querySelector("button.primary");
    btn.disabled = true; btn.textContent = "जाँच हो रही है…";
    try {
      me = await S.studentLogin(capName(f.sname.value), f.cls.value, f.code.dataset.real || f.code.value.replace(/\D/g, ""));
      try { localStorage.removeItem("uhs_wn_v1"); } catch (e) {}
      setupHistory();       // login पेज history से हट जाता है
      route();
    } catch (err) {
      btn.disabled = false; btn.textContent = "पढ़ाई शुरू करें →";
      const er = f.querySelector(".err"); if (er) er.textContent = err.message || "";
      const card = f.closest(".login"); card.classList.remove("shake"); void card.offsetWidth; card.classList.add("shake");
      try { navigator.vibrate && navigator.vibrate([200, 80, 200, 80, 200]); } catch {}
      f.code.classList.add("bad"); f.code.focus(); f.code.select();
      f.code.addEventListener("input", () => f.code.classList.remove("bad"), { once: true });
    }
  };
}

async function chaptersFor(cls) {
  if (!cache[cls]) cache[cls] = (await S.getClassChapters(cls)).filter((c) => !(c.group === "grammar" && c.subject === "english")); // अंग्रेज़ी ग्रामर वीडियो फ़िलहाल छिपे (फ़ाइलें सुरक्षित)
  return cache[cls];
}

const subT = (c) => { const e = String(c.title_en || "").split(" · ")[0].trim(); return e && e !== c.title ? `<small style="display:block;font-weight:500;opacity:.7;font-size:.85em">${esc(e)}</small>` : ""; };
const countLabel = (n) => (n ? "" : "जल्द आ रहा है");

// ---------- पन्ने ----------
// बच्चे को सिर्फ उसकी अपनी कक्षा (और 11–12 में अपना संकाय) दिखता है
const myStream = () => (hasStreams(me.class) ? (streamOf(me.stream) ? me.stream : "") : "all");

// ---------- Exam Preparation ----------
const isExam = (c) => c.group === "papers" || c.group === "pyq" || c.group === "examnotes" || c.group === "tests" || c.group === "gtests";
const EXAM_KINDS = [
  { k: "model", g: "papers", ic: "📝", t: "Model Paper", en: "अभ्यास मॉडल पेपर · हल सहित", c: "#6366f1,#8b5cf6" },
  { k: "notes", g: "examnotes", ic: "📒", t: "Notes", en: "परीक्षा के लिए नोट्स", c: "#06b6d4,#16a34a" },
  { k: "test", g: "tests", ic: "📊", t: "Test Series", en: "50 MCQ के टेस्ट सेट", c: "#0ea5e9,#6366f1" },
];
async function examView(cls, stream, kind, sid) {
  render(`<div class="loading"><span class="dspin"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i><i style="--k:4"></i><i style="--k:5"></i><i style="--k:6"></i><i style="--k:7"></i></span>लोड हो रहा है…</div>`);
  let all;
  try { all = (await chaptersFor(cls)).filter(isExam); } catch (e) { return errorView(e); }
  const subs = subjectGroups(cls, stream).flatMap((g) => g.items);
  const K = EXAM_KINDS.find((x) => x.k === kind);
  const crumb = `<div class="crumb"><a href="#exam">🎯 Exam Preparation</a>${K ? " › " + esc(K.t) : ""}${K && sid ? " › " + esc((subs.find((x) => x.id === sid) || {}).name || "") : ""}</div>`;
  if (!K) {
    return render(`<div class="crumb">कक्षा ${esc(cls)} › 🎯 Exam Preparation</div>
    <h2>🎯 Exam Preparation <span class="h2s">— परीक्षा की पूरी तैयारी</span></h2>
    <div class="exgrid">${EXAM_KINDS.map((x) => { const n = all.filter((c) => c.group === x.g).length; return `<a class="exk" style="--e1:${x.c.split(",")[0]};--e2:${x.c.split(",")[1]}" href="#exam-${x.k}"><span class="ei">${x.ic}</span><b>${x.t}</b><small>${x.en}</small></a>`; }).join("")}</div>`, true);
  }
  const mine = all.filter((c) => c.group === K.g);
  const gts = kind === "test" ? all.filter((c) => c.group === "gtests") : [];
  if (!sid) {
    const tile = (s) => { const n = mine.filter((c) => c.subject === s.id).length + gts.filter((c) => c.subject === s.id).length;
      return `<a class="tile${n ? "" : " soon"}" style="${cvars(s.id)}" href="#exam-${kind}-${s.id}"><div class="ic"><img src="/scert/c${cls}_${s.id}.jpg?v=1" alt="" onload="this.parentNode.classList.add('cvr')" onerror="this.remove()"><span class="ai" data-s="${s.id}">${s.icon}</span></div><div class="t">${esc(s.name)}</div><div class="en">${esc(s.en)}</div><div class="c">${n ? "" : "जल्द आ रहा है"}</div></a>`; };
    return render(`${crumb}<h2>${K.ic} ${K.t} <span class="h2s">— विषय चुनें</span></h2>${subjectGroups(cls, stream).map((g) => `<h3 class="gtitle">${esc(g.title)}</h3><div class="grid">${g.items.map(tile).join("")}</div>`).join("")}`, true);
  }
  const items = mine.filter((c) => c.subject === sid), gi = gts.filter((c) => c.subject === sid);
  const sub = subs.find((x) => x.id === sid);
  render(`${crumb}<h2>${K.ic} ${esc(sub ? sub.name : "")} <span class="h2s">— ${K.t}</span></h2>
  <div class="chlist" style="${cvars(sid)}">${items.length ? items.map((c, i) => { const p = pctOf(c.id);
    if (c.group === "tests") return `<div class="row tstrow"><div class="num">${i + 1}</div><div style="min-width:0;flex:1"><div class="t">${esc(c.title)}</div></div><a class="tbtn go" href="#test-${encodeURIComponent(c.id)}">▶ Start Test</a><a class="tbtn dl" href="${esc(c.pdf)}" download>📥 PDF</a></div>`;
    return `<a class="row${p >= 100 ? " done" : ""}" href="#c${cls}-${stream}-${sid}-${encodeURIComponent(c.id)}"><div class="num">${i + 1}</div><div style="min-width:0"><div class="t">${esc(c.title)}${subT(c)}</div><div class="meta"><span class="chip">📄 PDF</span></div></div><div class="rcol"></div></a>`; }).join("") : `<div class="empty">अभी यहाँ कुछ नहीं जुड़ा है।<br>जल्द आ रहा है।</div>`}${gi.length ? `<div class="grsec"><div class="grphead">✍️ Grammar Tests</div>` + gi.map((c, i) => `<div class="row tstrow"><div class="num">${i + 1}</div><div style="min-width:0;flex:1"><div class="t">${esc(c.title)}</div></div><a class="tbtn go" href="#test-${encodeURIComponent(c.id)}">▶ Start Test</a><a class="tbtn dl" href="${esc(c.pdf)}" download>📥 PDF</a></div>`).join("") + `</div>` : ""}</div>`, true);
}

// ---------- टेस्ट सीरीज़: बच्चा खुद अटेम्प्ट करे ----------
async function testView(id) {
  const meta = (await chaptersFor(me.class)).find((c) => c.id === id) || {};
  render(`<div class="crumb"><a href="#exam-test">📊 Test Series</a></div><div class="pdfv-load">Loading test…</div>`, true);
  let D; try { D = await (await fetch("/tests/" + id + ".json?v=1")).json(); } catch (e) { return render(`<div class="empty">यह टेस्ट अभी नहीं खुल पाया।<br><a href="#exam-test">← वापस</a></div>`, true); }
  const Q = D.q, N = Q.length, ans = new Array(N).fill(-1); let i = 0, left = D.m * 60, tmr = null, done = false;
  const back = `<a href="#exam-test-${esc(meta.subject || "")}">← Test List</a>`;
  const fmt = (t) => String(Math.floor(t / 60)).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0");
  const paint = () => {
    const q = Q[i];
    render(`<div class="crumb">${back}</div><div class="tst"><div class="tsth"><b>${esc(D.t)}</b><span id="tmr">⏱ ${fmt(left)}</span></div>
      <div class="tsbar"><i style="width:${Math.round((ans.filter((x) => x >= 0).length / N) * 100)}%"></i></div>
      <div class="tsq"><small>Question ${i + 1} / ${N}</small><div class="tqq">${esc(q.q)}</div>
      ${q.o.map((o, k) => `<button class="tso${ans[i] === k ? " on" : ""}" data-k="${k}"><b>${"ABCD"[k]}</b> ${esc(o)}</button>`).join("")}</div>
      <div class="tsn"><button id="tp" ${i ? "" : "disabled"}>◀ Previous</button>${i < N - 1 ? `<button id="tn" class="pri">Next ▶</button>` : `<button id="ts" class="pri">✔ Submit Test</button>`}</div>
      ${i < N - 1 ? `<div class="tsfin"><button id="ts">✔ Submit Test</button></div>` : ""}
      </div>`, true);
    document.querySelectorAll(".tso").forEach((b) => (b.onclick = () => { ans[i] = +b.dataset.k; paint(); }));
        const g = (x) => document.getElementById(x);
    if (g("tp")) g("tp").onclick = () => { if (i) { i--; paint(); } };
    if (g("tn")) g("tn").onclick = () => { i++; paint(); };
    if (g("ts")) g("ts").onclick = finish;
  };
  const finish = () => {
    if (done) return; const un = ans.filter((x) => x < 0).length;
    if (un && left > 0 && !confirm(un + " questions are unanswered. Submit anyway?")) return;
    done = true; clearInterval(tmr);
    const ok = Q.reduce((n, q, k) => n + (ans[k] + 1 === q.a ? 1 : 0), 0), wr = Q.reduce((n, q, k) => n + (ans[k] >= 0 && ans[k] + 1 !== q.a ? 1 : 0), 0);
    render(`<div class="crumb">${back}</div><div class="tst"><div class="tsres"><div class="big">${ok} / ${N}</div><div>Correct: ${ok} · Wrong: ${wr} · Skipped: ${N - ok - wr}</div>
      <div class="tsn"><button class="pri" onclick="location.reload()">🔁 Try Again</button><a class="tbtn dl" href="${esc(meta.pdf || "#")}" download>📥 PDF</a></div></div>
      <h3 class="gtitle">Review Answers</h3>${Q.map((q, k) => { const r = ans[k] + 1 === q.a; return `<div class="tsrv ${ans[k] < 0 ? "sk" : r ? "ok" : "no"}"><small>${k + 1}. ${esc(q.c)}</small><div class="tqq">${esc(q.q)}</div>
        <div>Your answer: ${ans[k] < 0 ? "—" : esc(q.o[ans[k]])}</div><div class="ca">Correct answer: ${esc(q.o[q.a - 1])}</div></div>`; }).join("")}</div>`, true);
    window.scrollTo(0, 0);
  };
  tmr = setInterval(() => { if (!location.hash.startsWith("#test-")) return clearInterval(tmr); left--; const t = document.getElementById("tmr"); if (t) t.textContent = "⏱ " + fmt(left); if (left <= 0) finish(); }, 1000);
  paint();
}

function homeView() {
  const stream = myStream();
  if (!stream) return streamsView(me.class); // 11–12 का बच्चा जिसका संकाय टीचर ने नहीं चुना
  return subjectsView(me.class, stream, true);
}

function greet(list = []) {
  const st = streamOf(me.stream);
  const withV = list.filter((c) => c.video || c.youtubeId);
  const done = list.filter((c) => pctOf(c.id) >= 100).length;
  const started = list.filter((c) => { const p = pctOf(c.id); return p > 0 && p < 100; }).length;
  const all = avg(list);
  return `<section class="welcome"><div class="w-in"><div class="w-txt">
      <div class="tod-g">${dayPart().ic} ${dayPart().g}</div>
      <div class="hi nm">${esc(me.name)}</div>
      <span class="cl">कक्षा ${esc(me.class)}${hasStreams(me.class) && st ? " · " + st.name : ""}</span>
    </div>${list.length ? ring(all, 78, 8) : ""}</div></section>
  `;
}

function streamsView(cls) {
  render(`${greet()}<h2>अपना संकाय (Stream) चुनें</h2>
  <div class="grid streams">
    ${STREAMS.map((s) => `<a class="tile" href="#c${cls}-${s.id}">
      <div class="ic"><img src="/scert/c${cls}_${s.id}.jpg?v=1" alt="" onload="this.parentNode.classList.add('cvr')" onerror="this.remove()"><span class="ai" data-s="${s.id}">${s.icon}</span></div><div class="t">${s.name}</div><div class="c">${s.en}</div></a>`).join("")}
  </div>
  <div class="logout-row"><button class="btn red" data-logout>Logout करें</button></div>`, false);
}


const WN_ITEMS = [
  ["🎯", "Exam Preparation", "परीक्षा की तैयारी का नया बॉक्स", "#6366f1"],
  ["📝", "Model Papers", "हर विषय के हल सहित रंगीन मॉडल पेपर", "#8b5cf6"],
  ["📒", "Notes", "परीक्षा के लिए छोटे और काम के नोट्स", "#06b6d4"],
  ["📊", "Test Series", "हर विषय के 20 टेस्ट सेट, 50-50 MCQ", "#0ea5e9"],
  ["🔬", "Practical वीडियो", "प्रैक्टिकल की अलग वीडियो क्लास", "#16a34a"],
  ["🧠", "Grammar और Revision", "व्याकरण और रिवीज़न की नई वीडियो", "#f59e0b"],
];
function showWhatsNew() {
  try { if (localStorage.getItem("uhs_wn_v1") === "1") return; localStorage.setItem("uhs_wn_v1", "1"); } catch (e) {}
  if (document.getElementById("wnov")) return;
  const ov = document.createElement("div"); ov.id = "wnov"; ov.className = "wnov";
  ov.innerHTML = `<div class="wn" role="dialog" aria-label="नए अपडेट्स"><button class="wn-x" aria-label="बंद करें">✕</button>
    <div class="wn-h"><span class="wn-new">NEW</span><h2>🆕 न्यू अपडेट्स</h2><p>आपकी पढ़ाई के लिए नया क्या आया है</p></div>
    <div class="wn-b">${WN_ITEMS.map((x) => `<div class="wn-i" style="--wc:${x[3]}"><span class="wn-ic">${x[0]}</span><div><b>${x[1]}</b><small>${x[2]}</small></div></div>`).join("")}</div></div>`;
  const close = () => ov.remove();
  ov.addEventListener("click", (e) => { if (e.target === ov) close(); });
  ov.querySelector(".wn-x").onclick = close;
  document.body.appendChild(ov);
}
async function subjectsView(cls, stream, isHome = false) {
  render(`<div class="loading"><span class="dspin"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i><i style="--k:4"></i><i style="--k:5"></i><i style="--k:6"></i><i style="--k:7"></i></span>विषय लोड हो रहे हैं…</div>`, !isHome);
  let list;
  try { list = (await chaptersFor(cls)).filter((c) => !isExam(c)); } catch (e) { return errorView(e); }
  const st = streamOf(stream);
  const tile = (s) => {
    const ch = list.filter((c) => c.subject === s.id), n = ch.length, p = avg(ch), d = ch.filter((c) => pctOf(c.id) >= 100).length;
    return `<a class="tile${n ? "" : " soon"}" style="${cvars(s.id)}" href="#c${cls}-${stream}-${s.id}"><div class="ic"><img src="/scert/c${cls}_${s.id}.jpg?v=1" alt="" onload="this.parentNode.classList.add('cvr')" onerror="this.remove()"><span class="ai" data-s="${s.id}">${s.icon}</span></div>
      <div class="t">${esc(s.name)}</div><div class="en">${esc(s.en)}</div><div class="c">${countLabel(n)}</div>
      ${n ? `<div class="bar"><i style="width:${p}%"></i></div><div class="pc"><span>${d}/${n} पूरे</span><span>${p >= 100 ? "✓ पूरा" : p + "%"}</span></div>` : ""}</a>`;
  };
  render(`${isHome ? (FEST ? `<div class="festban">${FEST.ic} ${esc(FEST.txt)} ${FEST.ic}</div>` : "") + continueCard(list) + greet(list) + dailyCard() + searchBox() + engPromo() + `<div class="grid exsq"><a class="tile" style="--c1:#f59e0b;--c2:#ef4444" href="#exam"><div class="ic"><span class="ai">🎯</span></div><div class="t">Exam Preparation</div><div class="en">Model Paper · Notes · Test Series</div></a><a class="tile" style="--c1:#4f46e5;--c2:#0ea5e9" href="#vc"><div class="ic"><span class="ai">🎬</span></div><div class="t">Video Class</div><div class="en">सभी विषयों की वीडियो क्लास</div></a></div>` : `<div class="crumb">कक्षा ${esc(cls)}${st ? " › " + st.name + " (" + st.en + ")" : ""}</div>`}
  ${isHome ? "" : `<h2>🎬 वीडियो क्लास <span class="h2s">— विषय चुनें और वीडियो देखें</span></h2>
  ${subjectGroups(cls, stream).map((g) => `<h3 class="gtitle">${esc(g.title)}</h3>
    <div class="grid">${g.items.map(tile).join("")}</div>`).join("")}`}
  ${isHome ? `${schoolPic(true)}${devCard()}<div class="logout-row"><button class="btn red" data-logout>Logout करें</button></div>` : ""}`, !isHome);
  if (isHome) { wireSearch(list, cls, stream); festRain(); showWhatsNew(); }
}

async function chapterListView(cls, stream, sid) {
  const sub = subjectById(cls, sid);
  if (!sub) return go(`#c${cls}`);
  render(`<div class="loading"><span class="dspin"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i><i style="--k:4"></i><i style="--k:5"></i><i style="--k:6"></i><i style="--k:7"></i></span>चैप्टर लोड हो रहे हैं…</div>`);
  let list;
  try { list = (await chaptersFor(cls)).filter((c) => c.subject === sid && !isExam(c)); } catch (e) { return errorView(e); }
  const st = streamOf(stream);
  const sp = avg(list), sd = list.filter((c) => pctOf(c.id) >= 100).length;
  const row = (c) => {
    const p = pctOf(c.id), hasV = c.video || c.youtubeId;
    return `<a class="row${p >= 100 ? " done" : ""}" href="#c${cls}-${stream}-${sid}-${encodeURIComponent(c.id)}">
      <div class="num">${esc(c.number)}</div>
      <div style="min-width:0"><div class="t">${esc(c.title)}${subT(c)}</div><div class="meta">
        ${hasV ? `<span class="chip v">▶ वीडियो${c.minutes ? ` · ${esc(c.minutes)} मिनट` : ""}</span>` : `<span class="chip">📝 नोट्स</span>`}
        ${qScore(c.id) != null ? `<span class="chip qz">⭐ Quiz ${qScore(c.id)}/5</span>` : ""}${p >= 100 ? `<span class="chip ok">✓ पूरा</span>` : p > 0 ? `<span class="chip">जारी है</span>` : `<span class="chip new">नया</span>`}</div></div>
      <div class="rcol">${ring(p, 44, 5)}${p >= 100 ? "" : `<small>${p ? p + "% पढ़ा" : "शुरू करें"}</small>`}</div></a>`;
  };
  render(`<div class="crumb">कक्षा ${esc(cls)}${st ? " › " + st.name : ""} › ${esc(subjLabel(sub))}</div>
  <section class="subhead" style="${cvars(sid)}"><div class="ic"><span class="ai" data-s="${sid}">${sub.icon}</span></div>
    <div class="tx"><div class="t">${esc(subjLabel(sub))}</div><div class="s">${list.length} चैप्टर · ${sd} पूरे</div></div>${list.length ? ring(sp, 62, 7) : ""}</section>
  <div class="chlist" style="${cvars(sid)}">
  ${list.length ? (() => { const g = list.filter((c) => !c.group), h = list.filter((c) => c.group === "practical"), gr = list.filter((c) => c.group === "grammar"); return g.map(row).join("") + (gr.length ? `<div class="grsec"><div class="grphead">${gr[0].subject === "hindi" ? "✍️ व्याकरण और लेखन (Hindi Grammar)" : gr[0].subject === "sanskrit" ? "✍️ संस्कृत व्याकरण" : gr[0].subject === "maths" ? "📐 सूत्र और Revision" : gr[0].subject === "science" ? "🔬 सूत्र और Revision" : "✍️ Grammar और Writing (व्याकरण और लेखन)"}</div><div class="grgrid">` + gr.map(row).join("") + `</div></div>` : "") + (h.length ? `<div class="grsec"><div class="grphead">🧪 प्रैक्टिकल</div><div class="grgrid">` + h.map(row).join("") + `</div></div>` : ""); })()
    : `<div class="empty">इस विषय के चैप्टर अभी नहीं जुड़े हैं।<br>टीचर जल्द ही जोड़ेंगे।</div>`}
  </div>`);
}


function loadPdfJs() {
  if (window.pdfjsLib) return Promise.resolve(window.pdfjsLib);
  return new Promise((ok, bad) => {
    const sc = document.createElement("script"); sc.src = "vendor/pdfjs/pdf.min.js";
    sc.onload = () => { window.pdfjsLib.GlobalWorkerOptions.workerSrc = "vendor/pdfjs/pdf.worker.min.js"; ok(window.pdfjsLib); };
    sc.onerror = bad; document.head.appendChild(sc);
  });
}
async function initPdfViewer() {
  const box = document.getElementById("pdfv"); if (!box) return;
  const sc = document.getElementById("pvs"), info = document.getElementById("pvinfo");
  try {
    const lib = await loadPdfJs();
    const pdf = await lib.getDocument(box.dataset.src).promise;
    sc.innerHTML = "";
    const pages = [];
    for (let n = 1; n <= pdf.numPages; n++) { const d = document.createElement("div"); d.className = "pdfpg"; d.innerHTML = '<span class="pdfpg-n">' + n + "</span>"; sc.appendChild(d); pages.push(d); }
    const fit = () => { const W = sc.clientWidth - 20, maxH = Math.max(320, window.innerHeight * 0.8); const pw = Math.floor(Math.min(W, ((maxH - 20) * 210) / 297)); pages.forEach((p) => { p.style.width = pw + "px"; }); sc.style.height = Math.round((pw * 297) / 210 + 20) + "px"; };
    fit();
    const upd = () => { let k = 0; const y = sc.scrollTop + sc.clientHeight * 0.35; pages.forEach((p, i) => { if (p.offsetTop <= y) k = i; }); info.textContent = "पेज " + (k + 1) + " / " + pdf.numPages; return k; };
    upd(); sc.addEventListener("scroll", upd, { passive: true });
    const go = (d) => { const k = upd(); const t = pages[Math.max(0, Math.min(pages.length - 1, k + d))]; sc.scrollTo({ top: t.offsetTop - 6, behavior: "smooth" }); };
    document.getElementById("pvup").onclick = () => go(-1);
    document.getElementById("pvdn").onclick = () => go(1);
    sc.tabIndex = 0; sc.addEventListener("keydown", (e) => { if (e.key === "ArrowRight" || e.key === "PageDown") { e.preventDefault(); go(1); } else if (e.key === "ArrowLeft" || e.key === "PageUp") { e.preventDefault(); go(-1); } });
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    for (let n = 1; n <= pdf.numPages; n++) {
      if (!document.body.contains(sc)) return;
      const page = await pdf.getPage(n);
      const w = pages[n - 1].clientWidth || sc.clientWidth;
      const v0 = page.getViewport({ scale: 1 }); const sc1 = (w / v0.width) * dpr; const vp = page.getViewport({ scale: sc1 });
      const cv = document.createElement("canvas"); cv.width = vp.width; cv.height = vp.height; cv.style.width = "100%"; cv.style.height = "auto";
      pages[n - 1].appendChild(cv); pages[n - 1].style.aspectRatio = "auto";
      await page.render({ canvasContext: cv.getContext("2d"), viewport: vp }).promise; upd();
    }
  } catch (e) { sc.innerHTML = '<div class="pdfv-load">PDF यहाँ नहीं खुल पाया। नीचे के बटन से डाउनलोड कीजिए।</div>'; }
}
async function chapterView(cls, stream, sid, id) {
  const sub = subjectById(cls, sid);
  render(`<div class="loading"><span class="dspin"><i style="--k:0"></i><i style="--k:1"></i><i style="--k:2"></i><i style="--k:3"></i><i style="--k:4"></i><i style="--k:5"></i><i style="--k:6"></i><i style="--k:7"></i></span>लोड हो रहा है…</div>`);
  let list;
  try { list = (await chaptersFor(cls)).filter((c) => c.subject === sid); const c0 = list.find((c) => c.id === id); list = list.filter((c) => (c0 && isExam(c0) ? c.group === c0.group : !isExam(c) && (c.group || "") === ((c0 && c0.group) || ""))); } catch (e) { return errorView(e); }
  const i = list.findIndex((c) => c.id === id);
  if (i < 0) return go(`#c${cls}-${stream}-${sid}`);
  const c = list[i], prev = list[i - 1], next = list[i + 1];
  const base = `#c${cls}-${stream}-${sid}-`;
  const paras = String(c.notes || "").split(/\n\s*\n/).filter((p) => p.trim());
  const notes = paras.length ? "x" : "";
  const st = streamOf(stream);
  // अगला/पिछला चैप्टर history में नया पन्ना नहीं जोड़ता, ताकि Back सीधे चैप्टर लिस्ट पर जाए
  const p0 = pctOf(c.id);
  render(`<div class="${isExam(c) && c.pdf ? "pdfmode" : ""}" style="${cvars(sid)}"><div class="crumb">कक्षा ${esc(cls)}${st ? " › " + st.name : ""} › ${esc(sub ? subjLabel(sub) : sid)}</div>
  <div class="chhead"><div class="num">${isExam(c) ? "📄" : esc(c.number)}</div><div><h2>${esc(c.title)}${subT(c)}</h2><div class="s">${isExam(c) ? "परीक्षा की तैयारी" : "अध्याय " + esc(c.number)}${c.minutes ? ` · ${esc(c.minutes)} मिनट` : ""}</div></div><span id="pring" class="pwater">${water(p0)}</span></div>
  <div class="player${isExam(c) ? " nopl" : ""}" id="player">
    ${c.video
      ? `<video src="${esc(c.video)}" controls controlsList="nodownload nofullscreen noremoteplayback" disableRemotePlayback disablepictureinpicture playsinline preload="metadata" oncontextmenu="return false"></video>`
      : c.youtubeId
      ? `<iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(c.youtubeId)}?rel=0&modestbranding=1&playsinline=1&fs=0"
          title="${esc(c.title)}" allow="accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture"></iframe>`
      : `<div class="novideo">इस चैप्टर का वीडियो जल्द आएगा।<br>तब तक नीचे के नोट्स पढ़ें।</div>`}
    ${c.video ? `<button class="cover" id="cover" type="button" aria-label="वीडियो चलाएँ"><span class="cv-bg"></span>
      <span class="cv-top"><span class="cv-ic">${sub ? sub.icon : "📘"}</span><span class="cv-sub">${esc(sub ? subjLabel(sub) : "")}</span></span>
      <span class="cv-num">अध्याय ${esc(c.number)}</span><span class="cv-t">${esc(c.title)}</span>${c.title_en ? `<span class="cv-en">${esc(c.title_en)}</span>` : ""}
      <span class="cv-play"><svg class="pi" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="currentColor"/><path d="M19 14.5v19l16-9.5z" fill="#fff"/></svg><span>${p0 > 0 && p0 < 100 ? `वीडियो प्ले करें · ${p0}% देखा` : p0 >= 100 ? "फिर से प्ले करें" : "वीडियो प्ले करें"}</span></span>
      ${c.minutes ? `<span class="cv-min">⏱ ${esc(c.minutes)} मिनट</span>` : ""}</button>` : ""}
    <div class="wm" id="wm">${esc(me.name)} · कक्षा ${esc(me.class)}</div>
    <button class="fsbtn" id="fs" aria-label="पूरी स्क्रीन">⛶</button>
  </div>
  ${c.video ? `<div class="speeds" id="speeds"><span>⚡ Speed</span>${[0.5,0.75,1,1.25,1.5,2,3].map((x) => `<button class="sp${x === 1 ? " on" : ""}" data-r="${x}">${x}×</button>`).join("")}</div>` : ""}
  ${c.extra ? `<div class="extra" style="margin:14px 0"><h4>⚡ ${esc(c.extra.title)}</h4><video src="${esc(c.extra.video)}" controls controlsList="nodownload noremoteplayback" disableRemotePlayback disablepictureinpicture playsinline preload="metadata" oncontextmenu="return false" onplay="document.querySelector('#player video')?.pause()" style="width:100%;border-radius:12px"></video></div>` : ""}
  ${c.pdf ? `<div class="pdfv" id="pdfv" data-src="${esc(c.pdf)}"><div class="pdfv-bar"><span id="pvinfo">पेज …</span><span class="pdfv-h">▲▼ से पेज बदलें</span></div><div class="pdfv-scroll" id="pvs"><div class="pdfv-load">PDF लोड हो रहा है…</div></div><button class="pvb up" id="pvup" aria-label="ऊपर का पेज">▲</button><button class="pvb dn" id="pvdn" aria-label="अगला पेज">▼</button></div><div class="pdfacts"><a class="pdfdl" href="${esc(c.pdf)}" download>📥 Download PDF</a><button class="pdfsh" id="pdfshare" data-src="${esc(c.pdf)}">📤 Share PDF</button></div>` : ""}
  ${notes ? `<button class="pdfbar${c.video && p0 < 100 ? " lock" : ""}" id="pdfbtn" style="--pp:${c.video ? p0 : 100}%"><span class="pf"></span><span class="pt" id="pdft">${pdfLabel(c, p0)}</span></button>` : ""}
  <div class="tools" ${isExam(c) ? "hidden" : ""}>${p0 >= 100 || c.video ? "" : `<button class="btn okb" id="markdone">✓ पूरा हुआ</button>`}<button class="btn quizb" id="quizbtn" ${p0 >= 100 ? "" : "hidden"}>📝 Quiz${qScore(c.id) != null ? ` · ⭐ ${qScore(c.id)}/5` : ""}</button></div>
  ${isExam(c) ? "" : next ? `<div class="upnext" style="${cvars(sid)}"><div class="un-l"><small>UP NEXT · Chapter ${esc(next.number)}</small><b>${esc(next.title)}</b>${subT(next)}</div>
    <button class="un-btn" data-swap="${esc(base + encodeURIComponent(next.id))}">▶ Play Next Chapter</button></div>`
    : isExam(c) ? "" : `<div class="upnext last" style="${cvars(sid)}"><div class="un-l"><small>🎉 WELL DONE!</small><b>This was the last chapter of ${esc(sub ? sub.en || subjLabel(sub) : "this subject")}</b></div>
    <a class="un-btn" href="#home">🏠 Back to Subjects</a></div>`}
  <div class="pager">
    ${prev && !isExam(c) ? `<button class="btn" data-swap="${esc(base + encodeURIComponent(prev.id))}">← पिछला चैप्टर</button>` : "<span></span>"}
    <span></span>
  </div></div>`);
  saveLast({ h: base + encodeURIComponent(c.id), id: c.id, s: sub ? subjLabel(sub) : "" });
  // प्रगति: वीडियो जितना देखा, उतना % (और जहाँ छोड़ा वहीं से फिर शुरू)
  const setP = (pct) => {
    const o = loadProg(); const old = o.p[c.id] || 0; if (pct <= old && pct < 100) return;
    o.p[c.id] = Math.max(old, pct); saveProg(o);
    const p = Math.min(100, Math.round(o.p[c.id]));
    document.getElementById("pring").innerHTML = water(p);
    const pbn = document.getElementById("pdfbtn");
    if (pbn) { pbn.style.setProperty("--pp", (c.video ? p : 100) + "%"); pbn.classList.toggle("lock", !!c.video && p < 100); document.getElementById("pdft").textContent = pdfLabel(c, p); }
    if (p >= 100) { document.getElementById("markdone")?.remove(); const qb = document.getElementById("quizbtn"); if (qb) qb.hidden = false; }
  };
  (c.pics || []).forEach((q) => { const im = new Image(); im.src = q.u; });
  const pb = document.getElementById("pdfbtn");
  if (pb) pb.onclick = () => {
    if (pb.classList.contains("lock")) { pb.classList.remove("shake"); void pb.offsetWidth; pb.classList.add("shake"); return; }
    const old = document.title;
    document.title = `कक्षा ${cls} - ${sub ? subjLabel(sub) : sid} - ${c.title}`.replace(/[\\/:*?"<>|]/g, " ");
    const doc = buildPdfDoc(c, cls, sub ? subjLabel(sub) : sid); document.body.appendChild(doc);
    document.body.classList.add("printnotes");
    const done = () => { document.body.classList.remove("printnotes"); doc.remove(); document.title = old; window.removeEventListener("afterprint", done); };
    window.addEventListener("afterprint", done);
    const imgs = [...doc.querySelectorAll("img")].filter((im) => !im.complete);
    Promise.race([Promise.all(imgs.map((im) => new Promise((r) => { im.onload = im.onerror = r; }))), new Promise((r) => setTimeout(r, 4000))]).then(() => window.print());
  };
  // नोट्स वीडियो के साथ-साथ टाइप होंगे (जितना देखा उतना ही)
  const ntxt = document.getElementById("ntxt");
  if (ntxt) {
    const total = paras.reduce((a, p) => a + p.length, 0);
    const sec = ntxt.parentElement;
    let shown = -1, want = 0, tm = null;
    const draw = (n) => {
      let left = n, h = "";
      for (const p of paras) {
        if (left <= 0) break;
        const part = p.slice(0, left); left -= p.length;
        h += `<p>${esc(part).replace(/\n/g, "<br>")}</p>`;
      }
      if (n < total) h = h.replace(/<\/p>$/, '<span class="cur">▍</span></p>');
      ntxt.innerHTML = h; shown = n;
      sec.style.display = n > 0 ? "" : "none";
    };
    const step = () => {
      if (shown >= want) { clearInterval(tm); tm = null; return; }
      draw(Math.min(want, shown + Math.max(2, Math.ceil((want - shown) / 25))));
    };
    const setWant = (n) => { want = Math.max(want, Math.min(total, n)); if (!tm && shown < want) tm = setInterval(step, 50); };
    if (!c.video || p0 >= 100) draw(total);
    else {
      draw(0);
      const o0 = loadProg(); o0.m = o0.m || {};
      let maxT = o0.m[c.id] || 0, dur = 0, lastSave = 0;
      const upd = () => { if (dur) setWant(Math.floor(total * Math.min(1, maxT / dur))); };
      const v = app.querySelector(".player video");
      v.addEventListener("loadedmetadata", () => { dur = v.duration; if (maxT > 0) { draw(Math.floor(total * Math.min(1, maxT / dur))); want = shown; } });
      v.addEventListener("timeupdate", () => {
        dur = v.duration || dur;
        // आगे कूदने (seek) से नोट्स आगे नहीं बढ़ेंगे; सिर्फ़ असली देखने से
        if (v.currentTime > maxT && v.currentTime - maxT < 3) maxT = v.currentTime;
        upd();
        if (Date.now() - lastSave > 4000) { lastSave = Date.now(); const o = loadProg(); o.m = o.m || {}; o.m[c.id] = maxT; saveProg(o); }
      });
      v.addEventListener("ended", () => { maxT = dur; upd(); const o = loadProg(); o.m = o.m || {}; o.m[c.id] = maxT; saveProg(o); });
    }
  }
  const cov = document.getElementById("cover"), cvid = document.querySelector("#player video");
  const covHTML = cov ? cov.outerHTML : "";
  // क्लास ख़त्म होते ही वीडियो शुरुआत पर लौटे और "वीडियो प्ले करें" वाला कवर फिर दिखे (आख़िरी सीन अटका न रहे)
  const showCover = () => {
    if (!covHTML || !cvid || document.getElementById("cover")) return;
    try { cvid.pause(); cvid.currentTime = 0; cvid.controls = false; } catch {}
    const box = document.getElementById("player"); const t = document.createElement("div"); t.innerHTML = covHTML;
    const nc = t.firstElementChild; const lab = nc.querySelector(".cv-play span:last-child"); if (lab) lab.textContent = "वीडियो फिर से देखें";
    nc.classList.remove("gone"); box.insertBefore(nc, box.firstChild);
    nc.onclick = () => { nc.classList.add("gone"); try { cvid.controls = true; cvid.play(); } catch {} setTimeout(() => nc.remove(), 450); };
  };
  if (cov && cvid) {
    cov.onclick = () => { cov.classList.add("gone"); try { cvid.play(); } catch {} setTimeout(() => cov.remove(), 450); };
    cvid.addEventListener("play", () => { if (cov.isConnected) { cov.classList.add("gone"); setTimeout(() => cov.remove(), 450); } }, { once: true });
  }
  const goNext = () => { if (next) { history.replaceState(null, "", base + encodeURIComponent(next.id)); route(); } };
  initPdfViewer();
  const shb = document.getElementById("pdfshare");
  if (shb) shb.onclick = async () => {
    const src = shb.dataset.src, name = src.split("/").pop();
    const dl = () => { const a = document.createElement("a"); a.href = src; a.download = name; document.body.appendChild(a); a.click(); a.remove(); };
    try {
      const b = await (await fetch(src)).blob();
      const f = new File([b], name, { type: "application/pdf" });
      if (navigator.canShare && navigator.canShare({ files: [f] })) await navigator.share({ files: [f] });
      else { dl(); alert("इस ब्राउज़र में सीधा शेयर नहीं हो सकता, इसलिए PDF डाउनलोड हो गई है। उसे WhatsApp से भेज दीजिए।"); }
    } catch (e) { if (e && e.name !== "AbortError") dl(); }
  };
  const openQuiz = () => startQuiz({ cls, c, next, onNext: goNext });
  const qbtn = document.getElementById("quizbtn"); if (qbtn) qbtn.onclick = openQuiz;
  const md = document.getElementById("markdone");
  if (md) md.onclick = () => { setP(100); openQuiz(); };
  const vid = app.querySelector(".player video");
  if (vid) {
    let last = 0;
    vid.addEventListener("loadedmetadata", () => {
      const t = loadProg().t[c.id] || 0;
      if (t > 15 && t < vid.duration - 20) vid.currentTime = t;
    });
    vid.addEventListener("timeupdate", () => {
      if (!vid.duration || Date.now() - last < 4000) return;
      last = Date.now();
      const o = loadProg(); o.t[c.id] = vid.currentTime; saveProg(o);
      const pct = vid.currentTime / vid.duration * 100;
      setP(pct >= 95 ? 100 : Math.floor(pct));
    });
    vid.addEventListener("ended", () => setP(100));
    vid.addEventListener("ended", () => {
      if (document.fullscreenElement) try { document.exitFullscreen(); } catch {}
      showCover();
      openQuiz();
    });
    // वीडियो पर डबल-टैप: दाएँ हिस्से में 10 सेकंड आगे, बाएँ में 10 सेकंड पीछे (नीचे की पट्टी वाला हिस्सा छोड़कर)
    vid.addEventListener("dblclick", (e) => {
      // जगह स्क्रीन-ज़ूम पर निर्भर न हो, इसलिए वीडियो के अपने भीतर की स्थिति (offsetX/offsetY) से तय करते हैं
      const w = vid.clientWidth || 1, h = vid.clientHeight || 1;
      const x = e.target === vid ? e.offsetX / w : (e.clientX - vid.getBoundingClientRect().left) / w;
      const y = e.target === vid ? e.offsetY : e.clientY - vid.getBoundingClientRect().top;
      if (y > h - 64) return;
      e.preventDefault();
      if (x < 0.4) vid.currentTime = Math.max(0, vid.currentTime - 10);
      else if (x > 0.6) vid.currentTime = Math.min(isFinite(vid.duration) ? vid.duration : 1e9, vid.currentTime + 10);
    });
    // स्पीड बटन (0.5× से 3×)
    const sb = document.getElementById("speeds");
    const setR = (r) => { vid.playbackRate = r; sb.querySelectorAll("button").forEach((b) => b.classList.toggle("on", +b.dataset.r === r)); };
    sb.querySelectorAll("button").forEach((b) => (b.onclick = () => setR(+b.dataset.r)));
    const r0 = +c.speed || 1.25; // सर के भेजे वीडियो 1x पर
    vid.defaultPlaybackRate = r0; setR(r0); vid.addEventListener("loadedmetadata", () => setR(r0));
    vid.addEventListener("play", () => setR(r0), { once: true }); // कुछ फ़ोन चलते समय रफ़्तार बदल देते हैं
    vid.addEventListener("ratechange", () => sb.querySelectorAll("button").forEach((b) => b.classList.toggle("on", +b.dataset.r === vid.playbackRate)));
    // वीडियो चलते ही ऊपर की चलती पट्टी हट जाए, रुकने पर लौट आए
    document.body.classList.add("vplay"); // वीडियो वाला पन्ना खुलते ही पट्टी हट जाए, पॉज़/प्ले पर ऊपर-नीचे न हो
    // रुकने पर प्ले/पॉज़ का गोला और नीचे की पट्टी हट जाए ताकि बच्चा स्क्रीन देखकर नोट कर सके; स्क्रीन पर टैप करने से फिर चले
    let cleanT = 0;
    vid.addEventListener("pause", () => {
      clearTimeout(cleanT);
      cleanT = setTimeout(() => { if (vid.paused && !vid.ended && !vid.seeking) vid.controls = false; }, 350);
    });
    vid.addEventListener("play", () => { clearTimeout(cleanT); vid.controls = true; });
    vid.addEventListener("click", () => { if (!vid.controls && vid.paused) vid.play(); });
  }
  if (!vid) document.body.classList.remove("vplay");
  app.querySelectorAll("[data-swap]").forEach((b) => (b.onclick = () => { history.replaceState(null, "", b.dataset.swap); route(); }));

  // नाम वाला निशान वीडियो पर घूमता रहेगा (screen record करने वाले की पहचान के लिए)
  const wm = document.getElementById("wm");
  wm.style.top = ""; wm.style.left = ""; // CSS से नाम धीरे-धीरे पूरे वीडियो पर घूमता है
  // पूरी स्क्रीन हमारे बॉक्स की होगी (कंप्यूटर और फ़ोन दोनों), ताकि नाम वाला निशान दिखता रहे
  const fs = async () => {
    const p = document.getElementById("player");
    try {
      if (document.fullscreenElement || document.webkitFullscreenElement) {
        (document.exitFullscreen || document.webkitExitFullscreen).call(document);
        return;
      }
      if (p.requestFullscreen) await p.requestFullscreen();
      else if (p.webkitRequestFullscreen) p.webkitRequestFullscreen();
      else p.classList.add("pseudo-fs");
      if (screen.orientation && screen.orientation.lock) screen.orientation.lock("landscape").catch(() => {});
    } catch { p.classList.toggle("pseudo-fs"); }
  };
  document.getElementById("fs").onclick = fs;
  // कीबोर्ड: Space/K = प्ले-पॉज़, ← → = 5 सेकंड आगे-पीछे, J/L = 10 सेकंड, ↑ ↓ = आवाज़, F = फुल स्क्रीन (फुल स्क्रीन में भी चलेगा)
  if (window.__vkey) document.removeEventListener("keydown", window.__vkey, true);
  window.__vkey = (e) => {
    const v = document.querySelector("#player video");
    if (!v || !document.getElementById("player")) return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const t = e.target, tag = t && t.tagName;
    if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT" || (t && t.isContentEditable)) return;
    if (document.querySelector(".dlg-bg, .modal, #quizbox:not([hidden])") && !document.fullscreenElement) return;
    const k = e.key; let used = true;
    if (k === " " || k === "k" || k === "K" || k === "Spacebar") { if (v.paused) v.play(); else v.pause(); }
    else if (k === "ArrowRight") v.currentTime = Math.min((v.duration || 1e9), v.currentTime + 5);
    else if (k === "ArrowLeft") v.currentTime = Math.max(0, v.currentTime - 5);
    else if (k === "l" || k === "L") v.currentTime = Math.min((v.duration || 1e9), v.currentTime + 10);
    else if (k === "j" || k === "J") v.currentTime = Math.max(0, v.currentTime - 10);
    else if (k === "ArrowUp") v.volume = Math.min(1, v.volume + 0.1);
    else if (k === "ArrowDown") v.volume = Math.max(0, v.volume - 0.1);
    else if (k === "f" || k === "F") fs();
    else used = false;
    if (used) { e.preventDefault(); e.stopPropagation(); if (document.activeElement && document.activeElement !== document.body && tag === "BUTTON") document.activeElement.blur(); }
  };
  document.addEventListener("keydown", window.__vkey, true);
  
}

function errorView(e) {
  console.error(e);
  const denied = String(e && (e.code || e.message)).includes("permission");
  if (denied) { me = null; return loginView("आपका login रुक गया है। फिर से login करें या टीचर से संपर्क करें।"); }
  render(`<div class="empty">लोड नहीं हो पाया। इंटरनेट देखकर फिर कोशिश करें।<br><br>
    <button class="btn" id="reload">फिर कोशिश करें</button></div>`);
  document.getElementById("reload").onclick = () => { Object.keys(cache).forEach((k) => delete cache[k]); route(); };
}

function route() {
  if (!me) return loginView();
  const h = location.hash;
  // होम से पीछे जाने की कोशिश: वहीं रोक दो (login पर वापस नहीं)
  if (h === "#root") { history.pushState(null, "", "#home"); homeView(); ask("Logout करें?", "हाँ", "नहीं").then((y) => { if (y) doLogout(true); }); return; }
  if (h === "#login" || h === "") { history.pushState(null, "", "#home"); return homeView(); }
  // #c10-all-science | #c11-arts | #c11-arts-history | #c11-arts-history-ID  (सिर्फ अपनी कक्षा)
  const ex = h.match(/^#exam(?:-(model|pyq|notes|test)(?:-([a-z]+))?)?$/);
  if (ex) { const sm = myStream(); if (sm) return examView(me.class, sm, ex[1], ex[2]); }
  const tm = h.match(/^#test-([A-Za-z0-9_]+)$/);
  if (tm) return testView(tm[1]);
  if (h === "#vc") { const sm = myStream(); if (sm) return subjectsView(me.class, sm, false); }
  const m = h.match(/^#c(\d+)-(all|science|arts|commerce)(?:-([a-z]+)(?:-([A-Za-z0-9_]+))?)?$/);
  if (m && m[1] === me.class) {
    const [, cls, stream, sid, id] = m;
    const mine = myStream();
    const ok = mine ? stream === mine : hasStreams(cls) && stream !== "all";
    if (ok) {
      if (sid && id) return chapterView(cls, stream, sid, id);
      if (sid) return chapterListView(cls, stream, sid);
      if (!mine) return subjectsView(cls, stream);
    }
  }
  if (h !== "#home") history.replaceState(null, "", "#home");
  homeView();
}

window.addEventListener("hashchange", route);
// सीधे चैप्टर खोलने पर (resume/खोज) पहले विषय वाला पन्ना history में, ताकि Back वहीं जाए
app.addEventListener("click", deepLink);
document.addEventListener("fullscreenchange", () => {
  if (!document.fullscreenElement && screen.orientation && screen.orientation.unlock) try { screen.orientation.unlock(); } catch {}
});

(async () => {
  try { me = await S.restoreStudent(); } catch (e) { console.error(e); me = null; }
  if (me) setupHistory();
  route();
  if (window.__bootDone) window.__bootDone();
})();

// नीचे स्क्रॉल करने पर ऊपर की पट्टी धीरे-धीरे छिप जाती है, ऊपर स्क्रॉल करने पर धीरे-धीरे लौट आती है
(() => {
  let last = window.scrollY, tick = false;
  window.addEventListener("scroll", () => {
    if (tick) return; tick = true;
    requestAnimationFrame(() => {
      const y = window.scrollY, d = y - last;
      if (y <= 12 || d < -6) document.body.classList.remove("hdr-hide");
      else if (d > 6 && y > 90) document.body.classList.add("hdr-hide");
      if (Math.abs(d) > 6 || y <= 12) last = y;
      tick = false;
    });
  }, { passive: true });
})();
