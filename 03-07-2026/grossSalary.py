# 1. Start with our family total pools at 0
total_family_gross = 0
total_family_tax = 0
total_family_net = 0

# Define a flat tax rate (10% = 0.10)
TAX_RATE = 0.10

# 2. Ask how many family members are working
total_members = int(input("How many working family members are there? "))

# 3. Loop through each member
for member in range(1, total_members + 1):
    print("\n--- Details for Family Member", member, "---")
    
    # Take individual income inputs
    basic = float(input("Enter Basic Salary: "))
    hra = float(input("Enter HRA: "))
    allowance = float(input("Enter Other Allowances: "))
    
    # Step A: Calculate individual Gross Salary
    member_gross = basic + hra + allowance
    
    # Step B: Calculate individual Tax (10% of Gross)
    member_tax = member_gross * TAX_RATE
    
    # Step C: Calculate individual Net Salary (Take-home)
    member_net = member_gross - member_tax
    
    # Show this member's specific breakdown using commas and round()
    print("-> Gross Salary: ₹", round(member_gross, 2))
    print("-> Income Tax Deducted (10%): ₹", round(member_tax, 2))
    print("-> Net Take-Home: ₹", round(member_net, 2))
    
    # Step D: Add to the family grand totals
    total_family_gross = total_family_gross + member_gross
    total_family_tax = total_family_tax + member_tax
    total_family_net = total_family_net + member_net

# 4. Print the final family financial summary
print("\n===========================================")
print("         FAMILY COMBINED PAYROLL SUMMARY    ")
print("===========================================")
print("TOTAL FAMILY GROSS INCOME : ₹", round(total_family_gross, 2))
print("TOTAL FAMILY TAX PAID     : ₹", round(total_family_tax, 2))
print("TOTAL FAMILY NET TAKE-HOME: ₹", round(total_family_net, 2))
print("===========================================")