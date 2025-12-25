-- SQLite dump for ollivanders sample data
BEGIN TRANSACTION;

CREATE TABLE IF NOT EXISTS wands (id INTEGER PRIMARY KEY, wood TEXT NOT NULL, core TEXT NOT NULL, length INTEGER, price REAL NOT NULL);
CREATE TABLE IF NOT EXISTS customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, phone TEXT);
CREATE TABLE IF NOT EXISTS sales (id INTEGER PRIMARY KEY, wand_id INTEGER NOT NULL, customer_id INTEGER NOT NULL, price REAL NOT NULL);

INSERT INTO wands (wood, core, length, price) VALUES ('Holly','Phoenix feather',11,100.0);
INSERT INTO wands (wood, core, length, price) VALUES ('Vine','Dragon heartstring',12,150.0);
INSERT INTO customers (name, phone) VALUES ('Гарри Поттер', '+7 900 000 00 01');
INSERT INTO customers (name, phone) VALUES ('Гермиона Грейнджер', '+7 900 000 00 02');
INSERT INTO sales (wand_id, customer_id, price) VALUES (1,1,100.0);

COMMIT;
