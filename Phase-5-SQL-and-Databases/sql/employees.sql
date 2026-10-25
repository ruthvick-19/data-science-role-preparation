create table employees (
	employee_id integer primary key,
	employee_name varchar(100) not null,
	department_id integer references departments(department_id)
);

insert into employees (employee_id,employee_name,department_id)
values
	(101,'Arun',10),
	(102,'Priya',20),
	(103,'Rahul',10),
	(104,'Sneha',30),
	(105,'Vikram',20),
	(106,'Ananya',10);

insert into employees (employee_id,employee_name, department_id)
values (107, 'Aasritha',40);

select * from employees;

select count(department_id) as total_employees
from employees;

select count(distinct department_id) as total_employees
from employees;

select department_id, count(*) as employee_count
from employees
group by department_id
order by department_id;

select department_id, count(*) as employee_count
from employees
group by department_id
order by employee_count desc;