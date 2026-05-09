from src.utils import sort_listings, request_book, list_book
from src.classes import Stack
from src.storage import load_data, save_data

def main():
    data = load_data()
    exchange_stack = Stack()

    while True:
        print("\n================================================")
        print("   BOOKSWAP: SECOND-HAND BOOK EXCHANGE MATCHER")
        print("================================================")
        print("[1] List a Book for Exchange")
        print("[2] Request a Book")
        print("[3] View All Available Books")
        print("[4] View All Book Requests")
        print("[5] View Exchange Log")
        print("[6] Exit")
        print("================================================")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            list_book(data, exchange_stack)
            save_data(data)
        elif choice == "2":
            request_book(data, exchange_stack)
            save_data(data)
        elif choice == "3":
            sorted_listings = sort_listings(list(data["listings"].values()))
            if not sorted_listings:
                print("\nNo books available.")
            else:
                print("\n--- AVAILABLE BOOKS ---")
                for book in sorted_listings:
                    print(f"[{book['id']}] {book['title']} by {book['author']} | {book['category']} | {book['condition']} | {book['contact']}")
        elif choice == "4":
            if not data["requests"]:
                print("\nNo book requests yet.")
            else:
                print("\n--- BOOK REQUESTS ---")
                for req in data["requests"].values():
                    print(f"[{req['id']}] {req['title']} | {req['category']} | {req['contact']}")
        elif choice == "5":
            log = exchange_stack.get_all()
            if not log:
                print("\nNo exchanges yet.")
            else:
                print("\n--- EXCHANGE LOG ---")
                for entry in log:
                    print(f"Book: {entry['title']} | From: {entry['lister']} -> To: {entry['requester']}")
        elif choice == "6":
            print("\nThank you for using BookSwap. Goodbye!")
            break
        else:
            print("\nInvalid choice. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    main()