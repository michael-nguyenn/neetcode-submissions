"""
Problem
- process shortest processing time first (if multiple tasks have the same shortest processing time we order based on smallest index)
- tasks are not preempted
- we can finish and start a task immediately

Example [[1,4],[3,3],[2,1]]
- Only task 0 is avail at time 1, so that will run first
- By the time task 1 is completed (t = 5), both (3, 3) and (2, 1) are available 
    - we choose task 2 first since it takes 1 second to complete, then we can complete task 1

Strategy
- we should sort our tasks first so we have all starting times
    - we need to add in each task's index as well for result and tiebreakers
- we need a heap that still hold all legal tasks (aka based on starting time)
    - the heap should be sorted by their running lengths, and then index for tie breaker
- load up our heap with the very first task(s) (like if we had a tie for starting time)
- we should also set the t = the first tasks' starting time

now we go until our heap is empty (heap is sorted by running time)
- so now we append the entries' index to res
- and we have to see all the tasks that become available while we're completing this task (time + processing time)
- those tasks get pushed onto the heap 

Time Complexity
- We do a linear O(n) scan thru tasks to add the index
- We sort based on start time  O(n log n)
- We load up our heap
- Then we go thru the rest of the heap O(n log n)

Space 
- O(n) holding all the tasks
"""
import heapq

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        res = []
        # add in indices to our tasks
        all_tasks = [] # all_tasks[i] = start, process_time, index
        for i, task in enumerate(tasks):
            all_tasks.append((task[0], task[1], i))
        
        all_tasks.sort()
        
        h = []
        cur_task = 0
        cur_time = all_tasks[0][0]
        
        # add in all the tasks that start first at the same time
        while cur_task < len(all_tasks) and all_tasks[cur_task][0] <= cur_time:
            _, process_time, idx = all_tasks[cur_task]
            heapq.heappush(h, (process_time, idx))
            cur_task += 1
        
        # now we can drain our heap
        while h:
            process_time, task = heapq.heappop(h)
            res.append(task)

            # as we process the task, we can see if we need to add more tasks to our heapq
            cur_time += process_time

            # there may be a scenario where our cpu idles after this task is complete
            # we must advance cur_time then
            if not h and cur_task < len(all_tasks) and all_tasks[cur_task][0] > cur_time:
                cur_time = all_tasks[cur_task][0]

            while cur_task < len(all_tasks) and all_tasks[cur_task][0] <= cur_time:
                _, process_time, idx = all_tasks[cur_task]
                heapq.heappush(h, (process_time, idx))
                cur_task += 1
            
            
        
        return res



        