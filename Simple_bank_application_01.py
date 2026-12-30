
balance = 0.0

kyc_documents = {}


def check_balance():
    print(f"Your current balance is ₹{balance}")
    print("======================")


def deposit(amount):
    global balance

    if amount > 0:
        balance += amount
        print(f"₹{amount} deposited successfully!")
    else:
        print("Cannot deposit a negative or zero amount!")

    print("========================")


def withdraw(amount):
    global balance

    if amount <= 0:
        print("Invalid withdrawal amount!")

    elif amount <= balance:
        balance -= amount
        print(f"₹{amount} withdrawn successfully!")

    else:
        print("Insufficient balance!")

    print("========================")


def update_kyc(docs):
    global kyc_documents
    kyc_documents.update(docs)


def check_kyc():
    if len(kyc_documents) == 0:
        print("KYC not done")
    else:
        print("Your KYC Documents:")
        for doc in kyc_documents:
            print(f"{doc}: {kyc_documents[doc]}")


if __name__ == "__main__":

    print("======================")
    print("Welcome to ABC Bank!!!")
    print("======================")

    while True:

        print("\n1. Check your balance")
        print("2. Deposit an amount")
        print("3. Withdraw an amount")
        print("4. Check KYC")
        print("5. Update KYC")
        print("6. Quit")

        choice = input("Enter your choice (1-6): ")

        print("=========================")

        if choice == "1":
            check_balance()

        elif choice == "2":
            try:
                amt = float(input("Enter your amount: "))
                deposit(amt)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "3":
            try:
                amt = float(input("Enter withdrawal amount: "))
                withdraw(amt)
            except ValueError:
                print("Please enter a valid number!")

        elif choice == "4":
            check_kyc()

        elif choice == "5":
            try:
                kyc_docs = {}

                n_documents = int(
                    input("Enter the number of documents you want to add: ")
                )

                if n_documents <= 0:
                    print("Please enter a positive number!")

                else:
                    for i in range(n_documents):
                        key = input("Enter the document type: ")
                        value = input("Enter the document number: ")
                        kyc_docs[key] = value

                    update_kyc(kyc_docs)
                    print("KYC updated successfully!")

            except ValueError:
                print("Please enter a valid number!")

        elif choice == "6":
            break

        else:
            print("Invalid choice! Re-try.")

    print()
    print("Thank you for banking with us!")

