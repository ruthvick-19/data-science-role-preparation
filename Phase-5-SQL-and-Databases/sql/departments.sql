create table departments (
	department_id integer primary key,
	department_name varchar(50) not null unique
);

insert into departments (department_id,department_name) 
values 
(10,'HR'),
(20,'IT'),
(30,'Finance');

insert into departments (department_id,department_name)
values (40,'Doctor');

select * from departments;

select 
	department_id as id,
	department_name as department
from departments;

select * from departments where department_id='30';

select department_id, department_name from departments order by department_name ASC;

select * from departments order by department_id limit 2;

select department_name from departments where department_id > 10 order by department_id desc limit 2;

select * from departments where department_id in (10,30);

select * from departments where department_name like 'F%';

select * from departments where department_name ilike 'it';

select department_id,department_name from departments 
where 
department_id between 10 and 30 
and department_name <> 'HR'
order by department_id desc;

select department_name from departments
where department_id in (10,20,30)
and department_name <> 'HR'
order by department_id desc
limit 1;