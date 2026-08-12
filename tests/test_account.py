import pytest

from student_account import BankAccount


def test_deposit_increases_balance():
    account = BankAccount("Alice", 100)
    assert account.deposit(50) == 150
    assert account.balance == 150
    assert account.transaction_count == 1


def test_withdraw_decreases_balance():
    account = BankAccount("Alice", 100)
    assert account.withdraw(40) == 60
    assert account.balance == 60
    assert account.transaction_count == 1


def test_opening_balance_defaults_to_zero():
    account = BankAccount("Alice")
    assert account.balance == 0.0
    assert account.transaction_count == 0


def test_opening_balance_is_stored_as_float():
    account = BankAccount("Alice", 100)
    assert account.balance == 100.0


def test_empty_owner_raises_error():
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount("")


def test_whitespace_owner_raises_error():
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount("   ")


def test_negative_opening_balance_raises_error():
    with pytest.raises(ValueError, match="Opening balance cannot be negative"):
        BankAccount("Alice", -100)


def test_deposit_must_be_positive():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(0)


def test_negative_deposit_raises_error():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(-10)


def test_withdraw_must_be_positive():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(0)


def test_negative_withdraw_raises_error():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(-10)


def test_withdraw_more_than_balance_raises_error():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(150)

    assert account.balance == 100
    assert account.transaction_count == 0


def test_transfer_moves_money_between_accounts():
    alice = BankAccount("Alice", 100)
    bob = BankAccount("Bob", 50)

    result = alice.transfer_to(bob, 30)

    assert result == 70
    assert alice.balance == 70
    assert bob.balance == 80
    assert alice.transaction_count == 1
    assert bob.transaction_count == 1


def test_transfer_requires_bank_account():
    alice = BankAccount("Alice", 100)

    with pytest.raises(TypeError, match="Target must be a BankAccount"):
        alice.transfer_to("Bob", 20)

    assert alice.balance == 100
    assert alice.transaction_count == 0


def test_transfer_cannot_exceed_balance():
    alice = BankAccount("Alice", 100)
    bob = BankAccount("Bob", 50)

    with pytest.raises(ValueError, match="Insufficient funds"):
        alice.transfer_to(bob, 150)

    assert alice.balance == 100
    assert bob.balance == 50
    assert alice.transaction_count == 0
    assert bob.transaction_count == 0


def test_monthly_interest_increases_balance():
    account = BankAccount("Alice", 1200)

    interest = account.monthly_interest(0.12)

    assert interest == pytest.approx(12.0)
    assert account.balance == pytest.approx(1212.0)
    assert account.transaction_count == 1


def test_zero_interest_does_not_change_balance():
    account = BankAccount("Alice", 100)

    interest = account.monthly_interest(0)

    assert interest == 0
    assert account.balance == 100
    assert account.transaction_count == 1


def test_negative_interest_rate_raises_error():
    account = BankAccount("Alice", 100)

    with pytest.raises(ValueError, match="Annual rate cannot be negative"):
        account.monthly_interest(-0.05)

    assert account.balance == 100
    assert account.transaction_count == 0


def test_transaction_count_tracks_all_transactions():
    account = BankAccount("Alice", 100)

    account.deposit(50)
    account.withdraw(20)
    account.monthly_interest(0.12)

    assert account.transaction_count == 3


def test_statement_with_no_transactions():
    account = BankAccount("Alice", 100)

    statement = account.statement()

    assert statement == (
        "Owner: Alice\n"
        "Balance: 100.00\n"
        "Transactions: 0\n"
        "No transactions."
    )


def test_statement_with_transactions():
    account = BankAccount("Alice", 100)
    account.deposit(50)
    account.withdraw(20)

    statement = account.statement()

    assert "Owner: Alice" in statement
    assert "Balance: 130.00" in statement
    assert "Transactions: 2" in statement


def test_deposit_records_transaction():
    account = BankAccount("Alice", 100)

    account.deposit(25)

    assert account._transactions == [("deposit", 25)]


def test_withdraw_records_transaction():
    account = BankAccount("Alice", 100)

    account.withdraw(25)

    assert account._transactions == [("withdraw", 25)]


def test_interest_records_transaction():
    account = BankAccount("Alice", 1200)

    account.monthly_interest(0.12)

    assert account._transactions == [("interest", 12.0)]
