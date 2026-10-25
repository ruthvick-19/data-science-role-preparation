select * from departments;

select d.department_name,
	count(record_id) as long_day_count
from
	departments d 
	left join employees e
	on d.department_id = e.department_id
	left join attendance a
	on e.employee_id = a.employee_id
where 
	(case 
		when a.working_hours < 7  then 'Short Day'
		when a.working_hours < 8.5 then 'Standard Day'
		else 'Long Day'
	end) = 'Long Day'
group by 
	d.department_id
order by d.department_id;


select d.department_name,
count(case
	when a.working_hours >= 8.5 then a.record_id
	end ) as long_day_count
from departments d
left join employees e
on d.department_id = e.department_id
left join attendance a
on e.employee_id = a.employee_id
group by d.department_id
order by d.department_id;


-------------Joins---------------------
select 
e.employee_id, 
e.employee_name,
a.record_id,
a.working_hours,
a.attendance_date
from employees e
inner join attendance a
on e.employee_id = a.employee_id
order by e.employee_id, a.record_id;

select
e.employee_id,
e.employee_name,
a.record_id,
a.working_hours
from employees e
left join attendance a
on e.employee_id = a.employee_id
order by e.employee_id,a.record_id;

select
e.employee_id,
e.employee_name,
a.record_id,
a.working_hours
from employees e
right join attendance a
on e.employee_id = a.employee_id
order by e.employee_id,a.record_id;

-- multi data issue
select count(*) as row_count,
	count(distinct e.employee_id) as employee_count
from employees e
left join attendance a
on e.employee_id = a.employee_id;

select d.department_name,
count(*) as attendance_records,
sum(a.working_hours) as total_working_hours
from departments d
join employees e
on d.department_id = e.department_id
join attendance a
on e.employee_id = a.employee_id
group by d.department_name
order by d.department_name;


SELECT
    d.department_name,
    e.employee_name,
    a.attendance_date,
    a.working_hours
FROM departments d
JOIN employees e
    ON d.department_id = e.department_id
JOIN attendance a
    ON e.employee_id = a.employee_id
where a.working_hours > 8
ORDER BY a.working_hours desc;

select e.employee_id,count(a.record_id) from
employees e
left join attendance a
on e.employee_id = a.employee_id
group by e.employee_id
order by e.employee_id;


select 
	employee_id,
	avg(working_hours) as employee_avg_hours
from attendance
group by employee_id
having avg(working_hours) > (select avg(working_hours) from attendance)
order by employee_avg_hours desc;
select avg(working_hours) from attendance;

select employee_id, avg(working_hours)
from attendance
group by employee_id;

select 
	employee_id,
	employee_name,
	department_id
from employees where department_id in 
	(select department_id from employees group by department_id having count(*) = 2)
order by employee_id;
select * from employees;

select a.employee_id,
a.attendance_date,
a.working_hours
from attendance a
where a.working_hours > 
(select avg(a2.working_hours) from attendance a2 where a2.employee_id = a.employee_id)
order by a.employee_id, a.attendance_date;

select a.employee_id, sum(a.working_hours) as total_hours
from attendance a
group by a.employee_id
having 
	sum(a.working_hours) > (
		select 
			avg(employee_total_hours) 
		from (
			select 
				sum(a2.working_hours) as employee_total_hours 
			from 
				attendance a2 
			group by a2.employee_id
		) as employee_totals
	)
order by total_hours desc;

----------- CTE (common table expression)---------------------
with employee_totals as (select 
		employee_id,
		sum(a2.working_hours) as employee_total_hours 
			from 
				attendance a2 
			group by a2.employee_id
), average_employee_total as (select avg(employee_total_hours) as avg_total_hours
	from employee_totals
)
select et.employee_id, employee_total_hours as total_hours
from employee_totals et 
cross join average_employee_total aet
where et.employee_total_hours > aet.avg_total_hours
order by total_hours desc;

with employee_attendance as (
	select employee_id,
	count(*) as attendance_count,
	sum(working_hours) as total_hours,
	avg(working_hours) as avg_hours
	from attendance
	group by employee_id
)
select 
	d.department_name,
	count(ea.employee_id) as employees_with_attendance,
	sum(ea.total_hours) as total_department_hours,
	avg(ea.avg_hours) as avg_employee_hours
from 
	departments d
join employees e
on d.department_id = e.department_id
left join employee_attendance ea
on ea.employee_id = e.employee_id
group by d.department_id, department_name
order by d.department_id;

with employee_attendance as (
	select employee_id,
	count(*) as attendance_count,
	sum(working_hours) as total_hours,
	avg(working_hours) as avg_hours
	from attendance
	group by employee_id
)
select 
	d.department_name,
	count(ea.employee_id) as employees_with_attendance,
	sum(ea.attendance_count) as total_records_in_attendance_each_department,
	sum(ea.total_hours) as total_department_hours,
	avg(ea.avg_hours) as avg_employee_hours,
	sum(ea.total_hours)/sum(ea.attendance_count) as true_average
from 
	departments d
join employees e
on d.department_id = e.department_id
left join employee_attendance ea
on ea.employee_id = e.employee_id
group by d.department_id, department_name
order by d.department_id;

with employee_attendance as (
	select employee_id,
	count(*) as attendance_count,
	sum(working_hours) as total_hours
	from attendance
	group by employee_id
)
select 
	d.department_name,
	count(ea.employee_id) as employees_with_attendance,
	coalesce(sum(ea.attendance_count),0) as total_records_in_attendance_each_department,
	coalesce(sum(ea.total_hours),0) as total_department_hours,
	sum(ea.total_hours)::Numeric / nullif(sum(ea.attendance_count),0) as true_average
from 
	departments d
join employees e
on d.department_id = e.department_id
left join employee_attendance ea
on ea.employee_id = e.employee_id
group by d.department_id, department_name
order by d.department_id;

------------ window functions ---------------

-- without window function: groups info together and reduces the row count
select employee_id, sum(working_hours) as total_hours
from attendance
group by employee_id;

-- with window function: adds aggragation to new column for all rows
select record_id, employee_id, attendance_date, working_hours,
sum(working_hours) over (partition by employee_id) as employee_total_hours
from attendance 
order by employee_id, attendance_Date;

----- rank -----
with employee_totals as (
	select e.employee_id, e.employee_name, sum(a.working_hours) as total_hours
	from employees e
	join attendance a
	on e.employee_id = a.employee_id
	group by e.employee_id, e.employee_name
)
select
	employee_id,
	employee_name,
	total_hours,
	rank() over (order by total_hours desc) as hours_rank
from employee_totals
order by hours_rank, employee_id;


-- dense rank --
with employee_totals as (
	select e.employee_id, e.employee_name, sum(a.working_hours) as total_hours
	from employees e join attendance a on e.employee_id = a.employee_id
	group by e.employee_id, e.employee_name
)
select * from (
	select employee_id, employee_name, total_hours, 
	dense_rank() over (order by total_hours desc) as hours_rank
	from employee_totals
) ranked_employees
where hours_rank <= 3
order by hours_rank, employee_id;

-- running totals --
select employee_id, attendance_date, working_hours,
sum(working_hours) over (
	partition by employee_id 
	order by attendance_date, record_id
	rows between unbounded preceding and current row
) as running_total_hours
from attendance
order by employee_id, attendance_date, record_id;


with employee_avg_data as (
select employee_id, attendance_date, working_hours,
avg(working_hours) over (partition by employee_id) as employee_avg_hours
from attendance
)
select * from employee_avg_data
where working_hours > employee_avg_hours
order by employee_id, attendance_date;

--- Lag() / Lead() ---
select employee_id, attendance_date, working_hours, 
lag(working_hours) over (
	partition by employee_id
	order by attendance_date, record_id
) as previous_working_hours
from attendance
order by employee_id, attendance_date, record_id;

select employee_id, attendance_date, working_hours, 
(working_hours - lag(working_hours) over (
	partition by employee_id
	order by attendance_date, record_id
)) as hours_difference
from attendance
order by employee_id, attendance_date, record_id;


----- Date/Time SQL -----
select record_id, employee_id, attendance_date,
extract(Year from attendance_date) as attendance_year,
extract(month from attendance_date) as attendance_month,
extract(day from attendance_date) as attendance_day
from attendance
where attendance_date between '2026-10-02' and '2026-10-03'
order by attendance_date, record_id;

select 
	DATE_TRUNC('month',attendance_date) as attendance_month,
	count(*) as attendance_records,
	sum(working_hours) as total_working_hours,
	avg(working_hours) as avg_working_hours
from attendance group by DATE_TRUNC('month',attendance_date)
order by attendance_month;

select attendance_date, 
count(*) as attendace_records,
sum(working_hours) as total_working_hours,
avg(working_hours) as avg_working_hours
from attendance group by attendance_date
order by attendance_date;

select 
	date_trunc('day', attendance_date) as attendance_day,
	count(*) as attendance_records,
	sum(working_hours) as total_working_hours,
	avg(working_hours) as avg_working_hours
from attendance group by date_trunc('day',attendance_date)
order by attendance_day;

-- date arithmetic --
select employee_id, min(attendance_date) as first_attendance_date,
max(attendance_date) as last_attendance_date,
max(attendance_date) - min(attendance_date) as days_between
from attendance
group by employee_id
order by employee_id;

select attendance_date, employee_id, working_hours
from attendance
where attendance_date between '2026-10-01' and '2026-10-03'
order by attendance_date,employee_id;

-- interval --
select date '2026-10-01' + interval '7 day' as date_after_7_days;

select date '2026-10-01' - interval '1 month' as previous_month;

select date '2026-10-01' - interval '1 mins' as previous_min;

select timestamp '2026-10-01 09:30:00' + interval '2 days 3 hours' as result;

-- current_date / current_timestamp --
select current_date as today, current_timestamp as current_datetime, current_time as current_time;

select current_date - 3;

-- Cohort analysis --
-- A cohort is a group of entities that share a common characteristic or starting event,
-- usually within a particular time period
-- for eg., a company might group customers by the month they first purchased something and compare their behavior over time.
-- Cohort analysis is useful for understanding customer retention, product adoption, employee onboading, and user engagement.

select employee_id,
min(attendance_date) as first_attendance_Date,
date_trunc('month', min(attendance_date)) as cohort_month
from attendance
group by employee_id
order by first_attendance_date, employee_id;

-- Retention Analysis --
-- in product analytics, retention measures whether users return after their first visit or activity.
-- Step 1: Identify first attendance_date for each employee
with first_attendance as (
	select employee_id, min(attendance_date) as first_date
	from attendance group by employee_id
)
select * from first_attendance order by employee_id;

-- step 2: identify each employee who returned after their first date
with first_attendance as(
	select employee_id, min(attendance_date) as first_date
	from attendance group by employee_id
)
select f.employee_id, f.first_date, 
count(distinct a.attendance_date) as later_attendance_days,
case 
	when count(distinct a.attendance_date) > 0 then 1
	else 0
end as is_later_attendance_days_available
from first_attendance f
left join attendance a on f.employee_id = a.employee_id
and a.attendance_date > f.first_date
group by f.employee_id,f.first_date
order by f.employee_id;

-- step 3: convert data to metric
-- return_rate = (employees with later attendance / employees with recorded attendance)*100

with first_attendance as(
	select employee_id, min(attendance_date) as first_date
	from attendance group by employee_id
),
later_attendance_data as (
	select f.employee_id, f.first_date, 
	count(distinct a.attendance_date) as later_attendance_days,
	(case
		when count(distinct a.attendance_date) > 0 then 1
		else 0
	end) as is_later_attendance_days_available
	from first_attendance f
	left join attendance a on f.employee_id = a.employee_id
	and a.attendance_date > f.first_date
	group by f.employee_id,f.first_date
)
select 
	count(employee_id) as total_employees,
	sum(is_later_attendance_days_available) as employees_returned,
	(100.0 * sum(is_later_attendance_days_available) / nullif(count(employee_id),0)) as return_rate_pct
from later_attendance_data
;


select employee_id, attendance_date, working_hours,
lag(working_hours) over (partition by employee_id order by attendance_date, record_id) as previous_working_hours,
(working_hours - lag(working_hours) over (partition by employee_id order by attendance_date, record_id) ) as hours_change
from attendance
order by employee_id, attendance_date;

with employee_working_hours_difference_records as (
	select employee_id, attendance_date, working_hours,
	lag(working_hours) over (partition by employee_id order by attendance_date, record_id) as previous_working_hours,
	(working_hours - lag(working_hours) over (partition by employee_id order by attendance_date, record_id) ) as hours_change
	from attendance
)
select * from employee_working_hours_difference_records
where hours_change < 0
order by employee_id, attendance_date;

/*
For each employee, calculate:
- total_attendance_records
- decreased_records — number of records where working hours were lower than on the previous recorded date
- increase_records — number of records where working hours were higher than on the previous recorded date
- unchanged_records — number of records where working hours were unchanged compared with the previous record
*/

with 
employee_attendance_records as (
	select employee_id, count(attendance_date) as total_attendance_records
	from attendance
	group by employee_id
),
employee_working_hours_difference_records as (
	select employee_id, attendance_date, working_hours,
	lag(working_hours) over (partition by employee_id order by attendance_date, record_id) as previous_working_hours,
	(working_hours - lag(working_hours) over (partition by employee_id order by attendance_date, record_id) ) as hours_change
	from attendance
)
select ear.employee_id, 
ear.total_attendance_records,
coalesce(sum(case when ewhdr.hours_change < 0 then 1 else 0 end),0) as decreased_records,
coalesce(sum(case when ewhdr.hours_change > 0 then 1 else 0 end),0) as increase_records,
coalesce(sum(case when ewhdr.hours_change = 0 then 1 else 0 end),0) as unchanged_records
from 
employee_attendance_records ear
left join employee_working_hours_difference_records ewhdr
on ear.employee_id = ewhdr.employee_id
group by ear.employee_id, ear.total_attendance_records
order by ear.employee_id;


/*
Suppose HR wants to classify each employee's attendance pattern based on their recorded working hours:
- Declining: More decreases than increases.
- Improving: More increases than decreases.
- Stable: Equal numbers of increases and decreases.
For this exercise, we'll use the decrease and increase counts you calculated in the previous query.
Your task
Extend your query to return these columns:
- employee_id
- decreased_records
- increased_records
- attendance_trend
*/

with 
employee_attendance_records as (
	select employee_id, count(attendance_date) as total_attendance_records
	from attendance
	group by employee_id
),
employee_working_hours_difference_records as (
	select employee_id, attendance_date, working_hours,
	lag(working_hours) over (partition by employee_id order by attendance_date, record_id) as previous_working_hours,
	(working_hours - lag(working_hours) over (partition by employee_id order by attendance_date, record_id) ) as hours_change
	from attendance
),
employee_attendace_trend_data as (
	select ear.employee_id, 
	ear.total_attendance_records,
	coalesce(sum(case when ewhdr.hours_change < 0 then 1 else 0 end),0) as decreased_records,
	coalesce(sum(case when ewhdr.hours_change > 0 then 1 else 0 end),0) as increase_records,
	coalesce(sum(case when ewhdr.hours_change = 0 then 1 else 0 end),0) as unchanged_records
	from 
	employee_attendance_records ear
	left join employee_working_hours_difference_records ewhdr
	on ear.employee_id = ewhdr.employee_id
	group by ear.employee_id, ear.total_attendance_records
)
select employee_id, decreased_records, increase_records,
case 
	when total_attendance_records < 2 then 'Insufficient data'
	when decreased_records > increase_records then 'Declining'
	when decreased_records < increase_records then 'Improving'
	else 'Stable'
end as attendance_trend
from employee_attendace_trend_data
order by employee_id;


/*
HR wants to identify the employee who has recorded the most total working hours.
Write a query that returns:
- employee_id
- employee_name
- total_working_hours
- employee_rank
Requirements:
1. Calculate total working hours per employee.
2. Join to employees to retrieve employee names.
3. Use RANK() to rank employees by total working hours in descending order.
4. If two employees have the same total, they should receive the same rank.
*/

select e.employee_id, e.employee_name,
sum(a.working_hours) as total_working_hours, 
rank() over (order by sum(a.working_hours) desc) as employee_rank
from employees e
left join attendance a on e.employee_id = a.employee_id
group by e.employee_id, e.employee_name
having sum(a.working_hours) is not null
order by employee_rank,e.employee_id;


with employee_total_working_data as (
	select employee_id, sum(working_hours) as total_working_hours
	from attendance
	group by employee_id
)
select e.employee_id, e.employee_name, etwd.total_working_hours,
rank() over (order by etwd.total_working_hours desc) as employee_rank
from employees e
join employee_total_working_data etwd
on e.employee_id = etwd.employee_id
order by employee_rank, employee_id;

/*
HR wants the top two employees by total working hours within each department.
Your output should contain:
- department_name
- employee_id
- employee_name
- total_working_hours
- department_rank
Requirements:
1. Calculate total working hours per employee.
2. Include the employee's department.
3. Use a window function with PARTITION BY department_id so ranking restarts in each department.
4. Return employees ranked in the top two positions.
*/

with employee_total_working_data as (
	select e.employee_id,e.employee_name, d.department_name, d.department_id,
	sum(working_hours) as total_working_hours
	from attendance a
	join employees e
	on a.employee_id = e.employee_id
	join departments d
	on e.department_id = d.department_id
	group by e.employee_id, d.department_id, d.department_name	
),
department_ranking as (
	select department_name,employee_id, employee_name, total_working_hours,
	row_number() over (partition by department_id order by total_working_hours desc, employee_id) as department_rank
	from employee_total_working_data
)
select * from department_ranking
where department_rank <= 2
order by department_name, department_rank;

/*
HR now wants to identify employees whose total working hours are greater than the average total working hours of employees in their own department.
Return these columns:
- department_name
- employee_id
- employee_name
- total_working_hours
- department_avg_hours
*/

with employee_total_working_data as (
	select e.employee_id,e.employee_name, d.department_name, d.department_id,
	sum(working_hours) as total_working_hours
	from attendance a
	join employees e
	on a.employee_id = e.employee_id
	join departments d
	on e.department_id = d.department_id
	group by e.employee_id, d.department_id, d.department_name	
),
department_avg_data as (
	select department_id,
	avg(total_working_hours) as department_avg_hours
	from employee_total_working_data
	group by department_id
)
select etwd.department_name,etwd.employee_id,etwd.employee_name,
etwd.total_working_hours, dag.department_avg_hours from 
employee_total_working_data etwd
join department_avg_data dag
on etwd.department_id = dag.department_id
where etwd.total_working_hours > dag.department_avg_hours;


/*
HR wants to know which calendar date had the highest total working hours across all employees.
Write a query that returns:
- attendance_date
- total_working_hours
- daily_rank
*/

with daily_attendance_records as (
	select distinct(attendance_date),
	sum(working_hours) over (partition by attendance_Date) total_working_hours
	from attendance 
),
ranked_daily_attendance_records as (
	select *, rank() over (order by total_working_hours desc) as daily_rank
	from daily_attendance_records
)
select * from ranked_daily_attendance_records
where daily_rank = 1;

/*
Now let's turn the daily totals into a metric that helps HR compare days.
Write a query returning:
- attendance_date
- total_working_hours
- percentage_of_total_hours
- running_total_hours
*/

with daily_attendance_records as (
	select attendance_date,
	sum(working_hours) as total_working_hours
	from attendance
	group by attendance_date
),
daily_attendance_running_totals as (
	select attendance_date, total_working_hours,
	sum(total_working_hours) over (order by attendance_date) running_total_hours,
	sum(total_working_hours) over () as all_hours 
	from daily_attendance_records
)
select attendance_date,total_working_hours,running_total_hours, 
(100.0*total_working_hours/all_hours) as percentage_of_total_hours
from daily_attendance_running_totals
order by attendance_date; 

/*
HR wants to understand whether total working hours are increasing or decreasing from one recorded date to the next.
Extend your query to include:
- previous_day_total_hours
- change_from_previous_day
- percentage_change_from_previous_day
*/

with daily_attendance_records as (
	select attendance_date,
	sum(working_hours) as total_working_hours
	from attendance
	group by attendance_date
),
daily_attendance_running_totals as (
	select attendance_date, total_working_hours,
	sum(total_working_hours) over (order by attendance_date) running_total_hours,
	lag(total_working_hours) over (order by attendance_date) as previous_day_total_hours
	from daily_attendance_records
)
select attendance_date,total_working_hours, previous_day_total_hours,
(total_working_hours - previous_day_total_hours) as change_from_previous_day,
round(100.0 * (total_working_hours - previous_day_total_hours)/nullif(previous_day_total_hours,0),2) as percentage_change_from_previous_day
from daily_attendance_running_totals
order by attendance_date; 


/*
HR wants to flag dates when total working hours were more than 20% below the average daily working hours across the recorded dates.
Return:
- attendance_date
- total_working_hours
- average_daily_hours
- percentage_below_average
- is_unusually_low
*/

with 
total_attendance_records as (
	select attendance_date, sum(working_hours) as total_working_hours
	from attendance group by attendance_Date
),
cumulative_attendance_records as (
	select attendance_date, total_working_hours,
	avg(total_working_hours) over () as average_daily_hours
	from total_attendance_records
),
percentage_cumulative_attendance_records as ( 
	select attendance_date, total_working_hours, average_daily_hours, 
	(100.0 * (total_working_hours - average_daily_hours) / nullif(average_daily_hours,0)) as percentage_deviation_from_average 
	from cumulative_attendance_records
)
select attendance_date, total_working_hours, average_daily_hours, percentage_deviation_from_average,
case 
	when percentage_deviation_from_average < -20 then TRUE
	else FALSE
end as is_unusually_low
from percentage_cumulative_attendance_records
order by attendance_date;

/*
a query that returns only employee-date combinations with more than one attendance record, 
including the employee ID, attendance date, and number of records.
*/

select employee_id, attendance_date, count(record_id)
from attendance 
group by employee_id, attendance_date
having count(record_id)>1
order by employee_id, attendance_date;

-- query to find employees who have no records at all in the attendance table

select employee_id, employee_name
from employees e
where employee_id not in (select distinct(employee_id) from attendance);

select e.employee_id, e.employee_name
from employees e
where not exists (select 1 from attendance a where a.employee_id = e.employee_id)


--a query to find all attendance records with missing working hours
select record_id, employee_id, attendance_date, working_hours
from attendance where working_hours is null;

/*
HR wants to identify attendance records that are either:
- Missing working hours, or
- Have working hours outside the expected range of 0 to 16 hours, inclusive.
*/

select record_id, employee_id, attendance_date, working_hours
from attendance
where working_hours is null
or working_hours not between 0 and 16;

/*
HR wants a department-level report containing:
- department_name
- total_attendance_records
- missing_hours_records
- out_of_range_records
*/

with employee_attendance_discrepancy_records as (
	select employee_id, 
	count(record_id) as total_employee_attendance_records,
	sum(case when working_hours is null then 1 else 0 end) as employee_missing_hours_records,
	sum(case when working_hours < 0 or working_hours > 16 then 1 else 0 end) employee_out_of_range_records
	from attendance
	group by employee_id
)
select d.department_name, 
coalesce(sum(total_employee_attendance_records),0) as total_attendance_records, 
coalesce(sum(employee_missing_hours_records),0) as missing_hours_records,
coalesce(sum(employee_out_of_range_records),0) as out_of_range_records
from 
departments d
left join employees e on e.department_id = d.department_id
left join employee_attendance_discrepancy_records eadr on eadr.employee_id = e.employee_id
group by d.department_id;

-- identify employees who have attendance records on fewer than two distinct dates

select a.employee_id, e.employee_name,count(distinct attendance_date) distinct_attendance_days
from attendance a
join employees e on a.employee_id = e.employee_id
group by a.employee_id, e.employee_name
having count(distinct attendance_date) < 2;

/*
HR wants an employee attendance performance report with one row per employee containing:
- employee_id
- employee_name
- department_name
- total_attendance_days
- total_working_hours
- average_working_hours
- department_rank — rank employees by total working hours within their department, highest first.
*/

select e.employee_id, e.employee_name, d.department_name,
coalesce(sum(working_hours),0) as total_working_hours,
round(avg(working_hours),2) as average_working_hours,
count(distinct attendance_date) as total_working_days,
rank() over (partition by e.department_id order by coalesce(sum(working_hours),0) desc) as department_rank
from employees e
left join attendance a on e.employee_id = a.employee_id
left join departments d on d.department_id = e.department_id
group by e.employee_id, e.employee_name, d.department_name
order by e.department_id, department_rank;

------------ indexes ---------------
-- index is a database structure that helps sql find rows without having to examine every row in a table.
-- an index is not a guarantee of faster execution. 
-- PostgreSQL's query selector decides whether using an index is more efficient that scanning the table

select * from attendance where employee_id=101;

create index idx_attendance_employee_id on attendance (employee_id);

select tablename, indexname, indexdef
from pg_indexes
where schemaname = 'public'
and tablename in ('employees','departments','attendance')
order by tablename,indexname;

select * from pg_indexes;

explain (analyze,buffers) select * from attendance where employee_id=101;

explain select * from attendance;

set enable_seqscan=off;
explain (analyze, buffers) select * from attendance where employee_id=101;
reset enable_seqscan;

---- Normalization -----
-- normalization is a set of rules for structuring relational tables to reduce redundancy and prevent anomalies
-- First rule is "First Normal Form" (1NF) - Each column should contain a single value for each row, rather than a list of values
-- "Second Normal Form" (2NF) - To understand this, we need to understand "functional dependency"
-- functional dependency means that one attribute or a group of attributes determines another attribute
-- for eg: employee_id -> employee_name
-- Rule for 2NF: A table must first satisfy 1NF, and every non-key attribute must depend on the whole candidate key, not just part of a composite key.
-- "Third Normal Form" (3NF): addresses a different problem: transitive dependency
-- transitive dependency - a non-key attribute depends on another non-key attribute rather than directly on the key
-- clubbing department names into employees causes this issue as if a department name is changed, we will need to update every location
-- maintaining seperate tables fixed this issue.
-- Rule for 3NF: A table must satisfy 2NF, and non-key attribute must not depend transitively on a candidate key through another non-key attribute. 


---- Transactions ------
-- A transaction is a group of database operations treated as one logical unit of work. 
-- The goal is to ensure that the operation succeeds together or if something goes wrong, their changes can be rolled back.
-- 4 ACID properties
---- Atomicity: All operations in the transaction succeed together, or their changes are rolled back.
---- Consistency: The transaction preserves the database rules and regulations.
---- Isolation: Concurrent transactions are controlled so they dont intervene in ways prohibited by the chosen isolation level.
---- Durability: Once committed, chanages are expected to persist even after a crash, subject to database's durability configurations.

BEGIN;

UPDATE employees
SET department_id = 30
WHERE employee_id = 101;

SELECT
    e.employee_id,
    e.employee_name,
    d.department_name
FROM employees e
JOIN departments d
    ON e.department_id = d.department_id
WHERE e.employee_id = 101;

rollback;


----- Query Execution and optimization

explain (analyze,buffers) select * from attendance where employee_id=101;

analyze attendance;

EXPLAIN (ANALYZE, BUFFERS)
SELECT
    d.department_name,
    SUM(a.working_hours) AS total_hours
FROM departments d
JOIN employees e
    ON d.department_id = e.department_id
JOIN attendance a
    ON e.employee_id = a.employee_id
GROUP BY d.department_name
ORDER BY total_hours DESC;

analyze employees;
analyze attendance;
analyze departments;

EXPLAIN (ANALYZE, BUFFERS)
SELECT *
FROM attendance
WHERE employee_id = 101
  AND attendance_date >= DATE '2026-10-02';
