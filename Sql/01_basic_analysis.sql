-- SQLite
SELECT COUNT(*) FROM customers;

-- Query 2: Overall Churn Distribution
SELECT
    Churn,
    COUNT(*) AS Total_Customers
FROM customers
GROUP BY Churn;

-- Query 3: Overall Churn Rate
SELECT
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers;

-- Query 4: Churn Rate by Contract Type
SELECT
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY Contract
ORDER BY Churn_Rate DESC;


-- Query 5: Churn Rate by Payment Method
SELECT
    PaymentMethod,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY PaymentMethod
ORDER BY Churn_Rate DESC;


-- Query 6: Churn Rate by Internet Service
SELECT
    InternetService,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY InternetService
ORDER BY Churn_Rate DESC;


-- Query 7: Churn Rate by TechSupport
SELECT
    TechSupport,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY TechSupport
ORDER BY Churn_Rate DESC;


-- Query 8: Churn Rate by OnlineSecurity
SELECT
    OnlineSecurity,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY OnlineSecurity
ORDER BY Churn_Rate DESC;

-- Query 9: Churn Rate by Contract and Tenure
SELECT
    tenure_group,
    Contract,
    COUNT(*) AS Total_Customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS Churned_Customers,
    ROUND(
        SUM(CASE WHEN Churn = 'Yes' THEN 1.0 ELSE 0 END)
        / COUNT(*) * 100, 2
    ) AS Churn_Rate
FROM customers
GROUP BY tenure_group, Contract
ORDER BY Churn_Rate DESC;
