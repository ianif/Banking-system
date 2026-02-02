from bank_classes.sbi import SBI
from bank_classes.bob import BOB

def test_sbi_withdraw_failure():
    print("Testing SBI Withdraw Failure")
    user_data = {"balance": 100, "pin": "1234"}
    sbi = SBI(user_data)
    
    # Try to withdraw more than balance
    # Expected: Return False (currently returns string "Insufficient balance")
    result = sbi.withdraw(200)
    print(f"Result type: {type(result)}")
    print(f"Result value: {result}")
    
    # Simulation of streamlit_app.py logic
    if result:
        print("FAIL: Streamlit logic says: Withdrawal successful (but it failed)")
    else:
        print("PASS: Streamlit logic says: Insufficient balance")

def test_bob_withdraw_success():
    print("\nTesting BOB Withdraw Success")
    user_data = {"balance": 100, "pin": "1234"}
    bob = BOB(user_data)
    
    # Try to withdraw valid amount
    # Expected: Return True (currently returns None)
    result = bob.withdraw(50)
    print(f"Result type: {type(result)}")
    print(f"Result value: {result}")
    
    # Simulation of streamlit_app.py logic
    if result:
        print("PASS: Streamlit logic says: Withdrawal successful")
    else:
        print("FAIL: Streamlit logic says: Insufficient balance (but it succeeded)")

if __name__ == "__main__":
    test_sbi_withdraw_failure()
    test_bob_withdraw_success()
