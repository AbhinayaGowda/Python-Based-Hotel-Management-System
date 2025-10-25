from datetime import datetime
from app import room, booking

def calculate_bill(booking_id):
    bookings = booking.get_bookings()
    rooms = room.get_rooms()
    
    current_booking = bookings[int(booking_id)]
    
    checkin_date = datetime.strptime(current_booking['Check-in Date'], '%Y-%m-%d')
    checkout_date = datetime.strptime(current_booking['Check-out Date'], '%Y-%m-%d')
    
    number_of_nights = (checkout_date - checkin_date).days
    
    room_number = current_booking['Room Number']
    
    room_price = 0
    for r in rooms:
        if r['Room Number'] == room_number:
            room_price = int(r['Price'])
            break
            
    total_bill = room_price * number_of_nights
    
    return total_bill, current_booking, number_of_nights
