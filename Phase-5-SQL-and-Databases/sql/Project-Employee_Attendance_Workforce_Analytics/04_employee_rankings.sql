
-- Phase 5, Module 5.12
-- Employee Attendance & Workforce Analytics
-- Purpose: Rank employees by recorded working hours.

-- 1. Rank employees by total recorded working hours.
-- LEFT JOIN ensures employees with no attendance records
-- are still included.
-- RANK() assigns the same rank to tied totals.
-- NULL working hours are ignored by SUM().
-- This ranking is not a measure of employee productivity.

WITH employee_totals AS (
    SELECT
        e.employee_id,
        e.employee_name,
        d.department_name,
        COUNT(a.record_id) AS attendance_records,
        COUNT(a.working_hours) AS records_with_working_hours,
        COUNT(*) FILTER (
            WHERE a.record_id IS NOT NULL
              AND a.working_hours IS NULL
        ) AS missing_hours_records,
        COALESCE(SUM(a.working_hours), 0) AS total_recorded_hours
    FROM employees e
    JOIN departments d
        ON e.department_id = d.department_id
    LEFT JOIN attendance a
        ON e.employee_id = a.employee_id
    GROUP BY
        e.employee_id,
        e.employee_name,
        d.department_name
)
SELECT
    employee_id,
    employee_name,
    department_name,
    attendance_records,
    records_with_working_hours,
    missing_hours_records,
    total_recorded_hours,
    RANK() OVER (
        ORDER BY total_recorded_hours DESC
    ) AS hours_rank
FROM employee_totals
ORDER BY
    hours_rank,
    employee_id;


-- 2. Rank employees using validated working hours.
-- Only values between 0 and 12 hours, inclusive, contribute.
-- Employees without attendance remain in the result with 0 hours.

WITH employee_totals AS (
    SELECT
        e.employee_id,
        e.employee_name,
        d.department_name,
        COUNT(a.record_id) AS attendance_records,
        COALESCE(
            SUM(a.working_hours) FILTER (
                WHERE a.working_hours BETWEEN 0 AND 12
            ),
            0
        ) AS validated_total_hours
    FROM employees e
    JOIN departments d
        ON e.department_id = d.department_id
    LEFT JOIN attendance a
        ON e.employee_id = a.employee_id
    GROUP BY
        e.employee_id,
        e.employee_name,
        d.department_name
)
SELECT
    employee_id,
    employee_name,
    department_name,
    attendance_records,
    validated_total_hours,
    RANK() OVER (
        ORDER BY validated_total_hours DESC
    ) AS validated_hours_rank
FROM employee_totals
ORDER BY
    validated_hours_rank,
    employee_id;
