import heapq

class SeatManager:

    def __init__(self, n: int):
        # Initialize a min-heap with all available seats from 1 to n
        # Using a list comprehension to create seats [1, 2, 3, ..., n]
        self.seats = list(range(1, n + 1))

    def reserve(self) -> int:
        # Reserve and return the smallest available seat number
        # heappop removes and returns the smallest element from the heap
        return heapq.heappop(self.seats)

    def unreserve(self, seatNumber: int) -> None:
        # Return a previously reserved seat back to the available pool
        # heappush adds the seat back while maintaining heap property
        heapq.heappush(self.seats, seatNumber)

# Your SeatManager object will be instantiated and called as such:
# obj = SeatManager(n)
# param_1 = obj.reserve()
# obj.unreserve(seatNumber)