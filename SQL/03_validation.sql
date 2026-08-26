-- ==========================================
-- DATA VALIDATION
-- ==========================================

-- Check duplicate clients

SELECT
    Client_ID,
    COUNT(*) AS Record_Count
FROM staging_clients
GROUP BY Client_ID
HAVING COUNT(*) > 1;


-- Check missing client names

SELECT *
FROM staging_clients
WHERE Client_Name IS NULL
   OR LTRIM(RTRIM(Client_Name)) = '';


-- Check invalid contact relationships

SELECT c.*
FROM staging_contacts c
LEFT JOIN staging_clients cl
    ON c.Client_ID = cl.Client_ID
WHERE cl.Client_ID IS NULL;


-- Check invalid matter relationships

SELECT m.*
FROM staging_matters m
LEFT JOIN staging_clients c
    ON m.Client_ID = c.Client_ID
WHERE c.Client_ID IS NULL;


-- Check invalid transaction relationships

SELECT t.*
FROM staging_transactions t
LEFT JOIN staging_matters m
    ON t.Matter_ID = m.Matter_ID
WHERE m.Matter_ID IS NULL;


-- Check duplicate transactions

SELECT
    Transaction_ID,
    COUNT(*) AS Record_Count
FROM staging_transactions
GROUP BY Transaction_ID
HAVING COUNT(*) > 1;
