-- ==========================================
-- DATA TRANSFORMATION
-- ==========================================

SELECT
    TRIM(Client_ID) AS Client_ID,
    TRIM(Client_Name) AS Client_Name,
    LOWER(TRIM(Email)) AS Email,
    Phone,
    UPPER(TRIM(Status)) AS Status
FROM staging_clients;


SELECT
    TRIM(Contact_ID) AS Contact_ID,
    TRIM(Client_ID) AS Client_ID,
    TRIM(First_Name) AS First_Name,
    TRIM(Last_Name) AS Last_Name,
    LOWER(TRIM(Email)) AS Email,
    Phone
FROM staging_contacts;


SELECT
    TRIM(Matter_ID) AS Matter_ID,
    TRIM(Client_ID) AS Client_ID,
    TRIM(Matter_Type) AS Matter_Type,
    TRY_CONVERT(DATE, Open_Date) AS Open_Date,
    UPPER(TRIM(Status)) AS Status
FROM staging_matters;


SELECT
    TRIM(Transaction_ID) AS Transaction_ID,
    TRIM(Matter_ID) AS Matter_ID,
    TRY_CONVERT(DATE, Transaction_Date) AS Transaction_Date,
    UPPER(TRIM(Transaction_Type)) AS Transaction_Type,
    Amount
FROM staging_transactions;
