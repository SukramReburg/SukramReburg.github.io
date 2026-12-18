const navigation = document.querySelector("#primary-navigation");
const menuButton = document.querySelector(".mobile-toggle");
const researchMenu = document.querySelector(".research-menu");
const researchSummary = researchMenu.querySelector("summary");
const mobileLayout = window.matchMedia("(max-width: 680px)");

function setMobileMenu(open) {
  navigation.hidden = !open;
  menuButton.setAttribute("aria-expanded", String(open));
  menuButton.setAttribute("aria-label", open ? "Close navigation" : "Open navigation");
  researchMenu.open = open;
}

function syncLayout() {
  menuButton.hidden = !mobileLayout.matches;
  if (mobileLayout.matches) {
    setMobileMenu(false);
  } else {
    navigation.hidden = false;
    researchMenu.open = false;
  }
}

menuButton.addEventListener("click", () => {
  setMobileMenu(navigation.hidden);
});

navigation.addEventListener("click", (event) => {
  if (!event.target.closest("a")) return;
  if (mobileLayout.matches) setMobileMenu(false);
  else researchMenu.open = false;
});

document.addEventListener("click", (event) => {
  if (!researchMenu.contains(event.target) && !menuButton.contains(event.target)) {
    if (!mobileLayout.matches) researchMenu.open = false;
  }
  if (mobileLayout.matches && !navigation.contains(event.target) && !menuButton.contains(event.target)) {
    setMobileMenu(false);
  }
});

document.addEventListener("keydown", (event) => {
  if (event.key !== "Escape") return;
  if (mobileLayout.matches && !navigation.hidden) {
    setMobileMenu(false);
    menuButton.focus();
  } else if (researchMenu.open) {
    researchMenu.open = false;
    researchSummary.focus();
  }
});

researchMenu.addEventListener("focusout", (event) => {
  if (!mobileLayout.matches && !researchMenu.contains(event.relatedTarget)) {
    researchMenu.open = false;
  }
});

mobileLayout.addEventListener("change", syncLayout);
syncLayout();
