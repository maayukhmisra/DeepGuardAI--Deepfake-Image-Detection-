const fileInput = document.getElementById("fileInput");
const preview = document.getElementById("preview");
const uploadForm = document.getElementById("uploadForm");
const resultBox = document.getElementById("resultBox");
const resultBadge = document.getElementById("resultBadge");
const confidenceText = document.getElementById("confidenceText");

fileInput.addEventListener("change", function () {
    const file = this.files[0];

    if (file) {
        preview.src = URL.createObjectURL(file);
        preview.style.display = "block";
    }
});

uploadForm.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    resultBadge.textContent = "Checking...";
    resultBadge.className = "badge";
    confidenceText.textContent = "";
    resultBox.classList.remove("hidden");

    try {
        const response = await fetch("/predict", {
            method: "POST",
            body: formData
        });

        const data = await response.json();

        const result = data.result || data.prediction;
        const confidence = data.confidence;

        resultBadge.textContent = result;

        if (result.toLowerCase() === "real") {
            resultBadge.className = "badge real";
        } else {
            resultBadge.className = "badge fake";
        }

        confidenceText.textContent = "Confidence: " + confidence + "%";

    } catch (error) {
        resultBadge.textContent = "Error";
        resultBadge.className = "badge fake";
        confidenceText.textContent = "Something went wrong. Please try again.";
    }
});