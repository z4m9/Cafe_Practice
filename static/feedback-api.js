const feedbackForm = document.getElementById("feedback-form");
const feedbackMessage = document.getElementById("feedback-message");
const feedbackResponse = document.getElementById("feedback-response");

feedbackForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const message = feedbackMessage.value.trim();

    if (!message) {
        feedbackResponse.textContent = "Please enter a message.";
        return;
    }

    fetch("/api/feedback", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ message: message })
    })
    .then(response => response.json())
    .then(data => {
        feedbackResponse.textContent =
            data.response || data.error;

        if (data.response) {
            feedbackMessage.value = "";
        }
    })
    .catch(error => {
        feedbackResponse.textContent =
            "Could not contact Flask. Check that the server is running.";

        console.error(error);
    });
});