class Solution:
    def averageWaitingTime(self, customers: List[List[int]]) -> float:
        current_time = 1
        waiting_time_list = []
        for i in customers:
            gap_time = 0
            if i[0] < current_time:
                gap_time = current_time - i[0]
            current_time = i[0] + i[1] + gap_time
            waiting_time = current_time - i[0] 

            waiting_time_list.append(waiting_time)
        
        return sum(waiting_time_list) / len(waiting_time_list)