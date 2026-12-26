/* Miles Café & Co. site behaviour.
   1. Parallax: photo frames, the drinks row and the hero landscape layers.
   2. Small things: mobile nav, menu filter, quote form embed.
   Everything motion-related turns off under prefers-reduced-motion. */
{
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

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
    for (const f of frames) { f.box.__item = f; io.observe(f.box); }
    for (const d of drinkRows) { d.el.__item = d; io.observe(d.el); }
  }

  function frame() {
    queued = false;
    const vh = window.innerHeight || 1;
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
  window.addEventListener("resize", queue);
  queue();

  /* ---------- corners reel ----------
     One row is lit at a time. With a mouse, the row under the pointer lights
     up and a small dot follows the pointer. On touch screens, the row nearest
     the middle of the screen lights up as you scroll, and a tap picks a row. */
  for (const reel of document.querySelectorAll(".reel")) {
    const rows = [...reel.children];
    const light = (li) => {
      for (const r of rows) {
        const on = r === li;
        r.classList.toggle("on", on);
        r.querySelector("button").setAttribute("aria-expanded", String(on));
      }
    };
    for (const li of rows) {
      const b = li.querySelector("button");
      b.addEventListener("click", () => light(li));
      b.addEventListener("focus", () => light(li));
    }
    const fine = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
    const band = reel.closest(".band");
    const dot = band && band.querySelector(".reel-dot");
    for (const li of rows) li.addEventListener("pointerenter", (e) => { if (e.pointerType === "mouse") light(li); });
    if (dot && !reduce) {
      band.addEventListener("pointermove", (e) => {
        if (e.pointerType !== "mouse") return;
        const r = band.getBoundingClientRect();
        dot.style.transform = `translate3d(${(e.clientX - r.left).toFixed(0)}px, ${(e.clientY - r.top).toFixed(0)}px, 0)`;
        dot.classList.add("show");
        dot.classList.toggle("over", !!e.target.closest(".reel li.on"));
      });
      band.addEventListener("pointerleave", () => dot.classList.remove("show"));
    }
    if (!fine && "IntersectionObserver" in window) {
      const mid = new IntersectionObserver((entries) => {
        for (const e of entries) if (e.isIntersecting) light(e.target);
      }, { rootMargin: "-45% 0px -45% 0px" });
      for (const li of rows) mid.observe(li);
    }
  }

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
