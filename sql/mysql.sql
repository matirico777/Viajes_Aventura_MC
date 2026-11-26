CREATE TABLE IF NOT EXISTS destinations (
    destination_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    country VARCHAR(80) NOT NULL,
    description VARCHAR(1000),
    base_cost BIGINT NOT NULL CHECK (base_cost >= 0),
    active INTEGER NOT NULL DEFAULT 1
);
