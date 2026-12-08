const languages = document.querySelector(".langs");
const currentLanguage = document.documentElement.lang;
const preference = "bg-lab-language";
const languageLinks = [...languages.querySelectorAll("a")];

function syncLanguageLinks() {
  for (const link of languageLinks) link.hash = location.hash;
}

syncLanguageLinks();
window.addEventListener("hashchange", syncLanguageLinks);

try {
  const saved = localStorage.getItem(preference);
  const alternate = languageLinks.find(link => link.hreflang === saved);
  if (alternate && saved !== currentLanguage) {
    location.replace(alternate.href);
  }
} catch {
  // Language links also work when browser storage is unavailable.
}

languages.addEventListener("click", event => {
  const link = event.target.closest("a");
  if (!link) return;
  try {
    localStorage.setItem(preference, link.hreflang);
  } catch {
    // Follow the link normally.
  }
});

const viewer = document.querySelector("#viewer");
const pixButton = document.querySelector("[data-pix-copy]");
if (pixButton && navigator.clipboard) {
  pixButton.hidden = false;
  pixButton.addEventListener("click", async () => {
    const panel = pixButton.closest("details");
    const status = panel.querySelector('[role="status"]');
    try {
      await navigator.clipboard.writeText(panel.querySelector("code").textContent);
      status.textContent = pixButton.dataset.done;
    } catch {
      status.textContent = pixButton.dataset.manual;
    }
  });
}
document.addEventListener("click", event => {
  const link = event.target.closest("a.shot");
  if (!link || !viewer.showModal) return;
  event.preventDefault();
  const image = viewer.querySelector("img");
  image.src = link.href;
  image.alt = link.querySelector("img").alt;
  viewer.showModal();
});
viewer.addEventListener("click", event => {
  if (event.target === viewer) viewer.close();
});

const motionPreference = matchMedia("(prefers-reduced-motion: reduce)");
const wavePanels = document.querySelectorAll(".featured, .detail-hero");
function pulse(panel) {
  if (!motionPreference.matches) panel.classList.add("is-playing");
}

for (const panel of wavePanels) {
  panel.addEventListener("animationend", () => panel.classList.remove("is-playing"));
  panel.addEventListener("pointerenter", () => pulse(panel));
  panel.addEventListener("focusin", () => pulse(panel));
  panel.addEventListener("pointerdown", () => pulse(panel), { passive: true });
}
if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        pulse(entry.target);
        observer.unobserve(entry.target);
      }
    }
  }, { threshold: 0.3 });
  wavePanels.forEach(panel => observer.observe(panel));
}
