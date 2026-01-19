document.addEventListener("DOMContentLoaded", function () {
  const form = document.getElementById("planner-form");
  const outputBox = document.getElementById("output");
  const downloadBtn = document.getElementById("download-btn");

  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    // Collect inputs
    const age = document.getElementById("age").value;
    const workType = document.getElementById("work-type").value;
    const currency = document.getElementById("currency").value;
    const income = document.getElementById("income").value;
    const risk = document.getElementById("risk").value;

    const goals = Array.from(document.querySelectorAll('input[name="goals"]:checked'))
                      .map(goal => goal.value);

    const userData = {
      age: parseInt(age),
      work_type: workType,
      currency: currency,
      income: parseFloat(income),
      risk: risk,
      goals: goals
    };

    // Send to backend
    try {
      console.log("Submitting data:", userData);
      const response = await fetch("/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(userData)
      });

      if (!response.ok) {
        throw new Error("Server response not OK");
      }

      const result = await response.json();

      // Show the result
      outputBox.innerHTML = `<h2>Your Personalized Financial Plan</h2>${result.plan}`;
      outputBox.style.display = "block";
      downloadBtn.style.display = "inline-block";

    } catch (err) {
      outputBox.innerHTML = `<p style="color: red;">An error occurred. Please try again later.</p>`;
      outputBox.style.display = "block";
      console.error("Error:", err);
    }
  });

  // Basic HTML download as .html (PDF later optional)
  downloadBtn.addEventListener("click", function () {
    const content = document.getElementById("output").innerHTML;
    const blob = new Blob([content], { type: "text/html" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "financial_plan.html";
    link.click();
  });
});
