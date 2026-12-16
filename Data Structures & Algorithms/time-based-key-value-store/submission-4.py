class TimeMap:

    def __init__(self):
        self.moods=  {
        
        }
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.moods:
            self.moods[key] = {}

        self.moods[key][timestamp] = value

        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.moods:
            return ""

        timestamps = list(self.moods[key].keys())
        
        l= 0
        n=  len(timestamps)
        ans = -1
        r= n-1

        while l<= r:
            mid= (l+r)//2
            if timestamps[mid] > timestamp:
                r= mid-1

            else:
                ans = timestamps[mid]
                l = mid + 1

        if ans == -1:
            return ""
        

        return self.moods[key].get(ans)
        
        
