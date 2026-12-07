# ATM UML State Machine

A UML state machine model of an automated teller machine (ATM): card insertion, PIN authentication with a failed-attempt limit, withdrawals, account closure and cancellation. A short Python script walks through five scenarios against the model.

**Course:** CSC505 Principles of Software Development, Colorado State University Global (October 2025)

![ATM state machine diagram](diagrams/atm-state-machine.png)

---

## Contents

- [The problem](#the-problem)
- [The model](#the-model)
- [Scenario walkthrough](#scenario-walkthrough)
- [How to run](#how-to-run)
- [Why state machines](#why-state-machines)
- [Limitations](#limitations)
- [Course work vs. portfolio additions](#course-work-vs-portfolio-additions)

## The problem

ATMs handle money and personal accounts, so their behavior must be predictable in every situation: a wrong PIN, repeated wrong PINs, a cancelled session, an account that reaches a zero balance. Each event has to lead to exactly one well-defined next step. A state machine makes those rules explicit, so gaps (such as allowing a withdrawal before authentication, or never locking out repeated failures) are visible at design time.

## The model

**States (7)**

| State | Meaning |
|---|---|
| Idle | Waiting for a customer to insert a card |
| Authenticating | Customer is entering a PIN, which the ATM checks against the account |
| Authenticated Failed | PIN was wrong; the error counter goes up. *entry:* DisplayError · *exit:* ClearError |
| Rejected | Too many failed attempts; the session is refused |
| Authenticated | PIN accepted; the customer can make a transaction |
| Transaction | A withdrawal is in progress |
| Account Closed | Balance reached zero and the account was closed. *entry:* DisplayAccountClosed · *exit:* ClearClosedMsg |

**Transitions**, written as *Event [guard] / action*:

| From | Transition | To |
|---|---|---|
| Idle | Insert Card | Authenticating |
| Authenticating | EnterPIN [PIN Correct] / Reset Counter | Authenticated |
| Authenticating | EnterPIN [PIN Incorrect] / IncrementCounter | Authenticated Failed |
| Authenticated Failed | TryAgain [Attempts < Limit] | Authenticating |
| Authenticated Failed | TryAgain [Attempts >= Limit] | Rejected |
| Rejected | EjectCard | Idle |
| Authenticated | WithdrawRequest [Balance > 0] / DispenseCash | Transaction |
| Authenticated | Cancel / EjectCard | Idle |
| Transaction | CompleteWithdrawal [Balance > 0] | Idle |
| Transaction | CompleteWithdrawal [Balance == 0] / CloseAccount | Account Closed |
| Account Closed | EjectCard | Idle |

The guards are what make the model safe: a withdrawal is only reachable through Authenticated, and the attempt counter guarantees that repeated failures end in Rejected.

## Scenario walkthrough

`atm_scenarios.py` traces five paths through the diagram, printing each state, event, guard, action and entry/exit behavior in order:

1. Successful withdrawal
2. Failed PIN attempt, then success
3. Too many failed attempts (rejected)
4. Account closed after a withdrawal that empties the balance
5. Cancel after authentication

Example (scenario 3):

```text
--- Scenario 3: Too Many Failed Attempts (Rejected) ---
State: Idle
Event: InsertCard
-> State: Authenticating
Event: EnterPIN [PIN Incorrect] / IncrementCounter
-> State: Authenticated Failed
entry/DisplayError
Event: TryAgain [Attempts < Limit]
exit/ClearError
-> State: Authenticating
Event: EnterPIN [PIN Incorrect] / IncrementCounter
-> State: Authenticated Failed
entry/DisplayError
Event: TryAgain [Attempts >= Limit]
exit/ClearError
-> State: Rejected
Event: EjectCard
-> State: Idle
```

## How to run

Requires Python 3 only; no packages to install.

```bash
python atm_scenarios.py
```

## Why state machines

In event-driven systems, behavior depends on both the input and the current state. Modeling the states, transitions, guards and actions explicitly:

- prevents logic errors such as transactions without authentication or missing lockouts, which in banking software become fraud and security risks
- documents business rules (lockout limits, account closure) in a form developers and stakeholders can both review
- gives testers a complete list of paths to verify, which supports systematic validation and reduces technical debt

## Limitations

- **The script is a scripted walkthrough, not an executable state machine.** Each scenario prints a fixed sequence of steps; there is no state variable, transition table, user input or real PIN counter. It shows the model's paths rather than simulating them.
- **Naming.** The write-up calls the failure state "Authentication Failed", while the diagram and script use "Authenticated Failed".
- **Attempt limit.** The write-up gives three tries as an example limit; scenario 3 shows the limit being reached after two failed attempts, so the actual limit value is left open.
- **Scope.** The model covers withdrawals only, not deposits, balance inquiries or transfers.

A natural extension would be a real state machine class driven by a transition table, with unit tests for each path.

## Course work vs. portfolio additions

- **Original course work (October 2025):** the state machine diagram, the scenario script (`atm_scenarios.py`, renamed from the submitted file; code unchanged) and the design rationale summarized above, from the course write-up.
- **Added for this portfolio (December 2026):** this README (including the state and transition tables, transcribed from the diagram), `.gitignore` and `LICENSE`.

## Author

Whitney Elliott
