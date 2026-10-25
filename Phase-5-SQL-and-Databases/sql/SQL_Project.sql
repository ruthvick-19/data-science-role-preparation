select * from departments;
select * from employees;
select * from attendance;

-- check tables and data
select 'departments' as table_name,
count(*) as row_count from departments;

select 'employees' as table_name, count(*) as row_count
from employees;

select 'attendance' as table_name, count(*) as row_count
from attendance;

-- verifying data
select e.employee_id, e.employee_name, d.department_name, count(a.record_id) as attendance_records
from employees e
join departments d on e.department_id = d.department_id
left join attendance a on e.employee_id = a.employee_id
group by e.employee_id, e.employee_name, d.department_name
order by attendance_records, e.employee_id;

-- insepcting existing departments and employees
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

-- verify current attendance range
select count(*) as attendance_records,
min(attendance_date) as first_attendance_date,
max(attendance_date) as last_attendance_date,
count(distinct employee_id) as employees_with_attendance
from attendance;

-- verify existing id range
select 
	(select max(employee_id) from employees) as max_employee_id,
	(select max(record_id) from attendance) as max_record_id,
	(select max(department_id) from departments) as max_department_id;

-- Expand datasets
begin;

INSERT INTO employees (
    employee_id,
    employee_name,
    department_id
)
VALUES
    (108, 'Meera', 10),
    (109, 'Karan', 10),
    (110, 'Divya', 20),
    (111, 'Rohan', 20),
    (112, 'Ishita', 20),
    (113, 'Nikhil', 30),
    (114, 'Pooja', 30),
    (115, 'Sanjay', 30),
    (116, 'Kavya', 40),
    (117, 'Aditya', 40),
    (118, 'Neha', 40);

select e.employee_id, e.employee_name, d.department_name
from employees e
join departments d on d.department_id = e.department_id
where e.employee_id between 108 and 118
order by e.employee_id;

commit;


-- checking current attendance schema
select column_name, data_type, is_nullable
from information_schema.columns
where table_schema = 'public'
and table_name = 'attendance'
order by ordinal_position;


-- adding new random data into attendance for analysis:
BEGIN;

WITH workdays AS (
    SELECT
        e.employee_id,
        gs::date AS attendance_date
    FROM employees e
    CROSS JOIN generate_series(
        DATE '2026-10-01',
        DATE '2026-12-31',
        INTERVAL '1 day'
    ) AS gs
    WHERE EXTRACT(ISODOW FROM gs) BETWEEN 1 AND 5
      AND e.employee_id <> 107
),
planned AS (
    SELECT
        employee_id,
        attendance_date,
        ROW_NUMBER() OVER (
            ORDER BY employee_id, attendance_date
        ) AS rn
    FROM workdays
),
new_records AS (
    SELECT
        employee_id,
        attendance_date,
        CASE
            -- Documented missing-value examples
            WHEN rn IN (45, 190, 410) THEN NULL

            -- Documented unusual working-hour examples
            WHEN rn = 120 THEN 14.00
            WHEN rn = 260 THEN -2.00

            -- Typical fictional working hours
            ELSE
                (6 + ((employee_id + EXTRACT(DAY FROM attendance_date)::int) % 4))
                ::numeric(4,2)
        END AS working_hours
    FROM planned p
    WHERE NOT EXISTS (
        SELECT 1
        FROM attendance a
        WHERE a.employee_id = p.employee_id
          AND a.attendance_date = p.attendance_date
    )
)
INSERT INTO attendance (
    record_id,
    employee_id,
    attendance_date,
    working_hours
)
SELECT
    ROW_NUMBER() OVER (
        ORDER BY attendance_date, employee_id
    ) + (SELECT COALESCE(MAX(record_id), 0) FROM attendance),
    employee_id,
    attendance_date,
    working_hours
FROM new_records;

COMMIT;

SELECT
    COUNT(*) AS total_records,
    MIN(attendance_date) AS first_date,
    MAX(attendance_date) AS last_date,
    COUNT(DISTINCT employee_id) AS employees_with_attendance,
    COUNT(*) FILTER (WHERE working_hours IS NULL) AS missing_hours
FROM attendance;


-- check for duplicate employee-date records: expected 0 results
select employee_id, attendance_date, count(*) as record_count
from attendance 
group by employee_id, attendance_Date
having count(*)>1;

-- checking for missing and unusual working hours
select record_id, employee_id, attendance_date, working_hours,
case
	when working_hours is null then 'Missing hours'
	when working_hours < 0 then 'Negative hours'
	when working_hours > 12 then 'Unusually high hours'
end as issue
from attendance
where working_hours is null
or working_hours < 0
or working_hours > 12
order by attendance_date, employee_id;

-- check for weekend attendance
select count(*) as weekend_records
from attendance
where extract(isodow from attendance_date) in (6,7);

-- check if expanded data is distributed across departments as intended
select d.department_name,
count(distinct e.employee_id) as total_employees,
count(a.record_id) as attendance_records,
count(distinct a.employee_id) as employees_with_attendance,
count(*) filter (
	where a.working_hours is null
) as missing_hour_records
from departments d
left join employees e on e.department_id = d.department_id
left join attendance a on e.employee_id = a.employee_id
group by d.department_id, d.department_name
order by d.department_id;

-- Monthly attendance trends
select 
date_trunc('month', attendance_date)::date as month,
count(*) as attendance_records,
count(distinct employee_id) as employee_with_attendance,
round(avg(working_hours),2) as avg_working_hours,
round(sum(working_hours),2) as total_working_hours,
count(*) filter (where working_hours is null) as missing_hour_records
from attendance
group by date_trunc('month', attendance_date)
order by month;

-- average working_hours by department
select d.department_name,
count(a.record_id) as attendance_records,
count(a.working_hours) as records_with_hours,
round(avg(a.working_hours), 2) as average_working_hours,
round(sum(a.working_hours), 2) as total_working_hours,
count (*) filter (where a.record_id is not null and a.working_hours is null) as missing_hour_records
from departments d
join employees e on d.department_id = e.department_id
left join attendance a on a.employee_id = e.employee_id
group by d.department_id, d.department_name
order by average_working_hours desc nulls last;

-- rank employees by total_working_hours
with employee_summary as (
	select e.employee_id, e.employee_name, d.department_name,
	count(a.record_id) as attendance_records,
	count(a.working_hours) as records_with_hours,
	coalesce(sum(a.working_hours),0) as total_working_hours
	from employees e
	join departments d on e.department_id = d.department_id
	left join attendance a on e.employee_id = a.employee_id
	group by e.employee_id, e.employee_name, d.department_name
)
select employee_id, employee_name, department_name, attendance_records, records_with_hours, 
round(total_working_hours,2) as total_working_hours,
rank() over (order by total_working_hours desc) as hours_rank
from employee_summary
order by hours_rank,employee_id;

-- check for attendance anomalies
select a.record_id, e.employee_name, d.department_name, a.attendance_date, a.working_hours,
case
	when a.working_hours is null then 'Missing working hours'
	when a.working_hours < 0 then 'Invalid negative hours'
	when a.working_hours > 12 then 'Unusually high hours'
end as anomaly_type
from attendance a
join employees e on e.employee_id = a.employee_id
join departments d on e.department_id = d.department_id
where a.working_hours is null 
or a.working_hours < 0 
or a.working_hours > 12
order by a.attendance_date, a.record_id;

-- monthly department performance report (includes negative hours)
select d.department_name,
date_trunc('month',a.attendance_date)::date as month,
count(a.record_id) as attendance_records,
count(distinct a.employee_id) as employees_with_attendance,
count(a.working_hours) as records_with_hours,
round(sum(a.working_hours),2) as total_working_hours,
round(avg(a.working_hours),2) as avg_working_hours,
count(*) filter (where a.record_id is not null and a.working_hours is null) as missing_hour_records
from departments d
join employees e on d.department_id = e.department_id
join attendance a on a.employee_id = e.employee_id
group by d.department_id, d.department_name, date_trunc('month',a.attendance_date)
order by month, d.department_name;

-- monthly department performance report (excludes negative hours, values above 12 hours)
select d.department_name,
date_trunc('month',a.attendance_Date)::date as month,
count(a.record_id) as attendance_records,
count(*) filter (where a.working_hours is null) as missing_hour_records,
count(*) filter (where a.working_hours < 0 or a.working_hours > 12) as invalid_or_unusual_records,
round(sum(a.working_hours) filter (where a.working_hours between 0 and 12),2) as validated_total_hours,
round(avg(a.working_hours) filter (where a.working_hours between 0 and 12),2) as validated_avg_hours
from departments d
join employees e on d.department_id = e.department_id
join attendance a on e.employee_id = a.employee_id
group by d.department_id, d.department_name, date_trunc('month',a.attendance_date)
order by month, d.department_name;









