CREATE TABLE public.customer_churn (
    "RowNumber" INTEGER NOT NULL UNIQUE,
    "CustomerId" BIGINT PRIMARY KEY,
    "Surname" VARCHAR(100) NOT NULL,
    "CreditScore" INTEGER NOT NULL,
    "Geography" VARCHAR(20) NOT NULL,
    "Gender" VARCHAR(10) NOT NULL,
    "Age" SMALLINT NOT NULL,
    "Tenure" SMALLINT NOT NULL,
    "Balance" NUMERIC(12,2) NOT NULL,
    "NumOfProducts" SMALLINT NOT NULL,
    "HasCrCard" SMALLINT NOT NULL
        CHECK ("HasCrCard" IN (0, 1)),
    "IsActiveMember" SMALLINT NOT NULL
        CHECK ("IsActiveMember" IN (0, 1)),
    "EstimatedSalary" NUMERIC(12,2) NOT NULL,
    "Exited" SMALLINT NOT NULL
        CHECK ("Exited" IN (0, 1))
);

select * from public.customer_churn limit 5;

select count(*) as total_records from public.customer_churn;

select count(*) as total_records,
count (distinct "CustomerId") as unique_customers,
count (distinct "RowNumber") as unique_row_numbers
from public.customer_churn;

select "Exited",
count(*) as customer_count, 
round(
	count(*) * 100.0 / (select count(*) from public.customer_churn),2
) as percentage
from public.customer_churn
group by "Exited" order by "Exited";

select 
count(*) filter (where "CustomerId" is null) as missing_customer_ids,
count(*) filter (where "CreditScore" is null) as missing_credit_scores,
count(*) filter (where "Geography" is null) as missing_geography,
count(*) filter (where "Exited" is null) as missing_churn_labels
from public.customer_churn;

--- Univariate analysis ---
select 
	count(*) as total_customers,
	count(*) filter (where "Exited" = 1) as churned_customers,
	count(*) filter (where "Exited" = 0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn;

select 
	"Geography",
	count(*) as total_customers,
	count(*) filter (where "Exited"=1) as churned_customers,
	count(*) filter (where "Exited"=0) as retained_customers,
	round(count(*) filter(where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
group by "Geography"
order by churn_rate_percentage desc;

select 
	case
		when "Age" < 25 then '18-24'
		when "Age" < 35 then '25-34'
		when "Age" < 45 then '35-44'
		when "Age" < 55 then '45-54'
		when "Age" < 65 then '55-64'
		else '65+'
	end as age_group,
	count (*) as total_customers,
	count(*) filter (where "Exited" = 1) as churned_customers,
	count(*) filter (where "Exited" = 0) as retained_customers,
	round(count(*) filter (where "Exited" = 1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
group by age_group
order by 
	Min("Age");
	
select 
	case 
		when "IsActiveMember" = 1 then 'Active'
		else 'Inactive'
	end as membership_status,
	count(*) as total_customers,
	count(*) filter (where "Exited"=1) as churned_customers,
	count(*) filter (where "Exited"=0) as retained_customers,
	round(count(*) filter (where "Exited"=1)*100.0/count(*) ,2) as churn_rate_percentage
from public.customer_churn
group by "IsActiveMember"
order by "IsActiveMember" Desc;

select 
	"NumOfProducts" as number_of_products,
	count(*) as total_customers,
	count(*) filter (where "Exited"=1) as churned_customers,
	count(*) filter (where "Exited"=0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
group by "NumOfProducts"
order by "NumOfProducts";
	
select 
	case
		when "CreditScore" < 500 then 'Poor'
		when "CreditScore" < 600 then 'Fair'
		when "CreditScore" < 700 then 'Good'
		when "CreditScore" < 800 then 'Very Good'
		else 'Excellent'
	end as credit_score_group,
	count(*) as total_customers,
	count(*) filter (where "Exited"=1) as churned_customers,
	count(*) filter (where "Exited"=0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0/count(*),2) as churn_rate_percentage
from public.customer_churn
group by credit_score_group
order by min("CreditScore");

select 
	case
		when "Balance" = 0 then 'Zero Balance'
		when "Balance" <= 50000 then 'Low'
		when "Balance" <= 100000 then 'Medium'
		when "Balance" <= 150000 then 'High'
		else 'Very High'
	end as balance_group,
	count(*) as total_customers,
	count(*) filter (where "Exited"=1) as churned_customers,
	count(*) filter (where "Exited"=0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
group by balance_group
order by min("Balance");

--- Multivariate Analysis---
select "Geography",
	case
		when "Age" < 25 then '18-24'
		when "Age" < 35 then '25-34'
		when "Age" < 45 then '35-44'
		when "Age" < 55 then '45-54'
		when "Age" < 65 then '55-64'
		else '65+'
	end as age_group,
	case 
		when "IsActiveMember" = 1 then 'Active'
		else 'Inactive'
	end as membership_status,
	count(*) as total_customers,
	count(*) filter (where "Exited" = 1) as churned_customers,
	count(*) filter (where "Exited" = 0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
group by "Geography", age_group, membership_status
order by "Geography",min("Age"),membership_status;
	
-- Germany analysis --
select 
	case
		when "IsActiveMember" = 1 then 'Active'
		else 'Inactive'
	end as membership_status,
	count(*) as total_customers,
	count(*) filter (where "Exited" = 1) as churned_customers,
	count(*) filter (where "Exited" = 0) as retained_customers,
	round(count(*) filter (where "Exited"=1) * 100.0 / count(*),2) as churn_rate_percentage
from public.customer_churn
where "Geography" = 'Germany'
group by "IsActiveMember"
order by "IsActiveMember" Desc;