"""
Hospital Billing and Patient Classification System

This beginner-friendly program:
1. Calculates consultation, diagnostic and treatment charges.
2. Applies sample concessions based on age and annual family income.
3. Validates billing details.
4. Classifies patients according to the amount paid.
"""

# Sample hospital policy.
# Change these values if your institution provides a different policy.
SENIOR_CITIZEN_AGE = 60
SENIOR_CONCESSION_RATE = 10       # 10% on consultation charge
LOW_INCOME_LIMIT = 200000         # Annual family income in rupees
LOW_INCOME_CONCESSION_RATE = 5    # 5% on diagnostic + treatment charges


def calculate_bill(consultation, diagnostics, treatment, age, annual_income):
    """Calculate gross bill, concessions and final bill."""
    gross_bill = consultation + diagnostics + treatment

    senior_concession = 0
    income_concession = 0

    if age >= SENIOR_CITIZEN_AGE:
        senior_concession = consultation * SENIOR_CONCESSION_RATE / 100

    if annual_income <= LOW_INCOME_LIMIT:
        eligible_charges = diagnostics + treatment
        income_concession = eligible_charges * LOW_INCOME_CONCESSION_RATE / 100

    total_concession = senior_concession + income_concession
    net_bill = gross_bill - total_concession

    return gross_bill, senior_concession, income_concession, total_concession, net_bill


def classify_patient(net_bill, amount_paid):
    """Classify the payment status using the sample payment policy."""
    if amount_paid == 0:
        return "UNPAID"
    elif amount_paid < net_bill:
        return "PARTIALLY PAID"
    else:
        return "FULLY PAID"


def get_valid_amount(prompt):
    """Read a non-negative amount."""
    while True:
        amount = float(input(prompt))
        if amount < 0:
            print("Invalid amount. Please enter zero or a positive value.")
        else:
            return amount


def get_valid_age():
    """Read a positive age."""
    while True:
        age = int(input("Enter patient age in years: "))
        if age <= 0:
            print("Invalid age. Age must be greater than zero.")
        else:
            return age


def process_patient():
    """Read patient details, validate payment, and display the bill."""
    print("\n===== PATIENT DETAILS =====")
    patient_name = input("Enter patient name: ").strip()
    patient_id = input("Enter patient ID: ").strip()
    age = get_valid_age()
    annual_income = get_valid_amount("Enter annual family income (Rs.): ")

    print("\n===== CHARGE DETAILS =====")
    consultation = get_valid_amount("Enter consultation charge (Rs.): ")
    diagnostics = get_valid_amount("Enter diagnostic charges (Rs.): ")
    treatment = get_valid_amount("Enter treatment charges (Rs.): ")

    gross, senior_discount, income_discount, discount, net_bill = calculate_bill(
        consultation, diagnostics, treatment, age, annual_income
    )

    print("\n===== BILL SUMMARY =====")
    print("Patient name:", patient_name)
    print("Patient ID:", patient_id)
    print("Gross bill: Rs.", round(gross, 2))
    print("Senior citizen concession: Rs.", round(senior_discount, 2))
    print("Low-income concession: Rs.", round(income_discount, 2))
    print("Total concession: Rs.", round(discount, 2))
    print("Net bill: Rs.", round(net_bill, 2))

    while True:
        amount_paid = get_valid_amount("\nEnter amount paid (Rs.): ")
