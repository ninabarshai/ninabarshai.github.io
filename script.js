// Small interactions for nina.barshai.com: theme toggle, filters, photo viewer, scroll reveals, counters, copy email.
document.documentElement.classList.add("js");

document.addEventListener("DOMContentLoaded", () => {
  // Light / dark mode
  const root = document.documentElement;
  document.querySelector(".theme-toggle")?.addEventListener("click", () => {
    const dark = root.dataset.theme ? root.dataset.theme === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("theme", root.dataset.theme); } catch (e) {}
  });

  // Filter chips: show only items whose data-tag matches
  document.querySelectorAll(".chips").forEach(group => {
    const target = group.parentElement.querySelector("[data-filterable]");
    group.addEventListener("click", e => {
      const chip = e.target.closest(".chip");
      if (!chip || !target) return;
      group.querySelectorAll(".chip").forEach(c => c.setAttribute("aria-pressed", c === chip));
      const f = chip.dataset.filter;
      [...target.children].forEach(el => { el.hidden = f !== "all" && el.dataset.tag !== f; });
    });
  });

  // Photo slots: mark empty ones (in case the image failed before this script ran)
  document.querySelectorAll(".ph img").forEach(img => {
    if (img.complete && img.naturalWidth === 0) img.closest(".ph").classList.add("empty");
  });

  // Photo viewer
  const lb = document.querySelector(".lightbox");
  let list = [], idx = 0;
  const show = i => {
    idx = (i + list.length) % list.length;
    const img = list[idx].querySelector("img");
    lb.querySelector("img").src = img.src;
    lb.querySelector("img").alt = img.alt;
    lb.querySelector("figcaption").textContent = list[idx].querySelector("figcaption")?.textContent || "";
    const many = list.length > 1;
    lb.querySelector(".lb-prev").hidden = lb.querySelector(".lb-next").hidden = !many;
  };
  document.addEventListener("click", e => {
    const btn = e.target.closest(".ph-open");
    if (!btn || !lb) return;
    const fig = btn.closest(".ph");
    if (fig.classList.contains("empty")) return;
    const gallery = fig.closest("[data-gallery]") || fig.parentElement;
    list = [...gallery.querySelectorAll(".ph:not(.empty)")].filter(f => !f.hidden);
    show(list.indexOf(fig));
    lb.showModal();
  });
  if (lb) {
    lb.querySelector(".lb-prev").onclick = () => show(idx - 1);
    lb.querySelector(".lb-next").onclick = () => show(idx + 1);
    lb.querySelector(".lb-close").onclick = () => lb.close();
    lb.addEventListener("click", e => { if (e.target === lb || e.target.tagName === "FIGURE") lb.close(); });
    lb.addEventListener("keydown", e => {
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
  }

  // Reveal cards as they scroll into view, and count up the numbers
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll(".band .card, .ph, .stat").forEach(el => el.classList.add("reveal"));
  const count = el => {
    const n = +el.dataset.count, t0 = performance.now();
    const step = t => { const p = Math.min((t - t0) / 900, 1); el.textContent = Math.round(n * p); if (p < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step);
  };
  const io = "IntersectionObserver" in window && new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return;
    en.target.classList.add("in");
    const num = en.target.querySelector("[data-count]");
    if (num && !reduce) count(num);
    io.unobserve(en.target);
  }), { threshold: 0.12 });
  document.querySelectorAll(".reveal").forEach(el => io ? io.observe(el) : el.classList.add("in"));

  // Copy email
  document.querySelectorAll("[data-copy]").forEach(b => b.addEventListener("click", async () => {
    try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = "Copied!"; }
    catch (e) { location.href = "mailto:" + b.dataset.copy; }
    setTimeout(() => (b.textContent = "Copy email"), 1800);
  }));
});
