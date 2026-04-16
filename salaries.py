import csv

work_data = [

    {"Name" : "Fortune", "Job" : "Corporate Manager", "Month Salary" : 125000},
    {"Name": "Shacqueil", "Job" : "Systems Engineer", "Month Salary" : 12000},
    {"Name": "Hermisch", "Job" : "Network Engineer", "Month Salary" : 10000},
    {"Name": "Marshiashto", "Job" : "Network Engineer", "Month Salary" : 10000},
    {"Name": "Ramon", "Job" : "Motor Vehicle Engineer", "Month Salary" : 8000},
    {"Name": "Marlon", "Job" : "Civil Engineer", "Month Salary" : 15000},
    {"Name": "Mario", "Job" : "Structural Engineer", "Month Salary" : 15000},
]

with open("shareholders.csv", mode = 'w', newline = '') as f:
    headers = ['Name', 'Job', 'Month Salary']
    writer = csv.DictWriter(f, fieldnames = headers)
    writer.writeheader()
    writer.writerows(work_data)

print('Done ')

with open("shareholders.csv", mode = 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(f'{row["Name"]} works as {row["Job"]} and earns ${row["Month Salary"]} \n')

print('Done ')