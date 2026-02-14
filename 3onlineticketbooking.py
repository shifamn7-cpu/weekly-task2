#3)ONLINE TICKET BOOKING SIMULATION
seats=30
print("Online Ticket Booking System")
print("Total Seat Available:",seats)
while seats>0:
    try:
        request=input("\n enter the number of tickects (or type 'exit'): ")
        if request.lower()=='exit':
            print("Booking Closed.")
            break
        request=int(request)
        if request<=0:
            raise ValueError("Number of tickects must be greater than zero.")
        if request>seats:
            raise Exception("Not Enogh seats available.")
        seats-=request
        print("Booking Successful!")
        print("Remaining seats:",seats)
    except ValueError:
        print("please enter a valid number.")
    except Exception as e:
        print("x",e)
if seats==0:
    print("\n All seats are booked!")