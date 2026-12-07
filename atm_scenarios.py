# ATM State Program
# Author: Whitney Elliott
# Date: 10/05/2025
# ATM State Machine Simulation Script
# Prints all steps in sequence for all major ATM operations

def line():
    print("-" * 55)

def successful_withdrawal():
    print("\n--- Scenario 1: Successful Withdrawal ---")
    print("State: Idle")
    print("Event: InsertCard")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Correct] / Reset Counter")
    print("-> State: Authenticated")
    print("Event: WithdrawRequest [Balance > 0] / DispenseCash")
    print("-> State: Transaction")
    print("Event: CompleteWithdrawal [Balance > 0]")
    print("-> State: Idle")
    line()

def failed_then_success():
    print("\n--- Scenario 2: Failed PIN Attempts, then Success ---")
    print("State: Idle")
    print("Event: InsertCard")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Incorrect] / IncrementCounter")
    print("-> State: Authenticated Failed")
    print("entry/DisplayError")
    print("Event: TryAgain [Attempts < Limit]")
    print("exit/ClearError")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Correct] / Reset Counter")
    print("-> State: Authenticated")
    print("Event: WithdrawRequest [Balance > 0] / DispenseCash")
    print("-> State: Transaction")
    print("Event: CompleteWithdrawal [Balance > 0]")
    print("-> State: Idle")
    line()

def too_many_failed_attempts():
    print("\n--- Scenario 3: Too Many Failed Attempts (Rejected) ---")
    print("State: Idle")
    print("Event: InsertCard")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Incorrect] / IncrementCounter")
    print("-> State: Authenticated Failed")
    print("entry/DisplayError")
    print("Event: TryAgain [Attempts < Limit]")
    print("exit/ClearError")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Incorrect] / IncrementCounter")
    print("-> State: Authenticated Failed")
    print("entry/DisplayError")
    print("Event: TryAgain [Attempts >= Limit]")
    print("exit/ClearError")
    print("-> State: Rejected")
    print("Event: EjectCard")
    print("-> State: Idle")
    line()

def account_closed_after_withdrawal():
    print("\n--- Scenario 4: Account Closed after Withdrawal ---")
    print("State: Idle")
    print("Event: InsertCard")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Correct] / Reset Counter")
    print("-> State: Authenticated")
    print("Event: WithdrawRequest [Balance > 0] / DispenseCash")
    print("-> State: Transaction")
    print("Event: CompleteWithdrawal [Balance == 0] / CloseAccount")
    print("-> State: Account Closed")
    print("entry/DisplayAccountClosed")
    print("Event: EjectCard")
    print("exit/ClearClosedMsg")
    print("-> State: Idle")
    line()

def cancel_in_authenticated():
    print("\n--- Scenario 5: Cancel at Authenticated ---")
    print("State: Idle")
    print("Event: InsertCard")
    print("-> State: Authenticating")
    print("Event: EnterPIN [PIN Correct] / Reset Counter")
    print("-> State: Authenticated")
    print("Event: Cancel / EjectCard")
    print("-> State: Idle")
    line()

if __name__ == "__main__":
    print("ATM State Machine: Scenario Demonstrations")
    successful_withdrawal()
    failed_then_success()
    too_many_failed_attempts()
    account_closed_after_withdrawal()
    cancel_in_authenticated()
    print("\nAll main state machine scenarios completed.")

