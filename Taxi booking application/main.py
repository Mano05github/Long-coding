from taxibook import TaxiBooking

def main():
    loop = True
    while loop:
        print("Choose any one\n1.Book Taxi\n2.Display Details\n3.Exit")
        try:
            n = int(input())
        except ValueError:
            print("Invalid input, try again.")
            continue

        if n == 1:
            pickup_location = input("Enter Pickup Location: ").strip()[0].upper()
            drop_location = input("Enter Drop Location: ").strip()[0].upper()
            try:
                pickup_time = int(input("Enter Pickup Time: "))
            except ValueError:
                print("Invalid time.")
                continue
            print(TaxiBooking.booking(pickup_location, drop_location, pickup_time))

        elif n == 2:
            TaxiBooking.display()

        elif n == 3:
            loop = False
            print("\tThank You!!!")

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
