// Retrieve API data and display it in a table
function loadTable(url, bodyId, fields) {
    const tableBody = document.getElementById(bodyId);

    fetch(url)
        .then(response => {
            if (!response.ok) {
                throw new Error("HTTP error: " + response.status);
            }
            return response.json();
        })
        .then(records => {
            // Remove the loading message
            tableBody.replaceChildren();

            // Create a table row for each record
            records.forEach(record => {
                const row = document.createElement("tr");

                fields.forEach(field => {
                    const cell = document.createElement("td");
                    let value = record[field];

                    // Format monetary totals
                    if (field.endsWith("_total")) {
                        value = "$" + Number(value).toFixed(2);
                    }

                    cell.textContent = value;
                    row.appendChild(cell);
                });

                tableBody.appendChild(row);
            });
        })
        .catch(error => {
            console.error(error);

            const row = document.createElement("tr");
            const cell = document.createElement("td");

            cell.colSpan = fields.length;
            cell.textContent = "Could not load order data.";

            row.appendChild(cell);
            tableBody.replaceChildren(row);
        });
}

// Retrieve individual order items
loadTable(
    "/api/order-details",
    "order-details-body",
    ["order_id", "customer_name", "menu_item",
     "quantity", "line_total"]
);

// Retrieve calculated order totals
loadTable(
    "/api/order-totals",
    "order-totals-body",
    ["order_id", "customer_name", "order_total"]
);