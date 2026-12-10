"""
ATM Transaction Workflow Project with PIN Lockout

Group 2
Presented by:
- Abigail Yun
- Ayla Santos
- Orobosa Aghahowa
"""
from decimal import Decimal, InvalidOperation

STATES = ('Idle', 'Card_Inserted', 'PIN_Incorrect_1', 'PIN_Incorrect_2',
          'PIN_Verified', 'Transaction_Processing', 'Completed', 'Card_Locked')
ALPHABET = ('card_inserted', 'pin_entered', 'pin_incorrect', 'select_transaction',
            'transaction_completed', 'card_ejected', 'reset_pin_attempts')
ACCEPTING = {'Idle', 'Completed', 'Card_Locked'}
# Unavailable events leave the state unchanged, making delta total.
TRANSITIONS = {(s, a): s for s in STATES for a in ALPHABET}
for s, a, t in [
    ('Idle', 'card_inserted', 'Card_Inserted'),
    ('Card_Inserted', 'pin_incorrect', 'PIN_Incorrect_1'),
    ('PIN_Incorrect_1', 'pin_incorrect', 'PIN_Incorrect_2'),
    ('PIN_Incorrect_2', 'pin_incorrect', 'Card_Locked'),
    ('PIN_Verified', 'select_transaction', 'Transaction_Processing'),
    ('Transaction_Processing', 'transaction_completed', 'Completed'),
    ('Completed', 'card_ejected', 'Idle'),
    ('Card_Locked', 'reset_pin_attempts', 'Idle')]:
    TRANSITIONS[s, a] = t
for s in ('Card_Inserted', 'PIN_Incorrect_1', 'PIN_Incorrect_2'):
    TRANSITIONS[s, 'pin_entered'] = 'PIN_Verified'

class ATM:
    def __init__(self):
        self.state = 'Idle'
        self.balance = Decimal('500.00')
        self.pin = '1234'

    def transition(self, event):
        if event not in ALPHABET:
            raise ValueError('Unknown input event')
        self.state = TRANSITIONS[self.state, event]
        print('State:', self.state)

    def run(self):
        print('ATM simulation | Demo PIN: 1234')
        while True:
            if self.state == 'Idle':
                choice = input('1. Insert card  2. Exit: ').strip()
                if choice == '2':
                    break
                if choice == '1':
                    self.transition('card_inserted')
                else:
                    print('Invalid choice.')
            elif self.state in ('Card_Inserted', 'PIN_Incorrect_1', 'PIN_Incorrect_2'):
                pin = input('Enter PIN: ').strip()
                self.transition('pin_entered' if pin == self.pin else 'pin_incorrect')
                if self.state != 'PIN_Verified':
                    remaining = {'PIN_Incorrect_1': 2, 'PIN_Incorrect_2': 1, 'Card_Locked': 0}[self.state]
                    print(f'Incorrect PIN. Attempts remaining: {remaining}')
            elif self.state == 'Card_Locked':
                choice = input('Card locked. 1. Simulate authorized reset  2. Exit: ').strip()
                if choice == '1':
                    self.transition('reset_pin_attempts')
                elif choice == '2':
                    break
                else:
                    print('Invalid choice.')
            elif self.state == 'PIN_Verified':
                choice = input('1. Withdraw  2. Deposit  3. Balance inquiry: ').strip()
                if choice not in ('1', '2', '3'):
                    print('Invalid transaction.')
                    continue
                amount = Decimal('0')
                if choice != '3':
                    try:
                        amount = Decimal(input('Amount: ').strip())
                        if not amount.is_finite() or amount <= 0 or amount != amount.quantize(Decimal('0.01')):
                            raise ValueError
                    except (InvalidOperation, ValueError):
                        print('Enter a positive amount with at most two decimal places.')
                        continue
                    if choice == '1' and amount > self.balance:
                        print('Insufficient funds.')
                        continue
                self.transition('select_transaction')
                # Transaction data is separate from the finite control states.
                if choice == '1':
                    self.balance -= amount
                    print(f'Withdrawn: ${amount:.2f}')
                elif choice == '2':
                    self.balance += amount
                    print(f'Deposited: ${amount:.2f}')
                print(f'Balance: ${self.balance:.2f}')
                self.transition('transaction_completed')
            elif self.state == 'Completed':
                print('Card ejected.')
                self.transition('card_ejected')

if __name__ == '__main__':
    try:
        ATM().run()
    except (EOFError, KeyboardInterrupt):
        print('\nSimulation ended.')
