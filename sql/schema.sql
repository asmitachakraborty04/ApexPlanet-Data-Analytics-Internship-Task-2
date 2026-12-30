CREATE TABLE IF NOT EXISTS sales_records (
    record_id INTEGER PRIMARY KEY,
    Order_ID TEXT NOT NULL,
    Order_Date TEXT NOT NULL,
    Customer_ID TEXT NOT NULL,
    Age REAL,
    Gender TEXT NOT NULL,
    City TEXT,
    Product TEXT NOT NULL,
    Category TEXT NOT NULL,
    Quantity INTEGER NOT NULL,
    Unit_Price REAL NOT NULL,
    Total_Sales REAL NOT NULL
);
