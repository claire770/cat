print("AIR PLANE BOOKING SYSTEM")
#input details
name=input("enter name")
destination=input("enter destination")
flight_number=input("enter flight _number")
seat_class=input("enter seat class(economy/business/first):")
ticket_number=input("enter ticket number")
if seat_class=="economy":
        ticket_cost=8000
elif seat_class=="business":
        ticket_cost=15000
elif seat_class=="first":
        ticket_cost=25000
else:
        ticket_number="sky{ticket_number:001}"
print("\n---AIR PLANE BOOKING RESULT")
print("name:",name)
print("destination:",destination)
print("flight_number:",flight_number)
print("seat_class:",seat_class)
print("ticket_number:",ticket_number)
print("ticket_cost:",ticket_cost)