// Reusable multiple-choice quiz component.
// Markup:
//   <ol class="quiz">
//     <li data-answer="O(n)" data-why="Explanation shown after answering.">
//       <p>Question text</p>
//       <div class="opts"><button>O(1)</button><button>O(n)</button>...</div>
//     </li>
//   </ol>
//   <p class="score"></p>
// Options are shuffled on load so position never hints at the answer.
(function () {
  function shuffle(el) {
    const kids = Array.from(el.children);
    for (let i = kids.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [kids[i], kids[j]] = [kids[j], kids[i]];
    }
    kids.forEach((k) => el.appendChild(k));
  }

  document.querySelectorAll(".quiz").forEach((quiz) => {
    const items = Array.from(quiz.querySelectorAll(":scope > li"));
    const scoreEl = quiz.nextElementSibling?.classList.contains("score") ? quiz.nextElementSibling : null;
    let answered = 0, correct = 0;

    items.forEach((li) => {
      const opts = li.querySelector(".opts");
      shuffle(opts);
      opts.querySelectorAll("button").forEach((btn) => {
        btn.type = "button";
        btn.addEventListener("click", () => {
          const ok = btn.textContent.trim() === li.dataset.answer;
          btn.classList.add(ok ? "right" : "wrong");
          if (!ok) {
            opts.querySelectorAll("button").forEach((b) => {
              if (b.textContent.trim() === li.dataset.answer) b.classList.add("right");
            });
          }
          opts.querySelectorAll("button").forEach((b) => (b.disabled = true));
          const why = document.createElement("p");
          why.className = "why";
          why.textContent = (ok ? "Correct. " : "Not quite. ") + (li.dataset.why || "");
          li.appendChild(why);
          answered++; if (ok) correct++;
          if (scoreEl) scoreEl.textContent = `${correct} / ${answered} correct` +
            (answered === items.length ? " · reload to reshuffle and retry tomorrow" : "");
        });
      });
    });
  });
})();
