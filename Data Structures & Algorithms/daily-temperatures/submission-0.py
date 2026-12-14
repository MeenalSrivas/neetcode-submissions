class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]* len(temperatures)
        stack = []
        for day, current_temp in enumerate(temperatures):
            while stack and current_temp > temperatures[stack[-1]]:
                waiting_day = stack.pop()
                gap = day - waiting_day
                result[waiting_day] = gap

            stack.append(day)

        return result

        
            
            

    

        
                
        