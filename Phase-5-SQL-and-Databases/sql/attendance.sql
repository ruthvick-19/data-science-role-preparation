create table attendance (
	record_id integer primary key,
	employee_id integer not null references employees(employee_id),
	attendance_date date not null,
	working_hours numeric(4,2)
);

INSERT INTO attendance
    (record_id, employee_id, attendance_date, working_hours)
VALUES
    (1, 101, '2026-10-01', 8.00),
    (2, 102, '2026-10-01', 7.50),
    (3, 103, '2026-10-01', 9.00),
    (4, 101, '2026-10-02', 7.00),
    (5, 104, '2026-10-02', 8.50),
    (6, 105, '2026-10-02', 6.00),
    (7, 106, '2026-10-03', 8.00),
    (8, 102, '2026-10-03', 8.50),
    (9, 103, '2026-10-03', 7.50),
    (10, 101, '2026-10-04', 8.00);

select * from attendance;

select sum(working_hours) as total_working_hours from attendance;

select employee_id, sum(working_hours) as total_hours
from attendance 
group by employee_id
order by employee_id;

select avg(working_hours) as average_working_hours
from attendance;

select 
employee_id, 
avg(working_hours) as average_hours, 
count(*) no_of_days_worked
from attendance
group by employee_id
order by employee_id;

select 
min(working_hours) as minimum_hours,
max(working_hours) as maximum_hours
from attendance;

select 
count(*) as record_count,
sum(working_hours) as total_hours,
avg(working_hours) as average_hours,
min(working_hours) as minimum_hours,
max(working_hours) as maximum_hours
from attendance;

select 
employee_id,
sum(working_hours) as total_hours,
avg(working_hours) as average_hours
from attendance
group by employee_id
order by employee_id;

select employee_id, sum(working_hours) as total_hours
from attendance
group by employee_id
having sum(working_hours) > 15
order by total_hours desc;

select employee_id,
sum(working_hours) as total_hours 
from attendance
where attendance_date >= '2026-10-02'
group by employee_id
having sum(working_hours) > 10
order by total_hours desc;

select employee_id, sum(working_hours) as total_hours
from attendance
group by employee_id
having sum(working_hours) > 10
order by total_hours desc;

select 
	employee_id, 
	sum(working_hours) as total_hours,
	avg(working_hours) as average_hours,
	count(working_hours) as number_of_days
from
	attendance
group by 
	employee_id
having
	avg(working_hours) >= 8
order by average_hours desc;

select 
	employee_id,
	count(*) as attendance_count,
	sum(working_hours) as total_hours,
	avg(working_hours) as average_hours
from
	attendance
group by
	employee_id
having
	count(working_hours) >= 2
and 
	sum(working_hours) > 15
order by 
	total_hours desc;

select
	record_id,
	employee_id,
	working_hours,
	case
		when working_hours < 7 then 'Short Day'
		when working_hours < 8.5 then 'Standard Day'
		else 'Long Day'
	end   as day_category
from attendance
order by record_id;

select record_id, working_hours, coalesce(working_hours,0) as hours_for_calculation
from attendance order by record_id;

select 
	record_id, 
	employee_id,
	working_hours,
	case
		when working_hours is null then 'Missing Hours'
		when working_hours < 7 then 'Short Day'
		when working_hours < 8.5 then 'Standard Day'
		else 'Long Day'
	end as day_category
from 
	attendance
order by record_id;


select 
	case
		when working_hours is null then 'Missing Hours'
		when working_hours < 7 then 'Short Day'
		when working_hours < 8.5 then 'Standard Day'
		else 'Long Day'
	end as day_category,
	count(record_id) as record_count
from 
	attendance
group by day_category;
		
