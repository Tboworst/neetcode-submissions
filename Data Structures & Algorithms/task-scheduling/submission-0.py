
import heapq
from collections import Counter, deque

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:

        # Count how many times each task appears
        count = Counter(tasks)

        # Use negative counts to simulate a max-heap
        max_heap = [-cnt for cnt in count.values()]
        heapq.heapify(max_heap)

        time = 0

        # Store tasks waiting for cooldown: [remaining count, ready time]
        q = deque()

        # Continue until all tasks are completed and cooldowns cleared
        while max_heap or q:
            time += 1

            # Process the most frequent available task
            if max_heap:
                cnt = 1 + heapq.heappop(max_heap)

                # If more instances remain, put the task on cooldown
                if cnt:
                    q.append([cnt, time + n])

            # If the first task finished cooling down, make it available
            if q and q[0][1] == time:
                heapq.heappush(max_heap, q.popleft()[0])

        return time



'''
Input: Tasks -> list of letters from A to Z(uppercase)

Goal: Return the minumum number of CPU cycles for all task completed 

Exaple:

tasks = ["X","X","Y","Y"], n = 2


'''