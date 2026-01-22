-- You have access to data from an electricity billing system, detailing the 
--electricity usage and cost for specific households over billing 
--periods in the years 2023 and 2024. Your objective is to 
--present the total electricity consumption, total cost 
--and average monthly consumption for each household per year display the output in ascending order of each household id & year of the bill.


select household_id,Substring(billing_period,1,4) as bill_year,
sum(consumption_kwh) as consumption_kwh,sum(total_cost) as total_cost,
avg(consumption_kwh) as avg_consumption_kwh
from electricity_bill
group by household_id, Substring(billing_period,1,4)
order by household_id;