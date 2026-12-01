######Keyword para
#1. To neglact positional parameter 
#2. Assign value to para in function call 
#3. Name of parameter in function definition 
# and function call should be same
#4. Flow from right to left    
def emp(id, name, sal, dept):
    print('ID:', id)
    print('NAME:', name)
    print('SALARY:', sal)
    print('DEPT:', dept)

emp(101, 'Vishal', 15000, 'IT')
print('#####################')
emp(name='Aditya', dept='Admin', id=102, sal=20000)
print('###################')
emp(103, 'Mihir', dept='HR', sal=45000)
