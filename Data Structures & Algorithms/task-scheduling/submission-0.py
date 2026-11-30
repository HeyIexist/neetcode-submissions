class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq = {} 
        for task in tasks:
            freq[task] = freq.get(task, 0) + 1
        maxheap = []
        proceed_first = tasks[0]
        for key in freq:
            heapq.heappush_max(maxheap, freq[key])

        time = 0
        queue = deque()
        while maxheap or queue:
            time += 1

            if maxheap:
                task = heapq.heappop_max(maxheap) - 1
                if task != 0:
                    queue.append((task, time+n))
            
            if queue and queue[0][1] == time:
                task = queue.popleft()
                heapq.heappush_max(maxheap, task[0])


        return time

        