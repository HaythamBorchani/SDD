// Keyboard/click navigation for the 1280×720 slide decks; the slide index lives in the URL hash.
(function () {
  const slides = Array.from(document.querySelectorAll(".slide"));
  const counter = document.querySelector(".counter");
  let current = 0;

  function fit() {
    const scale = Math.min(window.innerWidth / 1280, window.innerHeight / 720) * 0.96;
    slides.forEach((s) => { s.style.transform = `translate(-50%, -50%) scale(${scale})`; });
  }

  function show(i) {
    current = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach((s, k) => s.classList.toggle("active", k === current));
    if (counter) counter.textContent = `${current + 1} / ${slides.length}`;
    history.replaceState(null, "", `#${current + 1}`);
  }

  document.addEventListener("keydown", (e) => {
    if (["ArrowRight", "ArrowDown", "PageDown", " ", "Enter"].includes(e.key)) { e.preventDefault(); show(current + 1); }
    else if (["ArrowLeft", "ArrowUp", "PageUp", "Backspace"].includes(e.key)) { e.preventDefault(); show(current - 1); }
    else if (e.key === "Home") show(0);
    else if (e.key === "End") show(slides.length - 1);
    else if (e.key === "p" || e.key === "P") window.print();
  });
  document.addEventListener("click", (e) => {
    if (e.target.closest("a")) return;
    show(e.clientX > window.innerWidth / 3 ? current + 1 : current - 1);
  });
  window.addEventListener("resize", fit);

  fit();
  show((parseInt(location.hash.slice(1), 10) || 1) - 1);
})();
