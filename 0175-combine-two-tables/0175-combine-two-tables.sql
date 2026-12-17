# Write your MySQL query statement below
select p.firstName ,p.lastName,c.city,c.state from person p left join address c on p.personId=c.personId;