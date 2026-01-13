class Cafe:
    def __init__(self, id, name: str, map_url: str, img_url: str, location: str, seats: int, has_toilet: bool,
                 has_wifi: bool, has_sockets: bool, can_take_calls: bool, coffee_price: str):
        self.id = id
        self.name = name
        self.map_url = map_url
        self.img_url = img_url
        self.location = location
        self.seats = seats
        self.has_toilet = has_toilet
        self.has_wife = has_wifi
        self.has_sockets = has_sockets
        self.can_take_calls = can_take_calls
        self.coffee_price = coffee_price
