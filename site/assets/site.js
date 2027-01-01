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
})();