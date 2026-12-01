class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counter = Counter(tasks)
        heap = [- cnt for cnt in counter.values()]
        heapq.heapify(heap)
        time = 0
        q = deque()
        while heap or q:
            time += 1
            if heap: 
                task = heapq.heappop(heap) + 1
                if task != 0:
                    q.append((task,time+n))

            if q and time == q[0][1]:
                heapq.heappush(heap, q.popleft()[0])

        return time