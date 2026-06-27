import csv
from app.models import Account

FILE_PATH = "data/accounts.csv"
FIELDS = ["id", "name", "balance"]


def _read_all():
    try:
        with open(FILE_PATH, "r", newline="") as f:
            reader = csv.DictReader(f)
            return list(reader)
    except FileNotFoundError:
        return []


def _write_all(rows):
    with open(FILE_PATH, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def get_all_accounts():
    return _read_all()


def get_account(account_id: int):
    rows = _read_all()
    for row in rows:
        if int(row["id"]) == account_id:
            return row
    return None


def create_account(account: Account):
    rows = _read_all()

    new_account = account.model_dump()
    new_account["id"] = len(rows) + 1

    rows.append(new_account)
    _write_all(rows)

    return new_account


def update_account(account_id: int, account: Account):
    rows = _read_all()

    for i, row in enumerate(rows):
        if int(row["id"]) == account_id:
            updated = account.model_dump()
            updated["id"] = account_id
            rows[i] = updated
            _write_all(rows)
            return updated

    return None


def delete_account(account_id: int):
    rows = _read_all()

    new_rows = [row for row in rows if int(row["id"]) != account_id]

    if len(new_rows) == len(rows):
        return False

    _write_all(new_rows)
    return True