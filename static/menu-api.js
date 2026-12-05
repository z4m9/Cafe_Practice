// Find the menu list on the webpage
const menuOutput = document.getElementById("api-menu");

// Request menu data from Flask
fetch("/api/menu")
    .then(response => {
        if (!response.ok) {
            throw new Error("HTTP error: " + response.status);
        }
        return response.json();
    })
    .then(items => {
        menuOutput.replaceChildren();

        items.forEach(item => {
            const listItem = document.createElement("li");

            const availability = item.available
                ? "Available"
                : "Unavailable";

            listItem.textContent =
                `${item.name} - $${item.price.toFixed(2)} (${availability})`;

            menuOutput.appendChild(listItem);
        });
    })
    .catch(error => {
        menuOutput.textContent =
            "Could not load menu. Check that Flask is running.";

        console.error(error);
    });