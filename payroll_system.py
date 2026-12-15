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
        return ("No bonus")


# function to print payslip
def print_payslip(name, salary, years):
    tax = calculate_tax(salary)
    bonus = cal_bonus(salary, years)
    net_pay = salary - tax + bonus

    print("=" * 40)
    print(f"DATABRIDGE SOLUTIONS - PAYSLIP")
    print("=" * 40)
    print(f"Employee: {name}")
    print(f"Gross Pay: {salary}")
    print(f"Tax deduction: R{tax}")
    print(f"Bonus: R{bonus}")
    print(f"Net Pay: R{net_pay}")
    print("=" * 40)
