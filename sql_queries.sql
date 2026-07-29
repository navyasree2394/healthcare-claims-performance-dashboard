/******************************************************************************
Healthcare Claims Performance Dashboard
-------------------------------------------------------------------------------
File        : sql_queries.sql
Description : SQL queries used for data extraction, reporting, KPI generation,
              and Power BI dashboard datasets.

Author      : Navya Sree Ausula
Version     : 1.0.0
******************************************************************************/

------------------------------------------------------------------------------
-- Retrieve All Claims
------------------------------------------------------------------------------

SELECT
    *
FROM
    claims;

------------------------------------------------------------------------------
-- Retrieve All Patients
------------------------------------------------------------------------------

SELECT
    *
FROM
    patients;

------------------------------------------------------------------------------
-- Retrieve All Providers
------------------------------------------------------------------------------

SELECT
    *
FROM
    providers;

------------------------------------------------------------------------------
-- Retrieve All Payments
------------------------------------------------------------------------------

SELECT
    *
FROM
    payments;

------------------------------------------------------------------------------
-- Approved Claims
------------------------------------------------------------------------------

SELECT
    ClaimID,
    PatientID,
    ProviderID,
    ClaimAmount,
    ClaimDate,
    ProcessedDate
FROM
    claims
WHERE
    ClaimStatus = 'Approved';

------------------------------------------------------------------------------
-- Denied Claims
------------------------------------------------------------------------------

SELECT
    ClaimID,
    PatientID,
    ProviderID,
    ClaimAmount,
    DenialReason
FROM
    claims
WHERE
    ClaimStatus = 'Denied';

------------------------------------------------------------------------------
-- Pending Claims
------------------------------------------------------------------------------

SELECT
    ClaimID,
    PatientID,
    ProviderID,
    ClaimAmount,
    ClaimDate
FROM
    claims
WHERE
    ClaimStatus = 'Pending';

------------------------------------------------------------------------------
-- Monthly Claim Volume
------------------------------------------------------------------------------

SELECT

    YEAR(ClaimDate) AS ClaimYear,

    MONTH(ClaimDate) AS ClaimMonth,

    COUNT(*) AS TotalClaims,

    SUM(ClaimAmount) AS TotalClaimAmount,

    AVG(ClaimAmount) AS AverageClaimAmount

FROM claims

GROUP BY

    YEAR(ClaimDate),

    MONTH(ClaimDate)

ORDER BY

    ClaimYear,

    ClaimMonth;

------------------------------------------------------------------------------
-- Provider Performance
------------------------------------------------------------------------------

SELECT

    ProviderID,

    COUNT(*) AS TotalClaims,

    SUM(ClaimAmount) AS TotalClaimAmount,

    AVG(ClaimAmount) AS AverageClaimAmount,

    MAX(ClaimAmount) AS MaximumClaimAmount,

    MIN(ClaimAmount) AS MinimumClaimAmount

FROM claims

GROUP BY

    ProviderID

ORDER BY

    TotalClaimAmount DESC;

------------------------------------------------------------------------------
-- Claim Status Summary
------------------------------------------------------------------------------

SELECT

    ClaimStatus,

    COUNT(*) AS TotalClaims

FROM claims

GROUP BY

    ClaimStatus

ORDER BY

    TotalClaims DESC;

------------------------------------------------------------------------------
-- Payment Summary
------------------------------------------------------------------------------

SELECT

    PaymentStatus,

    COUNT(*) AS TotalPayments,

    SUM(PaymentAmount) AS TotalPaymentAmount

FROM payments

GROUP BY

    PaymentStatus;

------------------------------------------------------------------------------
-- Top 10 Highest Claims
------------------------------------------------------------------------------

SELECT TOP 10

    ClaimID,

    PatientID,

    ProviderID,

    ClaimAmount,

    ClaimStatus

FROM claims

ORDER BY

    ClaimAmount DESC;

------------------------------------------------------------------------------
-- Average Processing Time
------------------------------------------------------------------------------

SELECT

    AVG(

        DATEDIFF(

            DAY,

            ClaimDate,

            ProcessedDate

        )

    ) AS AverageProcessingDays

FROM claims

WHERE ProcessedDate IS NOT NULL;

------------------------------------------------------------------------------
-- Claims by State
------------------------------------------------------------------------------

SELECT

    State,

    COUNT(*) AS TotalClaims,

    SUM(ClaimAmount) AS TotalClaimAmount

FROM claims

GROUP BY

    State

ORDER BY

    TotalClaimAmount DESC;

------------------------------------------------------------------------------
-- High Value Claims
------------------------------------------------------------------------------

SELECT

    *

FROM claims

WHERE ClaimAmount >= 10000;

------------------------------------------------------------------------------
-- Monthly Payment Summary
------------------------------------------------------------------------------

SELECT

    YEAR(PaymentDate) AS PaymentYear,

    MONTH(PaymentDate) AS PaymentMonth,

    SUM(PaymentAmount) AS TotalPaymentAmount

FROM payments

GROUP BY

    YEAR(PaymentDate),

    MONTH(PaymentDate)

ORDER BY

    PaymentYear,

    PaymentMonth;

------------------------------------------------------------------------------
-- Executive Dashboard Dataset
------------------------------------------------------------------------------

SELECT

    c.ClaimID,

    c.ClaimDate,

    c.ClaimStatus,

    c.ClaimAmount,

    p.PatientName,

    pr.ProviderName,

    py.PaymentAmount,

    py.PaymentStatus

FROM claims c

INNER JOIN patients p

ON c.PatientID = p.PatientID

INNER JOIN providers pr

ON c.ProviderID = pr.ProviderID

LEFT JOIN payments py

ON c.ClaimID = py.ClaimID;

------------------------------------------------------------------------------
-- Dashboard KPI Dataset
------------------------------------------------------------------------------

SELECT

    COUNT(*) AS TotalClaims,

    SUM(
        CASE
            WHEN ClaimStatus='Approved'
            THEN 1
            ELSE 0
        END
    ) AS ApprovedClaims,

    SUM(
        CASE
            WHEN ClaimStatus='Denied'
            THEN 1
            ELSE 0
        END
    ) AS DeniedClaims,

    SUM(ClaimAmount) AS TotalClaimAmount,

    AVG(ClaimAmount) AS AverageClaimAmount

FROM claims;