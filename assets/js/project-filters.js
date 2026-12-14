document.addEventListener("DOMContentLoaded", () => {
  const buttons = document.querySelectorAll("[data-filter]");
  const cards = document.querySelectorAll(".project-card[data-category]");
  const count = document.getElementById("project-count");
  buttons.forEach((button) =>
    button.addEventListener("click", () => {
      const filter = button.dataset.filter;
      let visible = 0;
      buttons.forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
      cards.forEach((card) => {
        card.hidden = filter !== "all" && !card.dataset.category.split(/\s+/).includes(filter);
        if (!card.hidden) visible++;
      });
      count.textContent = `${visible} ${visible === 1 ? "project" : "projects"}`;
    })
  );
});
