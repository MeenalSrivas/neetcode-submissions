class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = sorted(zip(position, speed), reverse=True)

        fleets = 0
        fleet_ahead_time = 0

        for pos, spe in cars:
            time = (target - pos) / spe

            if time > fleet_ahead_time:
                fleets += 1
                fleet_ahead_time = time

        return fleets
                
        