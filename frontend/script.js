console.log("Javascript loaded");

window.addEventListener("beforeunload", () => {
    console.log("PAGE IS RELOADING");
});

const textInput = document.getElementById('text-input');
const summarizeBtn = document.getElementById('summarize-btn');
const summaryOutput = document.getElementById('summary-output');

summarizeBtn.addEventListener('click', async () => {
    console.log("Button clicked");
    console.log("User input:", textInput.value);
    const userText = textInput.value;
    if (!userText.trim()) {
        alert('Please enter some text to summarize.');
        return;
    }

    const response = await fetch("http://127.0.0.1:8000/api/summaries",
        {
            method: "POST",

            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ text: userText })
        }
    );

    const result = await response.json();
    console.log("Summary result:", result.data.summary);
    summaryOutput.textContent = result.data.summary;
});