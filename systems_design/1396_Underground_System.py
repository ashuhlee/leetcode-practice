# https://leetcode.com/problems/design-underground-system

class UndergroundSystem:

    def __init__(self):
        self.check_in_data = {}
        self.trip_statistics = {}

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.check_in_data[id] = (t, stationName)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        check_in_time, start_station = self.check_in_data[id]

        travel_time: int = t - check_in_time
        route = (start_station, stationName)

        total_time, trip_count = self.trip_statistics.get(route, (0, 0))
        self.trip_statistics[route] = (total_time + travel_time, trip_count + 1)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        route = (startStation, endStation)
        total_time, trip_count = self.trip_statistics[route]

        return total_time / trip_count