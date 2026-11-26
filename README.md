# Hospital-bill
Hospital Billing and Patient Classification System
1. Project Title
Hospital Billing and Patient Classification using Python
2. Problem Statement
Develop a Python program to process hospital bills by calculating consultation,
diagnostic and treatment charges. The program applies conditional concessions,
validates billing constraints, calculates the final amount payable, and classifies
patients according to their payment status.
3. Objectives
- Accept patient and billing details.
- Calculate the total charges for consultation, diagnostics and treatment.
- Apply concessions when the patient satisfies the sample concession conditions.
- Validate age, charges and payment amount.
- Calculate the final bill and outstanding balance.
- Classify patients as fully paid, partially paid or unpaid.
4. Assumptions and Sample Policy
The assignment prompt does not provide exact concession percentages or payment
classification thresholds. Therefore, this project uses the following sample policy.
Replace these assumptions if your teacher or hospital provides official rules.
Concession policy
Condition	Concession
Patient age is 60 years or above	10% of consultation charge
Annual family income is Rs. 2,00,000 or below	5% of diagnostic + treatment charges


Both concessions may apply to the same bill. The two concessions are calculated
on their specified charge components, so the same charge is not discounted twice.
Payment classification policy
Amount paid	Patient classification
Rs. 0	UNPAID
More than Rs. 0 but less than net bill	PARTIALLY PAID
Equal to net bill	FULLY PAID


Billing validation rules
1. Age must be greater than zero.
2. Annual income and all charges must be zero or positive.
3. Amount paid must be zero or positive.
4. Amount paid cannot be greater than the net bill.
5. Invalid values are requested again.
5. Algorithm
1. Start.
2. Read patient name, patient ID, age and annual family income.
3. Validate age and income.
4. Read consultation, diagnostic and treatment charges.
5. Validate that all charges are non-negative.
6. Calculate gross bill by adding all three charges.
7. If age is at least 60, calculate 10% concession on consultation charge.
8. If annual family income is at most Rs. 2,00,000, calculate 5% concession on diagnostic and treatment charges.
9. Add the concessions and subtract them from the gross bill.
10. Read the amount paid.
11. Validate that amount paid is not greater than the net bill.
12. Calculate the balance due.
13. If amount paid is zero, classify the patient as UNPAID.
14. Else if amount paid is less than the net bill, classify the patient as PARTIALLY PAID.
15. Otherwise, classify the patient as FULLY PAID.
16. Display the bill summary and payment classification.
17. Ask whether another patient should be processed.
18. Stop when there are no more patients.
6. Pseudocode
START

REPEAT
    READ patient_name, patient_id
    READ age
    WHILE age <= 0
        DISPLAY invalid age
        READ age
    END WHILE

    READ annual_income
    READ consultation_charge
    READ diagnostic_charge
    READ treatment_charge

    VALIDATE that income and all charges are non-negative

    gross_bill = consultation_charge
                 + diagnostic_charge
                 + treatment_charge

    senior_concession = 0
    income_concession = 0

    IF age >= 60 THEN
        senior_concession = 10% of consultation_charge
    END IF

    IF annual_income <= 200000 THEN
        income_concession = 5% of
                            (diagnostic_charge + treatment_charge)
    END IF

    total_concession = senior_concession + income_concession
    net_bill = gross_bill - total_concession

    READ amount_paid
    WHILE amount_paid < 0 OR amount_paid > net_bill
        DISPLAY invalid payment
        READ amount_paid
    END WHILE

    balance = net_bill - amount_paid

    IF amount_paid = 0 THEN
        status = "UNPAID"
    ELSE IF amount_paid < net_bill THEN
        status = "PARTIALLY PAID"
    ELSE
        status = "FULLY PAID"
    END IF

    DISPLAY gross_bill, concessions, net_bill
    DISPLAY amount_paid, balance, status

    ASK whether another patient should be processed
UNTIL answer is not "yes"

STOP
7. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[/Enter patient details/]
    B --> C{Valid age and income?}
    C -- No --> B
    C -- Yes --> D[/Enter consultation, diagnostic and treatment charges/]
    D --> E{Charges non-negative?}
    E -- No --> D
    E -- Yes --> F[Calculate gross bill]
    F --> G{Age at least 60?}
    G -- Yes --> H[Calculate senior concession]
    G -- No --> I[Senior concession = 0]
    H --> J{Income at most Rs. 2,00,000?}
    I --> J
    J -- Yes --> K[Calculate low-income concession]
    J -- No --> L[Low-income concession = 0]
    K --> M[Calculate net bill]
    L --> M
    M --> N[/Enter amount paid/]
    N --> O{Payment between 0 and net bill?}
    O -- No --> N
    O -- Yes --> P[Calculate balance]
    P --> Q{Amount paid = 0?}
    Q -- Yes --> R[Classify as UNPAID]
    Q -- No --> S{Amount paid less than net bill?}
    S -- Yes --> T[Classify as PARTIALLY PAID]
    S -- No --> U[Classify as FULLY PAID]
    R --> V[/Display bill and status/]
    T --> V
    U --> V
    V --> W{Another patient?}
    W -- Yes --> B
    W -- No --> X([Stop])
```
8. Python Source Code
The complete source code is available in hospital_billing.py.
Python concepts used
- Variables and data types
- Input and output statements
- Arithmetic operators
- Conditional statements (if, elif, else)
- while loops
- Functions
- Return statements
- String methods
9. How to Execute
1. Install Python 3.
2. Open Command Prompt or a terminal in the project folder.
3. Run:
   python hospital_billing.py
4. Enter the patient details and charges.
5. Enter the amount paid.
6. View the bill summary and patient payment classification.
7. Enter yes to process another patient or no to exit.
10. Test Cases
The following test cases use the sample policy described above.
Test	Age	Income (Rs.)	Consultation	Diagnostics	Treatment	Paid	Expected classification
1	30	300000	500	1000	2000	3500	FULLY PAID
2	65	300000	1000	1000	3000	500	PARTIALLY PAID
3	25	150000	500	1000	1500	0	UNPAID
4	60	200000	1000	2000	3000	5650	FULLY PAID
5	40	300000	500	1000	2000	1000	PARTIALLY PAID


Expected calculations for Test 4
- Gross bill = 1000 + 2000 + 3000 = Rs. 6000
- Senior concession = 10% of 1000 = Rs. 100
- Low-income concession = 5% of (2000 + 3000) = Rs. 250
- Total concession = Rs. 350
- Net bill = 6000 - 350 = Rs. 5650
- Amount paid = Rs. 5650
- Balance due = Rs. 0
- Classification = FULLY PAID
Validation test cases
Input condition	Expected behavior
Age is 0 or negative	Ask for age again
Any charge is negative	Reject the value and ask again
Annual income is negative	Reject the value and ask again
Amount paid is negative	Reject the value and ask again
Amount paid exceeds net bill	Reject the payment and ask again


11. Sample Output (Illustrative)
===== HOSPITAL BILLING AND PATIENT CLASSIFICATION =====

===== PATIENT DETAILS =====
Enter patient name: Ravi
Enter patient ID: H101
Enter patient age in years: 65
Enter annual family income (Rs.): 300000

===== CHARGE DETAILS =====
Enter consultation charge (Rs.): 1000
Enter diagnostic charges (Rs.): 1000
Enter treatment charges (Rs.): 3000

===== BILL SUMMARY =====
Patient name: Ravi
Patient ID: H101
Gross bill: Rs. 5000.0
Senior citizen concession: Rs. 100.0
Low-income concession: Rs. 0.0
Total concession: Rs. 100.0
Net bill: Rs. 4900.0

Enter amount paid (Rs.): 2000

===== PAYMENT CLASSIFICATION =====
Payment status: PARTIALLY PAID
Amount paid: Rs. 2000.0
Balance due: Rs. 2900.0
12. Conclusion
The Hospital Billing and Patient Classification System calculates hospital charges,
applies conditional concessions, validates billing details, and classifies patients
based on their payment status. It demonstrates how basic Python concepts can be used
to solve a practical billing problem in an organised and understandable way.
