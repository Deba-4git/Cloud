-- Runs automatically the first time the MySQL container starts
CREATE TABLE IF NOT EXISTS customers (
    customer_id  BIGINT        NOT NULL AUTO_INCREMENT PRIMARY KEY,
    full_name    VARCHAR(100)  NOT NULL,
    email        VARCHAR(150)  NOT NULL,
    phone        VARCHAR(20),
    city         VARCHAR(80),
    notes        VARCHAR(500),
    created_at   DATETIME(6)   DEFAULT CURRENT_TIMESTAMP(6)
) CHARACTER SET utf8mb4;
