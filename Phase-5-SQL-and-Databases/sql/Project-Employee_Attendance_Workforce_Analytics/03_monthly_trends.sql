
-- Phase 5, Module 5.12
-- Employee Attendance & Workforce Analytics
-- Purpose: Analyze monthly attendance and working-hour trends.

-- 1. Monthly attendance overview
-- Note: SUM and AVG ignore NULL values.
-- The raw total includes unusual values such as 14 and -2 hours.

SELECT
    DATE_TRUNC('month', attendance_date)::DATE AS attendance_month,
    COUNT(*) AS attendance_records,
    COUNT(DISTINCT employee_id) AS employees_with_attendance,
    COUNT(working_hours) AS records_with_working_hours,
    COUNT(*) FILTER (
        WHERE working_hours IS NULL
    ) AS missing_hours_records,
    ROUND(AVG(working_hours), 2) AS average_working_hours,
    SUM(working_hours) AS total_working_hours
FROM attendance
GROUP BY DATE_TRUNC('month', attendance_date)
ORDER BY attendance_month;


-- 2. Validated monthly working-hour trends
-- Validation rule: include only values between 0 and 12 hours,
-- inclusive. NULLs and values outside this range are excluded.
-- This is an analytical rule for this project, not a universal
-- definition of valid working hours.

SELECT
    DATE_TRUNC('month', attendance_date)::DATE AS attendance_month,
    COUNT(*) AS attendance_records,
    COUNT(working_hours) FILTER (
        WHERE working_hours BETWEEN 0 AND 12
    ) AS valid_hours_records,
    COUNT(*) FILTER (
        WHERE working_hours IS NULL
    ) AS missing_hours_records,
    COUNT(*) FILTER (
        WHERE working_hours < 0
           OR working_hours > 12
    ) AS flagged_hours_records,
    ROUND(
        AVG(working_hours) FILTER (
            WHERE working_hours BETWEEN 0 AND 12
        ),
        2
    ) AS validated_average_hours,
    SUM(working_hours) FILTER (
        WHERE working_hours BETWEEN 0 AND 12
    ) AS validated_total_hours
FROM attendance
GROUP BY DATE_TRUNC('month', attendance_date)
ORDER BY attendance_month;
