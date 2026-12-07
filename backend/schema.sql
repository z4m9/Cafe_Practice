CREATE TABLE MenuItems (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    price REAL NOT NULL,
    available INTEGER NOT NULL
);

INSERT INTO MenuItems
    (name, category, price, available)
VALUES
    ('Flat White', 'Drink', 4.50, 1),
    ('Banana Bread', 'Food', 5.00, 1),
    ('Iced Chocolate', 'Drink', 6.50, 0),
    ('Chai Latte', 'Drink', 5.50, 1);