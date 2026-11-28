# Telecommunications Cost Optimization System

## 1. Problem Statement
The Telecommunications Cost Optimization System is designed to evaluate multiple mobile recharge plans based on user requirements, including data usage, call usage, SMS limits, plan validity, and budget constraints. The system calculates excess usage charges, compares eligible plans, and identifies the most economical plan that satisfies the user's requirements.

## 2. Objectives
- Evaluate multiple mobile recharge plans.
- Compare plans based on data, calls, and SMS usage.
- Check plan validity requirements.
- Verify whether plans fit within the user's budget.
- Calculate additional charges for excess usage.
- Identify eligible mobile plans.
- Select the most economical eligible plan.

## 3. Input Requirements
The system accepts the following details:

- User Name
- Monthly Data Requirement
- Call Usage
- SMS Requirement
- Required Plan Validity
- Maximum Budget
- Available Mobile Plan Details

## 4. Plan Cost Calculation
The total mobile plan cost is calculated using the following components:

- **Base Plan Cost:** Original price of the selected recharge plan.
- **Excess Data Charges:** Additional charges for data usage beyond the included limit.
- **Excess Call Charges:** Additional charges for calls exceeding the plan limit.
- **Excess SMS Charges:** Additional charges for SMS usage beyond the allowed limit.

**Total Plan Cost = Base Plan Cost + Excess Data Charges + Excess Call Charges + Excess SMS Charges**

## 5. Plan Eligibility
A mobile plan is considered eligible if it satisfies the following conditions:

- Included data meets the required data usage.
- Call allowance meets the required call usage.
- SMS allowance meets the required SMS requirement.
- Plan validity meets the required duration.
- Total cost does not exceed the user's budget.

## 6. Cost Optimization
The system compares all eligible plans and identifies the most economical option based on:

- Lowest total cost.
- Required usage coverage.
- Validity requirements.
- Budget limitations.

## 7. Technologies Used
- Programming Language: Python
- Concepts Used:
  - Variables and Data Types
  - Conditional Statements
  - Loops
  - Lists and Dictionaries
  - Functions
  - Arithmetic Operations
  - Sorting
  - Comparison Operations

## 8. Algorithm
1. Start the program.
2. Enter user requirements.
3. Accept data, call, and SMS usage details.
4. Enter required plan validity and budget.
5. Store the available mobile recharge plans.
6. Calculate excess usage charges for each plan.
7. Calculate the total cost of each plan.
8. Check plan eligibility based on usage, validity, and budget.
9. Compare all eligible plans.
10. Identify the most economical eligible plan.
11. Display plan comparison results.
12. Display the recommended mobile plan.
13. Stop the program.

## 9. Expected Output
The program displays:
- User requirements.
- Available mobile plan details.
- Base plan costs.
- Excess usage charges.
- Total cost of each plan.
- Eligible and ineligible plans.
- Budget validation results.
- Most economical eligible plan.

## 10. Conclusion
This project demonstrates how Python can be used to optimize telecommunications expenses by comparing multiple mobile plans. It calculates excess usage charges, validates user requirements, checks budget constraints, and identifies the most economical eligible mobile plan.
