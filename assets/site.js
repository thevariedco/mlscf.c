/* Miles Café & Co. site behaviour.
   1. Coded slice type: every .statement gets a stack of hard-edged color
      slices (layered text-shadows) in brand hues, with a thin contour line
      between slices. The stack's angle follows the band's scroll position,
      and it builds up as the band comes into view.
   2. Parallax: photo frames, the drinks row and the hero landscape layers.
   3. Small things: mobile nav, menu filter, quote form embed.
   Everything motion-related turns off under prefers-reduced-motion. */
{
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  /* ---------- palettes for the slice stacks, by band ---------- */
  const SLICES = {
    cream:  { steps: ["#e35d1e", "#ec8f4c", "#3394b0", "#023f57"], line: "#0a0a0a" },
    card:   { steps: ["#e35d1e", "#ec8f4c", "#3394b0", "#023f57"], line: "#0a0a0a" },
    azure:  { steps: ["#e35d1e", "#ec8f4c", "#3394b0"], line: "#01212e" },
    green:  { steps: ["#ec8f4c", "#e35d1e", "#19514a"], line: "#16301f" },
    orange: { steps: ["#ec8f4c", "#a43424", "#023f57"], line: "#0a0a0a" },
    teal:   { steps: ["#7bcfcf", "#ec8f4c", "#023f57"], line: "#0a0a0a" },
    honey:  { steps: ["#e35d1e", "#a43424", "#023f57"], line: "#0a0a0a" },
  };

  const statements = [...document.querySelectorAll(".statement")].map((el) => {
    const band = el.closest("[data-tone]");
    const tone = band ? band.dataset.tone : "cream";
    return { el, pal: SLICES[tone] || SLICES.cream, key: "", visible: true };
  });

  function shadowFor(st, angle, amount) {
    const fs = parseFloat(getComputedStyle(st.el).fontSize) || 64;
    const small = window.innerWidth < 760;
    const depth = fs * (small ? 0.1 : 0.13) * amount;
    if (depth < 0.5) return "none";
    const n = clamp(Math.round(depth / 1.7), 3, small ? 12 : 22);
    const s = depth / n;
    const edge = s > 1.25 ? Math.min(1.1, s * 0.5) : 0;
    const dx = Math.cos(angle), dy = Math.sin(angle);
    const steps = st.pal.steps;
    const out = [];
    for (let i = 1; i <= n; i++) {
      const c = steps[Math.min(steps.length - 1, Math.floor(((i - 1) / n) * steps.length))];
      const d = i * s;
      out.push(`${(dx * d).toFixed(2)}px ${(dy * d).toFixed(2)}px 0 ${c}`);
      if (edge) out.push(`${(dx * (d + edge)).toFixed(2)}px ${(dy * (d + edge)).toFixed(2)}px 0 ${st.pal.line}`);
    }
    return out.join(",");
  }

  function paintStatement(st, vh) {
    let angle = Math.PI / 2 + 0.5, amount = 1;
    if (!reduce) {
      const r = st.el.getBoundingClientRect();
      const p = clamp((r.top + r.height / 2 - vh / 2) / vh, -1, 1);
      angle = Math.PI / 2 + p * 0.95;
      amount = clamp((vh - r.top) / (vh * 0.55), 0, 1);
      amount = amount * amount * (3 - 2 * amount);
    }
    const key = `${(angle / 0.025) | 0}:${Math.round(amount * 20)}:${window.innerWidth}`;
    if (key === st.key) return;
    st.key = key;
    st.el.style.textShadow = shadowFor(st, angle, amount);
  }

  /* ---------- parallax targets ---------- */
  const frames = [...document.querySelectorAll(".frame img")].map((img) => ({ img, box: img.parentElement, visible: true }));
  const drinkRows = [...document.querySelectorAll(".drinks")].map((el) => ({ el, visible: true }));
  const hero = document.querySelector(".land");
  const layers = hero ? [...hero.querySelectorAll("[data-speed]")].map((el) => ({ el, speed: parseFloat(el.dataset.speed) })) : [];

  let queued = false;
  const queue = () => { if (!queued) { queued = true; requestAnimationFrame(frame); } };

  /* only work on what is on screen */
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver((entries) => {
      let woke = false;
      for (const e of entries) if (e.target.__item) { e.target.__item.visible = e.isIntersecting; if (e.isIntersecting) woke = true; }
      if (woke) queue();
    }, { rootMargin: "20% 0px" });
    for (const st of statements) { st.el.__item = st; io.observe(st.el); }
    for (const f of frames) { f.box.__item = f; io.observe(f.box); }
    for (const d of drinkRows) { d.el.__item = d; io.observe(d.el); }
  }

  function frame() {
    queued = false;
    const vh = window.innerHeight || 1;
    for (const st of statements) if (st.visible) paintStatement(st, vh);
    if (reduce) return;
    for (const f of frames) {
      if (!f.visible) continue;
      const r = f.box.getBoundingClientRect();
      const p = clamp((r.top + r.height / 2 - vh / 2) / vh, -1, 1);
      f.img.style.transform = `translate3d(0, ${(p * -7).toFixed(2)}%, 0)`;
    }
    for (const d of drinkRows) {
      if (!d.visible) continue;
      const r = d.el.getBoundingClientRect();
      const p = clamp((r.top + r.height / 2 - vh / 2) / vh, -1, 1);
      d.el.style.setProperty("--lift", `${(p * 48).toFixed(1)}px`);
    }
    if (hero) {
      const y = window.scrollY;
      if (y < vh * 1.5) for (const l of layers) l.el.style.transform = `translate3d(0, ${(y * l.speed).toFixed(1)}px, 0)`;
    }
  }
  window.addEventListener("scroll", queue, { passive: true });
  window.addEventListener("resize", () => { for (const st of statements) st.key = ""; queue(); });
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(() => { for (const st of statements) st.key = ""; queue(); });
  queue();

  /* ---------- mobile nav ---------- */
  const nav = document.querySelector(".nav");
  const toggle = nav && nav.querySelector(".menu-toggle");
  if (toggle) {
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("open")) { nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false"); toggle.focus(); }
    });
  }

  /* ---------- menu filter ---------- */
  const tabs = document.querySelector(".tabs");
  if (tabs) {
    const rows = [...document.querySelectorAll(".menu-list li")];
    const count = document.getElementById("menu-count");
    tabs.addEventListener("click", (e) => {
      const b = e.target.closest("button");
      if (!b) return;
      for (const t of tabs.querySelectorAll("button")) t.setAttribute("aria-pressed", String(t === b));
      const cat = b.dataset.cat;
      let shown = 0;
      for (const r of rows) { const on = cat === "all" || r.dataset.cat === cat; r.hidden = !on; if (on) shown++; }
      if (count) count.textContent = `${shown} ${shown === 1 ? "item" : "items"} shown`;
    });
  }

  /* ---------- quote form embed ---------- */
  for (const host of document.querySelectorAll("[data-quote-form]")) {
    const s = document.createElement("script");
    s.setAttribute("form-id", host.dataset.quoteForm);
    s.src = "https://app.flashquotes.com/embed.js";
    s.async = true;
    s.onerror = () => { host.dataset.failed = "1"; };
    host.appendChild(s);
  }
}
