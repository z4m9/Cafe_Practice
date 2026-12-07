CREATE TABLE IF NOT EXISTS Orders (
    id INTEGER PRIMARY KEY,
    customer_name TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS OrderItems (
    order_id INTEGER NOT NULL,
    menu_item_id INTEGER NOT NULL,
    quantity INTEGER NOT NULL,

    PRIMARY KEY (order_id, menu_item_id),

    FOREIGN KEY (order_id) REFERENCES Orders(id),
    FOREIGN KEY (menu_item_id) REFERENCES MenuItems(id)
);

INSERT OR IGNORE INTO Orders (id, customer_name)
VALUES
    (101, 'Sam'),
    (102, 'Jordan');

INSERT OR IGNORE INTO OrderItems
    (order_id, menu_item_id, quantity)
VALUES
    (101, 1, 2),
    (101, 2, 1),
    (102, 1, 1),
    (102, 4, 1);