import json
import os

TICKETS_FILE = "tickets.json"


# Load tickets from file
def load_tickets():
    if os.path.exists(TICKETS_FILE):
        with open(TICKETS_FILE, "r") as file:
            return json.load(file)
    return []


# Save tickets to file
def save_tickets(tickets):
    with open(TICKETS_FILE, "w") as file:
        json.dump(tickets, file, indent=4)


# Create a new ticket
def create_ticket(tickets):
    user = input("Enter user name: ")
    issue = input("Describe the issue: ")
    priority = input("Priority (Low/Medium/High): ")

    ticket_id = len(tickets) + 1

    ticket = {
        "id": ticket_id,
        "user": user,
        "issue": issue,
        "priority": priority,
        "status": "Open",
        "resolution": ""
    }

    tickets.append(ticket)
    save_tickets(tickets)

    print("\nTicket created successfully!\n")


# View all tickets
def view_tickets(tickets):
    if not tickets:
        print("\nNo tickets found.\n")
        return

    print("\n--- Tickets ---")

    for ticket in tickets:
        print(f"""
ID: {ticket['id']}
User: {ticket['user']}
Issue: {ticket['issue']}
Priority: {ticket['priority']}
Status: {ticket['status']}
Resolution: {ticket['resolution']}
-------------------------
""")


# Update ticket status
def update_ticket(tickets):
    ticket_id = int(input("Enter ticket ID: "))

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            print("1. Open")
            print("2. In Progress")
            print("3. Resolved")
            print("4. Closed")

            choice = input("Select new status: ")

            statuses = {
                "1": "Open",
                "2": "In Progress",
                "3": "Resolved",
                "4": "Closed"
            }

            if choice in statuses:
                ticket["status"] = statuses[choice]
                save_tickets(tickets)
                print("\nStatus updated!\n")
            else:
                print("\nInvalid choice.\n")

            return

    print("\nTicket not found.\n")


# Add resolution notes
def add_resolution(tickets):
    ticket_id = int(input("Enter ticket ID: "))

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            resolution = input("Enter resolution notes: ")
            ticket["resolution"] = resolution

            save_tickets(tickets)

            print("\nResolution added!\n")
            return

    print("\nTicket not found.\n")


# Main menu
def main():
    tickets = load_tickets()

    while True:
        print("""
=== IT Support Ticket System ===

1. Create Ticket
2. View Tickets
3. Update Ticket Status
4. Add Resolution Notes
5. Exit
""")

        choice = input("Choose an option: ")

        if choice == "1":
            create_ticket(tickets)

        elif choice == "2":
            view_tickets(tickets)

        elif choice == "3":
            update_ticket(tickets)

        elif choice == "4":
            add_resolution(tickets)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("\nInvalid option.\n")


if __name__ == "__main__":
    main()