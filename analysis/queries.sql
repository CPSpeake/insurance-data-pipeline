-- Average charges by region
SELECT region, AVG(charges) AS average_charges
FROM insurance_claims
GROUP BY region;

-- Average charges by smoker status
SELECT smoker, AVG(charges) AS average_charges
FROM insurance_claims
GROUP BY smoker;

-- Average charges by BMI category
SELECT bmi_category, AVG(charges) AS average_charges
FROM insurance_claims
GROUP BY bmi_category;

-- Average charges by number of children
SELECT children, AVG(charges) AS average_charges
FROM insurance_claims
GROUP BY children;

-- Insurance costs by age group
SELECT 
  CASE 
    WHEN age < 30 THEN 'Under 30'
    WHEN age BETWEEN 30 AND 50 THEN '30-50'
    ELSE '50+'
  END AS age_group,
  AVG(charges) AS average_charges
FROM insurance_claims
GROUP BY age_group;