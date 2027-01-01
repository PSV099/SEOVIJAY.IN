(() => {
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".primary-nav");
  if (!toggle || !nav) return;

  const closeMenu = (returnFocus = false) => {
    nav.classList.remove("is-open");
    toggle.setAttribute("aria-expanded", "false");
    toggle.setAttribute("aria-label", "Open navigation");
    document.body.classList.remove("menu-open");
    if (returnFocus) toggle.focus();
  };

  toggle.addEventListener("click", () => {
    const opening = toggle.getAttribute("aria-expanded") !== "true";
    toggle.setAttribute("aria-expanded", String(opening));
    toggle.setAttribute("aria-label", opening ? "Close navigation" : "Open navigation");
    nav.classList.toggle("is-open", opening);
    document.body.classList.toggle("menu-open", opening);
    if (opening) nav.querySelector("a, summary")?.focus();
  });

  nav.addEventListener("click", event => {
    if (event.target.closest("a") && window.matchMedia("(max-width: 1080px)").matches) closeMenu();
  });

  document.addEventListener("keydown", event => {
    if (event.key === "Escape") {
      nav.querySelectorAll("details[open]").forEach(item => item.removeAttribute("open"));
      if (toggle.getAttribute("aria-expanded") === "true") closeMenu(true);
    }
  });

  document.addEventListener("click", event => {
    if (toggle.getAttribute("aria-expanded") === "true" && !nav.contains(event.target) && !toggle.contains(event.target)) closeMenu();
  });

  if (!window.matchMedia("(prefers-reduced-motion: reduce)").matches && "IntersectionObserver" in window) {
    const revealItems = document.querySelectorAll(
      "main > section:not(.hero), .detail-card, .service-index li, .work-options a, .resource-list article, .industry-notes li, .plain-list > a, .process-line li"
    );
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });

    revealItems.forEach((item, index) => {
      item.classList.add("motion-in");
      item.style.setProperty("--motion-index", String(index % 4));
      observer.observe(item);
    });
    document.body.classList.add("motion-ready");
  }
})();