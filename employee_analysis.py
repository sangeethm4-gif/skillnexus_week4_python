import pandas as pd

data={
    'Name':['Arun','Priya','Sam','Hari','Ragul'],
    'Department':['HR','IT','IT','HR','FINANCE'],
    'Salary':[25000,35000,45000,55000,65000]

}

df=pd.DataFrame(data)

df.to_csv('employees.csv',index=False)

df=pd.read_csv('employees.csv')

print('----------EMPLOYEE DETAILS----------')
print(df)

print('\nAverage salary: ')
print(df['Salary'].mean())

print('DEPARTMENT COUNT: ')
print(df['Department'].value_counts())

print('\nEMPLOYEES EARNING ABOVE 30000: ')
filtered=df[df['Salary']>30000]
print(filtered)

filtered.to_csv('High_salary_employees.csv',index=False)

print('\nFILTERED DATA EXPORTED SUCCESSFULLY')