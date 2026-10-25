
-- Phase 5, Module 5.12
-- Employee Attendance & Workforce Analytics
-- Purpose: Inspect schema and establish baseline metrics.

-- 1. Count records in the main tables
SELECT 'departments' AS table_name, COUNT(*) AS row_count
FROM departments

UNION ALL

SELECT 'employees', COUNT(*)
FROM employees

UNION ALL

SELECT 'attendance', COUNT(*)
FROM attendance;


-- 2. Inspect employee distribution by department
SELECT
    d.department_id,
    d.department_name,
    COUNT(e.employee_id) AS employee_count
FROM departments d
LEFT JOIN employees e
    ON d.department_id = e.department_id
GROUP BY
    d.department_id,
    d.department_name
ORDER BY d.department_id;


-- 3. Check attendance date coverage
SELECT
    COUNT(*) AS attendance_records,
    MIN(attendance_date) AS first_attendance_date,
    MAX(attendance_date) AS last_attendance_date,
    COUNT(DISTINCT employee_id) AS employees_with_attendance
FROM attendance;


-- 4. Check employees with no attendance records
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
