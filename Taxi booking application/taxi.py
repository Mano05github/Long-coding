import copy

class Taxi:
    def __init__(self):
        self.current_location = 'A'
        self.customer_id = 0
        self.taxi_id = 0
        self.pickup_location = ''
        self.drop_location = ''
        self.pickup_time = 0
        self.drop_time = 0
        self.earnings = 0

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return (f"Taxi {self.taxi_id}\n"
                f"currentLocation={self.current_location},\n"
                f"customerId={self.customer_id},\n"
                f"pickupLocation={self.pickup_location},\n"
                f"dropLocation={self.drop_location},\n"
                f"pickupTime={self.pickup_time},\n"
                f"dropTime={self.drop_time},\n"
                f"earnings={self.earnings}]")
