// Scroll reveal: marks .reveal elements visible as they enter the viewport.
// How strong the effect is comes from --reveal (scroll_reveal_strength gene).
document.documentElement.classList.add("js");
const io = new IntersectionObserver((entries) => {
  for (const e of entries) {
    if (e.isIntersecting) {
      e.target.classList.add("is-visible");
      io.unobserve(e.target);
    }
  }
}, { threshold: 0.15 });
document.querySelectorAll(".reveal").forEach((el) => io.observe(el));
