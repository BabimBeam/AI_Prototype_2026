// ===========================================================
// ChayadaCV - interactions (JavaScript)
// ===========================================================
document.addEventListener("DOMContentLoaded", () => {
  const $ = (sel, root = document) => root.querySelector(sel);
  const $$ = (sel, root = document) => Array.from(root.querySelectorAll(sel));

  // ---------- Toast message ----------
  const toast = $("#toast");
  let toastTimer;
  function showToast(msg) {
    toast.textContent = msg;
    toast.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.classList.remove("show"), 2500);
  }

  // ---------- Year in footer ----------
  $("#year").textContent = new Date().getFullYear();

  // ---------- Dark mode (remember choice) ----------
  try {
    if (localStorage.getItem("cv-theme") === "dark") document.body.classList.add("dark");
  } catch (e) {}
  $("#themeToggle").addEventListener("click", () => {
    document.body.classList.toggle("dark");
    const dark = document.body.classList.contains("dark");
    try { localStorage.setItem("cv-theme", dark ? "dark" : "light"); } catch (e) {}
    showToast(dark ? "Dark mode on" : "Light mode on");
  });

  // ---------- About: see more / see less ----------
  const aboutText = $("#aboutText");
  const aboutToggle = $("#aboutToggle");
  aboutToggle.addEventListener("click", () => {
    const clamped = aboutText.classList.toggle("clamp");
    aboutToggle.textContent = clamped ? "...see more" : "see less";
  });

  // ---------- Contact info modal ----------
  const modal = $("#contactModal");
  const openModal = (e) => { e.preventDefault(); modal.classList.add("open"); modal.setAttribute("aria-hidden", "false"); };
  const closeModal = () => { modal.classList.remove("open"); modal.setAttribute("aria-hidden", "true"); };
  $$(".js-contact").forEach((el) => el.addEventListener("click", openModal));
  $("#modalClose").addEventListener("click", closeModal);
  modal.addEventListener("click", (e) => { if (e.target === modal) closeModal(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModal(); });

  // ---------- Copy helpers ----------
  async function copyText(text, okMsg) {
    try {
      await navigator.clipboard.writeText(text);
      showToast(okMsg);
    } catch (e) {
      showToast("Copy failed: " + text);
    }
  }
  $("#copyEmailBtn").addEventListener("click", () => copyText($("#emailText").textContent.trim(), "Email copied"));
  $("#copyUrlBtn").addEventListener("click", () => copyText(window.location.href.split("#")[0], "Profile link copied"));

  // ---------- Connect & Follow ----------
  let connected = false;
  $$(".js-connect").forEach((btn) =>
    btn.addEventListener("click", () => {
      connected = !connected;
      $$(".js-connect").forEach((b) => {
        b.textContent = connected ? "✓ Pending" : "+ Connect";
        b.classList.toggle("done", connected);
      });
      showToast(connected ? "Invitation sent to Chayada" : "Invitation withdrawn");
    })
  );

  const followBtn = $("#followBtn");
  const followerCount = $("#followerCount");
  let following = false;
  followBtn.addEventListener("click", () => {
    following = !following;
    const n = parseInt(followerCount.textContent, 10);
    followerCount.textContent = following ? n + 1 : n - 1;
    followBtn.textContent = following ? "✓ Following" : "+ Follow";
    showToast(following ? "You are now following Chayada" : "Unfollowed");
  });

  // ---------- Print / Save as PDF ----------
  $("#printBtn").addEventListener("click", () => window.print());

  // ---------- Skills: endorse & show all ----------
  $$(".endorse-btn").forEach((btn) =>
    btn.addEventListener("click", () => {
      const countEl = $(".endorse-count", btn.closest(".skill"));
      const endorsed = btn.classList.toggle("done");
      countEl.textContent = parseInt(countEl.textContent, 10) + (endorsed ? 1 : -1);
      btn.textContent = endorsed ? "✓ Endorsed" : "Endorse";
    })
  );

  const skillList = $("#skillList");
  const skillsToggle = $("#skillsToggle");
  const totalSkills = $$(".skill", skillList).length;
  if (totalSkills <= 4) skillsToggle.style.display = "none";
  skillsToggle.addEventListener("click", () => {
    const expanded = skillList.classList.toggle("expanded");
    skillsToggle.innerHTML = expanded ? "Show less &uarr;" : `Show all ${totalSkills} skills &rarr;`;
    animateBars();
  });

  // ---------- Animate skill bars & counters when visible ----------
  function animateBars() {
    $$(".bar").forEach((bar) => {
      if (bar.offsetParent !== null) bar.classList.add("animate");
    });
  }

  function animateCounter(el) {
    const target = parseInt(el.dataset.target, 10);
    const start = performance.now();
    const dur = 1200;
    function step(now) {
      const p = Math.min((now - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))).toLocaleString();
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  const io = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      if (entry.target.classList.contains("counter")) animateCounter(entry.target);
      if (entry.target.id === "skills") animateBars();
      io.unobserve(entry.target);
    });
  }, { threshold: 0.3 });
  $$(".counter").forEach((c) => io.observe(c));
  io.observe($("#skills"));

  // ---------- Sticky mini header ----------
  const sticky = $("#stickyHeader");
  const profileCard = $(".profile-card");
  window.addEventListener("scroll", () => {
    const limit = profileCard.offsetTop + profileCard.offsetHeight - 60;
    sticky.classList.toggle("show", window.scrollY > limit);
  }, { passive: true });

  // ---------- Highlight current section in nav ----------
  const sections = $$("main section[id]");
  const navLinks = $$('.nav-links a[href^="#"], .quick-nav a');
  const navIO = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      const id = "#" + entry.target.id;
      navLinks.forEach((a) => {
        const on = a.getAttribute("href") === id;
        a.classList.toggle(a.classList.contains("nav-item") ? "active" : "current", on);
      });
    });
  }, { rootMargin: "-40% 0px -55% 0px" });
  sections.forEach((s) => navIO.observe(s));

  // ---------- Search: highlight matching items ----------
  const searchInput = $("#searchInput");
  const items = $$(".searchable");
  searchInput.addEventListener("input", () => {
    const q = searchInput.value.trim().toLowerCase();
    if (q && !skillList.classList.contains("expanded")) skillList.classList.add("expanded");
    let first = null;
    items.forEach((el) => {
      const hit = q && el.textContent.toLowerCase().includes(q);
      el.classList.toggle("match", !!hit);
      el.classList.toggle("dim", !!q && !hit);
      if (hit && !first) first = el;
    });
    if (first) first.scrollIntoView({ behavior: "smooth", block: "center" });
  });
  searchInput.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { searchInput.value = ""; searchInput.dispatchEvent(new Event("input")); }
  });
});
