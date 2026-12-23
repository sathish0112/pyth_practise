
def find_max(emp_name,salary):
    max= salary[i]
    for i in range(0,len(salary)):
        if salary[i]>max:
            max=salary[i]
    return emp_name[i]
emp_name = ["ram","sathish","divya","harani"]
salary = [45000,50000,25000,8000]
find_max(emp_name,salary)