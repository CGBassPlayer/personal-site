(function () {
  var bar = document.querySelector(".show-filters");
  if (!bar) return;
  var chips = bar.querySelectorAll("[data-filter]");
  var cards = document.querySelectorAll(".show-card");
  var years = document.querySelectorAll(".show-year");

  function apply(role) {
    chips.forEach(function (c) {
      c.setAttribute("aria-pressed", String(c.dataset.filter === role));
    });
    cards.forEach(function (card) {
      card.hidden = role !== "all" && card.dataset.roles.split(" ").indexOf(role) < 0;
    });
    years.forEach(function (y) {
      y.hidden = !y.querySelector(".show-card:not([hidden])");
    });
  }

  bar.addEventListener("click", function (e) {
    var chip = e.target.closest("[data-filter]");
    if (chip) apply(chip.dataset.filter);
  });
  bar.hidden = false;
})();
