class BookingFullError(Exception):
    """Custom exception for when booking is full."""
    pass

class RailwayReservation:
    def __init__(self):
        self.bookings = {}  # PNR -> {name, destination, seat_type, pnr}
        self.available_seats = {
            "AC": 10,
            "Non-AC": 15,
            "Sleeper": 20
        }
        self.pnr_counter = 1000

    def book_ticket(self, name, destination, seat_type):
        """Books a ticket if seats are available."""
        try:
            if not name or not isinstance(name, str):
                raise ValueError("Passenger name cannot be empty or invalid.")
            
            if seat_type not in self.available_seats:
                raise ValueError("Invalid seat type. Please choose from 'AC', 'Non-AC', 'Sleeper'.")
            
            if self.available_seats[seat_type] <= 0:
                raise BookingFullError(f"Sorry, no more {seat_type} seats are available.")

            # Generate a unique PNR
            self.pnr_counter += 1
            pnr = self.pnr_counter

            # Add to bookings and decrement available seats
            self.bookings[pnr] = {
                "name": name,
                "destination": destination,
                "seat_type": seat_type,
                "pnr": pnr
            }
            self.available_seats[seat_type] -= 1
            print(f"\nTicket booked successfully!\nPNR: {pnr}\nName: {name}\nDestination: {destination}\nSeat Type: {seat_type}")
            return pnr

        except ValueError as ve:
            print(f"Error: {ve}")
        except BookingFullError as bfe:
            print(f"Error: {bfe}")

    def cancel_ticket(self, pnr):
        """Cancels a ticket by PNR."""
        try:
            if pnr not in self.bookings:
                raise IndexError(f"PNR {pnr} not found. Cannot cancel ticket.")
            
            # Retrieve booking details
            booking = self.bookings.pop(pnr)
            seat_type = booking["seat_type"]
            self.available_seats[seat_type] += 1
            print(f"\nTicket with PNR {pnr} has been cancelled.")
        
        except IndexError as ie:
            print(f"Error: {ie}")

    def view_ticket_details(self, pnr):
        """Views the details of a ticket by PNR."""
        try:
            if pnr not in self.bookings:
                raise IndexError(f"PNR {pnr} not found. Cannot view details.")
            
            booking = self.bookings[pnr]
            print("\n--- Ticket Details ---")
            print(f"PNR: {booking['pnr']}")
            print(f"Name: {booking['name']}")
            print(f"Destination: {booking['destination']}")
            print(f"Seat Type: {booking['seat_type']}")
            print("----------------------")
        
        except IndexError as ie:
            print(f"Error: {ie}")

# --- Example Usage ---
reservation_system = RailwayReservation()

# Example 1: Successful booking
pnr1 = reservation_system.book_ticket("Alice", "Chennai", "AC")

# Example 2: Overbooking
# Fill up all AC seats
for _ in range(10):
    reservation_system.book_ticket("Bob", "Madurai", "AC")

# This should raise BookingFullError
reservation_system.book_ticket("Charlie", "Coimbatore", "AC")

# Example 3: Invalid seat type
reservation_system.book_ticket("David", "Trichy", "First Class")

# Example 4: Invalid passenger name
