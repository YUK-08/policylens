// Loading state on submit, plus quick checks before anything is sent.
document.querySelectorAll("form[data-wait]").forEach(function (form) {
  var button = form.querySelector("button");
  var label = button.textContent;
  var file = form.querySelector("input[type=file]");
  var question = form.querySelector("input[name=question]");

  [file, question].forEach(function (field) {
    if (field) field.addEventListener("input", function () { field.setCustomValidity(""); });
  });

  form.addEventListener("submit", function (event) {
    var problem = null;
    if (question && !question.value.trim()) problem = [question, "Please type a question."];
    if (file && file.files[0] && file.files[0].size > 10 * 1024 * 1024) {
      problem = [file, "That file is too big. The limit is 10 MB."];
    }
    if (problem) {
      event.preventDefault();
      problem[0].setCustomValidity(problem[1]);
      problem[0].reportValidity();
      return;
    }
    button.disabled = true;
    button.textContent = button.dataset.wait || form.dataset.wait;
    button.classList.add("loading");
  });

  // Reset the button if the user comes back with the browser's Back button.
  window.addEventListener("pageshow", function () {
    button.disabled = false;
    button.textContent = label;
    button.classList.remove("loading");
  });
});
