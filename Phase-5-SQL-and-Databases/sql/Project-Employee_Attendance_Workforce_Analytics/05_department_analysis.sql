
-- Phase 5, Module 5.12
-- Employee Attendance & Workforce Analytics
-- Purpose: Compare departments and monthly working-hour trends.

-- 1. Department-level overview
-- Includes all departments, including employees with no attendance.
-- Missing hours are counted only when an attendance record exists.

SELECT
    d.department_name,
    COUNT(DISTINCT e.employee_id) AS department_employee_count,
    COUNT(DISTINCT a.employee_id) AS employees_with_attendance,
    COUNT(a.record_id) AS attendance_records,
    COUNT(*) FILTER (
        WHERE a.record_id IS NOT NULL
          AND a.working_hours IS NULL
    ) AS missing_hours_records,
    COUNT(a.record_id) FILTER (
        WHERE a.working_hours < 0
           OR a.working_hours > 12
    ) AS flagged_hours_records,
    ROUND(
        AVG(a.working_hours) FILTER (
            WHERE a.working_hours BETWEEN 0 AND 12
        ),
        2
    ) AS validated_average_hours,
    SUM(a.working_hours) FILTER (
        WHERE a.working_hours BETWEEN 0 AND 12
    ) AS validated_total_hours
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
LEFT JOIN attendance a
    ON e.employee_id = a.employee_id
GROUP BY
    d.department_id,
    d.department_name
ORDER BY d.department_id;


-- 2. Department-by-month analysis
-- Shows attendance volume and validated working hours by month.
-- Departments with no attendance in a month would still appear.
-- A missing value is different from a recorded zero.

SELECT
    d.department_name,
    DATE_TRUNC('month', a.attendance_date)::DATE AS attendance_month,
    COUNT(a.record_id) AS attendance_records,
    COUNT(DISTINCT a.employee_id) AS employees_with_attendance,
    COUNT(*) FILTER (
        WHERE a.record_id IS NOT NULL
          AND a.working_hours IS NULL
    ) AS missing_hours_records,
    COUNT(a.record_id) FILTER (
        WHERE a.working_hours < 0
           OR a.working_hours > 12
    ) AS flagged_hours_records,
    ROUND(
        AVG(a.working_hours) FILTER (
            WHERE a.working_hours BETWEEN 0 AND 12
        ),
        2
    ) AS validated_average_hours,
    SUM(a.working_hours) FILTER (
        WHERE a.working_hours BETWEEN 0 AND 12
    ) AS validated_total_hours
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
LEFT JOIN attendance a
    ON e.employee_id = a.employee_id
GROUP BY
    d.department_id,
    d.department_name,
    DATE_TRUNC('month', a.attendance_date)
ORDER BY
    d.department_id,
    attendance_month;


-- 3. Identify employees without attendance records
-- This highlights coverage gaps but does not prove absence.

SELECT
    d.department_name,
    e.employee_id,
    e.employee_name
FROM departments d
JOIN employees e
    ON d.department_id = e.department_id
LEFT JOIN attendance a
    ON e.employee_id = a.employee_id
WHERE a.record_id IS NULL
ORDER BY
    d.department_name,
    e.employee_id;
