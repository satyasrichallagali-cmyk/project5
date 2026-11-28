
# Multi-Plan Telecommunications Cost Optimization

print("===== MOBILE PLAN COMPARISON SYSTEM =====")

# Mobile plans: Name, Price, Data, Validity
plans = [
    ["Plan A", 199, 2, 28],
    ["Plan B", 299, 3, 28],
    ["Plan C", 399, 5, 56],
    ["Plan D", 499, 6, 84]
]

# User requirements
usage = float(input("Enter required data usage in GB: "))
required_days = int(input("Enter required validity in days: "))
budget = float(input("Enter your budget: "))

best_plan = ""
lowest_cost = budget + 1

print("\n===== AVAILABLE MOBILE PLANS =====")

# Compare all plans
for plan in plans:

    name = plan[0]
    price = plan[1]
    data = plan[2]
    validity = plan[3]

    # Calculate extra data charges
    if usage > data:
        extra_data = usage - data
        extra_charge = extra_data * 20
    else:
        extra_data = 0
        extra_charge = 0

    total_cost = price + extra_charge

    print("\nPlan:", name)
    print("Price: Rs.", price)
    print("Data:", data, "GB")
    print("Validity:", validity, "days")
    print("Extra Charges: Rs.", round(extra_charge, 2))
    print("Total Cost: Rs.", round(total_cost, 2))

    # Check eligibility
    if validity >= required_days and total_cost <= budget:

        print("Status: Eligible")

        # Find economical plan
        if total_cost < lowest_cost:
            lowest_cost = total_cost
            best_plan = name

    else:
        print("Status: Not Eligible")

# Display best plan
print("\n===== FINAL RESULT =====")

if best_plan != "":
    print("Best Mobile Plan:", best_plan)
    print("Total Cost: Rs.", round(lowest_cost, 2))
    print("Remaining Budget: Rs.", round(budget - lowest_cost, 2))

else:
    print("No suitable mobile plan found within your budget.")

print("\nPlan Comparison Completed")
