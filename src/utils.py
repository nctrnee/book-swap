# Matcher
def find_match(listings, request):
    request_keywords = set(request["title"].lower().split())

    for listing in listings.values():
        if listing["category"].lower() == request["category"].lower():
            listing_keywords = set(listing["title"].lower().split())
            if request_keywords & listing_keywords:
                return listing

    return None

# Sorter
def sort_listings(listings):
    n = len(listings)
    for i in range(n):
        for j in range(0, n - i - 1):
            if listings[j]["category"].lower() > listings[j + 1]["category"].lower():
                listings[j], listings[j + 1] = listings[j + 1], listings[j]
    return listings

# List entry
def list_book(data, exchange_stack):
    print("\n--- LIST A BOOK FOR EXCHANGE ---")

    while True:
        title = input("Enter book title: ").strip()
        if title:
            break
        print("Title cannot be empty. Please try again.")

    while True:
        author = input("Enter author: ").strip()
        if author:
            break
        print("Author cannot be empty. Please try again.")

    while True:
        category = input("Enter subject/category: ").strip()
        if category:
            break
        print("Category cannot be empty. Please try again.")

    while True:
        condition = input("Enter condition (Good/Fair/Poor): ").strip().capitalize()
        if condition in ["Good", "Fair", "Poor"]:
            break
        print("Invalid condition. Please enter Good, Fair, or Poor only.")

    while True:
        contact = input("Enter your contact number: ").strip()
        if contact.isdigit() and len(contact) >= 10:
            break
        print("Invalid contact number. Must be at least 10 digits.")

    listing_id = "B" + str(len(data["listings"]) + 1).zfill(3)

    data["listings"][listing_id] = {
        "id": listing_id,
        "title": title,
        "author": author,
        "category": category,
        "condition": condition,
        "contact": contact
    }

    data["linked_list"].append(listing_id)
    print(f"\nBook listed successfully! Listing ID: {listing_id}")

# Request
def request_book(data, exchange_stack):
    print("\n--- REQUEST A BOOK ---")

    title = input("Enter book title you are looking for: ").strip()
    if not title:
        print("Title cannot be empty.")
        return

    category = input("Enter subject/category: ").strip()
    if not category:
        print("Category cannot be empty.")
        return

    contact = input("Enter your contact number: ").strip()
    if not contact.isdigit() or len(contact) < 10:
        print("Invalid contact number.")
        return

    request_id = "R" + str(len(data["requests"]) + 1).zfill(3)

    request = {
        "id": request_id,
        "title": title,
        "category": category,
        "contact": contact
    }

    match = find_match(data["listings"], request)

    if match:
        print("Match found!")
        print(f"Book   : {match['title']} by {match['author']}")
        print(f"Condition : {match['condition']}")
        print(f"Lister contact   : {match['contact']}")
        print(f"Your contact     : {contact}")

        exchange_stack.push({
            "title": match["title"],
            "lister": match["contact"],
            "requester": contact
        })

        del data["listings"][match["id"]]
        print("\nListing removed. Exchange recorded in log.")
    else:
        data["requests"][request_id] = request
        data["queue"].append(request_id)
        print(f"\nNo match found. Request added to queue. Request ID: {request_id}")
