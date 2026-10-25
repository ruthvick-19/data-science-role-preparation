
-- Phase 5, Module 5.12
-- Employee Attendance & Workforce Analytics
-- Purpose: Identify data-quality issues and validate the dataset.

-- 1. Check for duplicate employee-date records
-- Expected result: No rows.
-- A duplicate would mean an employee has multiple attendance
-- records for the same date.

SELECT
    employee_id,
    attendance_date,
    COUNT(*) AS record_count
FROM attendance
GROUP BY
    employee_id,
    attendance_date
HAVING COUNT(*) > 1
ORDER BY
    attendance_date,
    employee_id;


-- 2. Identify missing or unusual working hours
-- Expected findings:
-- NULL working hours, an unusually high value (14 hours),
-- and an invalid negative value (-2 hours).

SELECT
    a.record_id,
    a.employee_id,
    e.employee_name,
    d.department_name,
    a.attendance_date,
    a.working_hours,
    CASE
        WHEN a.working_hours IS NULL
            THEN 'Missing working hours'
        WHEN a.working_hours < 0
            THEN 'Negative working hours'
        WHEN a.working_hours > 12
            THEN 'Unusually high working hours'
    END AS quality_issue
FROM attendance a
JOIN employees e
    ON a.employee_id = e.employee_id
JOIN departments d
    ON e.department_id = d.department_id
WHERE
    a.working_hours IS NULL
    OR a.working_hours < 0
    OR a.working_hours > 12
ORDER BY
    a.attendance_date,
    a.record_id;


-- 3. Check for weekend attendance records
-- These records require context before being classified as invalid.
-- The dataset has no work-schedule or holiday table.

SELECT
    record_id,
    employee_id,
    attendance_date,
    working_hours,
    TO_CHAR(attendance_date, 'Day') AS day_of_week
FROM attendance
WHERE EXTRACT(ISODOW FROM attendance_date) IN (6, 7)
ORDER BY attendance_date;


-- 4. Count missing working-hours values correctly
-- The record_id condition prevents employees with no attendance
-- records from being incorrectly counted as having missing hours.

SELECT
    COUNT(*) AS total_attendance_records,
    COUNT(*) FILTER (
        WHERE record_id IS NOT NULL
          AND working_hours IS NULL
    ) AS missing_working_hours_records,
    COUNT(*) FILTER (
        WHERE working_hours < 0
           OR working_hours > 12
    ) AS unusual_working_hours_records
FROM attendance;


-- 5. Find employees with no attendance records
-- No attendance record does not automatically mean an absence:
-- the dataset does not contain an explicit attendance status.

SELECT
    e.employee_id,
    e.employee_name,
    d.department_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id
LEFT JOIN attendance a
    ON e.employee_id = a.employee_id
WHERE a.record_id IS NULL
ORDER BY e.employee_id;



