![Alt text](/images/one.jpeg)
![Alt text](/images/two.jpeg)
![Alt text](/images/three.jpeg)

# MySQL DATEDIFF() Function

The `DATEDIFF(expr1, expr2)` function returns the difference between two dates, expressed as a value in **days**.  

- **Formula:** `expr1 − expr2`  
- **Inputs:** `expr1` and `expr2` must be date or date-and-time expressions.  
- **Note:** Only the **date parts** of the values are used in the calculation (time is ignored).

---

## Examples

```sql
mysql> SELECT DATEDIFF('2007-12-31 23:59:59','2007-12-30');
-> 1
```
[Case1: Consecutive Record check](https://leetcode.com/problems/average-time-of-process-per-machine/description/?envType=study-plan-v2&envId=top-sql-50)

[Case2: Three table join](https://leetcode.com/problems/students-and-examinations/description/?envType=study-plan-v2&envId=top-sql-50)



[Window Function Part 1](/pdf/Window_Function.pdf)