-- SQLite
select * from transactions where type ='DEBIT';
SELECT type, COUNT(*)
FROM transactions
GROUP BY type;