#function to calculate tax on salary 
def calculate_tax(salary):
    if salary > 40000:
        return salary * 0.36
    elif salary >= 15000:
        return salary * 0.26
    else:
        return salary * 0.18


# func to calculate bonus
def cal_bonus(salary, years):
    if years >= 5:
        bonus = salary * 10/100
        return bonus
    elif years >= 2:
        bonus = salary * 5/100
        return bonus
    else:
        return 0

# function for UIF
def cal_uif(salary):
    uif = salary * 1/100
    return min(uif, 148.72) # creating a max limit for the deduction


# function to print payslip
def print_payslip(name, salary, years):
    tax = calculate_tax(salary)
    bonus = float(cal_bonus(salary, years))
    calculated_uif = cal_uif(salary)
    net_pay = salary - tax - calculated_uif + bonus

    print("\n"+ "=" * 40)
    print(f"DATABRIDGE SOLUTIONS - PAYSLIP")
    print("=" * 40)
    print(f"Employee: {name}")
    print(f"Gross Pay: {salary:.2f}")
    print(f"Tax deduction: R{tax:.2f}")
    print(f"UIF deduction: R{calculated_uif:.2f}")
    print(f"Bonus: R{bonus:.2f}")
    print(f"Net Pay: R{net_pay:.2f}")
    print("=" * 40 + "\n")


# collecting inputs from user - storing in LISTS
names = []
salaries = []
years_employed = []

num_employees = int(input("How many employees are you processing: "))

for employee in range(num_employees):
    print(f"\n--- Employee {employee + 1} ---")
    name = input("Enter employee name: ")
    salary = float(input("Enter employee salary: R"))
    years = int(input("Enter years employed: "))

    # updating lists
    names.append(name)
    salaries.append(salary)
    years_employed.append(years)

for employee in range(len(names)):
    print_payslip(names[employee], salaries[employee], years_employed[employee])
