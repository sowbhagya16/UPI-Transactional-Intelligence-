
import csv

from database import (
    create_table,
    insert_transaction,
    get_all_transactions
)


# Read CSV file and insert transactions.
def import_transactions():

    with open(
        "data/transactions.csv",
        "r",
        newline="",
        encoding="utf-8"
    ) as file:

        reader = csv.DictReader(file)

        for row in reader:

            transaction = {
                "transaction_id": row["transaction_id"],
                "date": row["date"],
                "description": row["description"],
                "amount": float(row["amount"]),
                "type": row["type"],
                "category": row["category"],
                "payment_method": row["payment_method"]
            }

            insert_transaction(transaction)

    print("Transactions imported successfully!")


# Display all transactions.
def display_transactions():

    transactions = get_all_transactions()

    print("\nAll Transactions\n")

    for transaction in transactions:

        print(
            transaction["transaction_id"],
            transaction["description"],
            transaction["amount"],
            transaction["type"],
            transaction["category"]
        )


# Main program.
if __name__ == "__main__":

    create_table()

    import_transactions()

    display_transactions()
