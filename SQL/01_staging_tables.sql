-- ==========================================
-- DATA MIGRATION DEMO
-- STAGING TABLES
-- ==========================================

CREATE TABLE staging_clients (
    Client_ID VARCHAR(20),
    Client_Name VARCHAR(200),
    Email VARCHAR(200),
    Phone VARCHAR(50),
    Status VARCHAR(50)
);


CREATE TABLE staging_contacts (
    Contact_ID VARCHAR(20),
    Client_ID VARCHAR(20),
    First_Name VARCHAR(100),
    Last_Name VARCHAR(100),
    Email VARCHAR(200),
    Phone VARCHAR(50)
);


CREATE TABLE staging_matters (
    Matter_ID VARCHAR(20),
    Client_ID VARCHAR(20),
    Matter_Type VARCHAR(100),
    Open_Date VARCHAR(50),
    Status VARCHAR(50)
);


CREATE TABLE staging_transactions (
    Transaction_ID VARCHAR(20),
    Matter_ID VARCHAR(20),
    Transaction_Date VARCHAR(50),
    Transaction_Type VARCHAR(50),
    Amount DECIMAL(18,2)
);
