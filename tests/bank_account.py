# bank_account.py


def _is_valid_account(account):
    return (
        isinstance(account, dict)
        and "name" in account
        and "balance" in account
        and "transactions" in account
    )


def create_account(name, opening_balance=0):
    """
    Return a new account represented as a dict:
      {"name": name, "balance": int, "transactions": list}
    If opening_balance != 0, record ("opening_balance", opening_balance).
    Notice this is a TUPLE () rather than a LIST [].
    A tuple is just an immutable version of a list.
    """
    acct = {
        "name": name,
        "balance": 0,
        "transactions": [],
    }
    if opening_balance != 0:
        acct["balance"] = opening_balance
        acct["transactions"].append(("opening_balance", opening_balance))
    return acct


def deposit(account, amount):
    """
    Add amount to account["balance"] and record ("deposit", amount).
    - amount must be a positive integer; otherwise raise ValueError.
    - modify account in-place and return True.
    """
    if not isinstance(amount, int) or amount <= 0:
        raise ValueError
    account["balance"] += amount
    account["transactions"].append(("deposit", amount))
    return True


def withdraw(account, amount):
    """
    Subtract amount from account["balance"] and record ("withdraw", amount).
    - amount must be a positive integer and <= balance; otherwise raise ValueError.
    - modify account in-place and return True.
    """
    if not isinstance(amount, int) or amount <= 0:
        raise ValueError
    if amount > account["balance"]:
        raise ValueError
    account["balance"] -= amount
    account["transactions"].append(("withdraw", amount))
    return True


def transfer(from_account, to_account, amount):
    """
    Transfer amount from from_account to to_account.
    - both accounts must be valid account dicts (created by create_account)
    - amount must be positive integer and <= from_account balance
    - on success: mutate both accounts, record ("transfer_out", amount)
      in from_account and ("transfer_in", amount) in to_account, then return True.
    - on failure: raise ValueError without mutating accounts.
    """
    if not _is_valid_account(from_account) or not _is_valid_account(to_account):
        raise ValueError
    if not isinstance(amount, int) or amount <= 0:
        raise ValueError
    if amount > from_account["balance"]:
        raise ValueError

    from_account["balance"] -= amount
    to_account["balance"] += amount
    from_account["transactions"].append(("transfer_out", amount))
    to_account["transactions"].append(("transfer_in", amount))
    return True


def account_str(account):
    """
    Return a readable single-line summary like "Alice: 100"
    """
    return f"{account['name']}: {account['balance']}"