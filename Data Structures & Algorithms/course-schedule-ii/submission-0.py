class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Build an empty adjacency list for every course (0 to numCourses - 1)
        adj = {i: [] for i in range(numCourses)}

        # Initialize blocker counts: one `0` slot per course
        indegree = []
        for ind in range(numCourses):
            indegree.append(0)

        # Populate directed edges (`prereq -> course`) and tally incoming blockers
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1

        # Seed the FIFO queue with all day-one courses (0 blocking prerequisites)
        unlocked = collections.deque()
        for course in range(0, numCourses):
            if indegree[course] == 0:
                unlocked.append(course)

        # Counts how many courses have been successfully taken
        order = []

        # Process unlocked courses until no legal next course remains
        while unlocked:
            # Take the next available course from the front of the queue
            unlock = unlocked.popleft()
            order.append(unlock)

            # Notify every course that was waiting on `unlock`
            for x in adj[unlock]:
                indegree[x] -= 1
                # Only enqueue `x` once all of its prerequisites are finished
                if indegree[x] == 0:
                    unlocked.append(x)

            # Early exit as soon as every course has been completed
            if len(order) == numCourses:
                return order

        # Queue emptied before finishing all courses -> a cycle blocked the rest
        return []