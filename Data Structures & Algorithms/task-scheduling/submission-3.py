class Solution:
    """
    Problem:
        Given an array of CPU `tasks` (`'A'`-`'Z'`) and a cooldown integer `n`,
        return the minimum number of CPU cycles required to finish all tasks
        such that identical tasks are separated by at least `n` cycles.

    Pattern:
        Greedy Frequency Scheduling with Max-Heap (Ready Pool) + FIFO Queue (Cooldown).

    Intuition:
        - Hash Map (`hash`): Counts the frequency of each task. Task names do not
          affect scheduling—only how many copies of each task remain.
        - Max-Heap (`maxheap`): Stores negated remaining counts of tasks that are
          currently eligible to run. Always executing the task with the largest
          remaining count starts its cooldown gaps as early as possible, minimizing
          trailing idle cycles.
        - Cooldown Queue (`q`): Stores `(remaining_count, ready_time)` pairs for
          tasks currently cooling down. Because every executed task waits the exact
          same `n` cycles, tasks expire in strict FIFO order, so the earliest
          waking task is always at `q[0]`.
        - Cycle Simulation (`timer`): Advances 1 tick per iteration until both
          `maxheap` and `q` are empty, automatically accounting for idle ticks
          whenever `maxheap` is empty.

    Complexity:
        - Time Complexity: O(m) — where `m` is `len(tasks)`. Because there are at
          most 26 distinct uppercase letters, every heap operation is O(log 26) = O(1),
          and each task instance is pushed/popped once across the simulation.
        - Space Complexity: O(1) — the frequency map, heap, and queue each hold at
          most 26 entries (one per unique letter `'A'`-`'Z'`).
    """
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Count remaining occurrences of each task type
        hash = {}
        for x in tasks:
            if x in hash:
                hash[x] += 1
            else:
                hash[x] = 1

        # Build a Max-Heap of negated counts so the most frequent task sits at index 0
        maxheap = []
        for x in hash:
            heapq.heappush(maxheap, -(hash[x]))

        timer = 0
        q = collections.deque() # Holds (negated_remaining_count, ready_time)

        # Simulate CPU cycles until no tasks are ready and none are cooling down
        while maxheap or q:
            timer += 1

            # Execute 1 copy of the highest-frequency ready task (or sit idle if empty)
            if maxheap:
                count = heapq.heappop(maxheap)
                count += 1   # Decrement remaining copies (moves negative toward 0)

                # If copies still remain, lock the task in cooldown until `timer + n`
                if count != 0:
                    q.append((count, timer + n))

            # Release the front task back to the ready pool once its cooldown expires
            if q and q[0][1] == timer:
                val, _ = q.popleft()
                heapq.heappush(maxheap, val)

        return timer