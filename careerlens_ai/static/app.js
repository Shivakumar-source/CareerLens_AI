const form = document.getElementById("careerForm");
const welcome = document.getElementById("welcome");
const loading = document.getElementById("loading");
const result = document.getElementById("result");
const errorBox = document.getElementById("error");
const answerBox = document.getElementById("answer");
const citationsBox = document.getElementById("citations");
const submitBtn = document.getElementById("submitBtn");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  welcome.classList.add("d-none");
  result.classList.add("d-none");
  errorBox.classList.add("d-none");
  loading.classList.remove("d-none");
  submitBtn.disabled = true;

  const payload = {
    role: document.getElementById("role").value.trim(),
    skills: document.getElementById("skills").value.trim(),
    location: document.getElementById("location").value.trim(),
    experience: document.getElementById("experience").value
  };

  try {
    const response = await fetch("/api/analyze", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "Unable to complete the analysis.");

    answerBox.textContent = data.answer || "No answer returned.";
    document.getElementById("modeTag").textContent =
      data.demo ? "DEMO MODE · API KEY NOT SET" : "LIVE YOU.COM RESULTS";

    citationsBox.replaceChildren();
    const citations = data.citations || [];
    if (!citations.length) {
      const note = document.createElement("p");
      note.className = "text-secondary";
      note.textContent = data.demo
        ? "No live citations in demo mode. Add your You.com API key to enable web research."
        : "No citations were returned for this response.";
      citationsBox.appendChild(note);
    } else {
      citations.forEach((citation, index) => {
        const item = document.createElement("div");
        item.className = "citation-item";
        const link = document.createElement("a");
        link.href = citation.source;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.textContent = `[${index + 1}] ${citation.source}`;
        item.appendChild(link);
        (citation.excerpts || []).forEach(excerpt => {
          const p = document.createElement("p");
          p.className = "small text-secondary mt-2 mb-0";
          p.textContent = excerpt;
          item.appendChild(p);
        });
        citationsBox.appendChild(item);
      });
    }
    result.classList.remove("d-none");
  } catch (err) {
    errorBox.textContent = err.message;
    errorBox.classList.remove("d-none");
  } finally {
    loading.classList.add("d-none");
    submitBtn.disabled = false;
  }
});
