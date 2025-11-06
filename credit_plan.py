def credit_plan(price):
    """
    Prints a monthly payment schedule for the TidBit Computer Store credit plan.

    The plan requires a 10% down payment and charges 12% annual interest on the
    remaining balance. Monthly payments equal 5% of the purchase price.
    For each month, the function shows the balance, interest, principal, payment,
    and remaining balance until the loan is paid off.

    Parameters:
        purchase_price (float): The total purchase price of the item.
    """
    print("\n--- Credit Plan ---")
    print(f"{'Month': <6}| {'Balance (£)': <14}| {'Interest owed(£)': <19}| {'Principal owed (£)': <21}| {'Total payment for month (£)': <30}| {'Remaining balance (£)': <33}")

    rate = 0.12
    down_payment = price * 0.1
    price = price - down_payment
    balance = price - down_payment
    monthly_payment = price * 0.05
    month = 0

    while balance > 0:

        month += 1
        owed_interest = balance * (rate/12)
        principal = monthly_payment - owed_interest
        balance -= principal
        if principal > balance:
            principal = balance
            monthly_payment = owed_interest + principal

        balance -= principal        
        
        print(f"{month: <6}| {balance + principal: <14.2f}| {owed_interest: <19.2f}| {principal: <21.2f}| {monthly_payment: <30.2f}| {balance: <33.2f}")


price = float(input("Enter your purchase price: "))
credit_plan(price)