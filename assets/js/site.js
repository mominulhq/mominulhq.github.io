// Copy buttons for BibTeX entries and the email address.
document.querySelectorAll(".copy").forEach((button) => {
  const label = button.textContent;
  button.setAttribute("aria-live", "polite");
  button.addEventListener("click", async () => {
    const text = button.dataset.copyText ?? document.getElementById(button.dataset.copy).textContent;
    try {
      await navigator.clipboard.writeText(text);
      button.textContent = "Copied";
    } catch {
      button.textContent = "Copy failed";
    }
    setTimeout(() => { button.textContent = label; }, 1800);
  });
});

// These sections moved to their own pages; keep old deep links working.
const moved = {
  "/research.html#publications": "/publications.html",
  "/cv.html#contact": "/contact.html",
  "/cv.html#mentorship": "/contact.html#mentorship",
};
const target = moved[location.pathname + location.hash];
if (target) location.replace(target);
