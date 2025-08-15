from taxi import Taxi

class TaxiBooking:
    taxi_list = []
    taxi_list_limit = 4
    id_generator = 1
    taxi_booked_history = []

    @classmethod
    def booking(cls, pickup_location, drop_location, pickup_time):
        if len(cls.taxi_list) < cls.taxi_list_limit:
            cls.taxi_list.append(Taxi())

        min_distance = float('inf')
        taxi_ready = None

        for t in cls.taxi_list:
            if t.drop_time <= pickup_time and abs(ord(pickup_location) - ord(t.current_location)) <= min_distance:
                if abs(ord(pickup_location) - ord(t.current_location)) == min_distance:
                    if taxi_ready is not None and t.earnings < taxi_ready.earnings:
                        taxi_ready = t
                else:
                    taxi_ready = t
                    min_distance = abs(ord(pickup_location) - ord(t.current_location))

        if taxi_ready is not None:
            taxi_ready.customer_id = cls.id_generator
            cls.id_generator += 1
            taxi_ready.pickup_time = pickup_time
            taxi_ready.pickup_location = pickup_location
            taxi_ready.drop_location = drop_location
            taxi_ready.current_location = drop_location
            taxi_ready.drop_time = pickup_time + abs(ord(drop_location) - ord(pickup_location))
            taxi_ready.earnings += (abs(ord(drop_location) - ord(pickup_location)) * 15 - 5) * 10 + 100
            taxi_ready.taxi_id = cls.taxi_list.index(taxi_ready) + 1
            cls.taxi_booked_history.append(taxi_ready.clone())

        return f"Taxi number {taxi_ready.taxi_id} is booked!" if taxi_ready else "Taxis not available"

    @classmethod
    def display(cls):
        print("-----------------")
        for t in cls.taxi_booked_history:
            print(t)
            print("-----------------")

