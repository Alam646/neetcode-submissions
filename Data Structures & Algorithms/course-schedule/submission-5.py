class Solution:
    """
    Problem:
        Given `numCourses` courses labeled from `0` to `numCourses - 1` and a
        list of prerequisite pairs `[course, prereq]` meaning `prereq` must be
        taken before `course`, return `True` if it is possible to finish all
        courses, or `False` otherwise.

    Pattern:
        Topological Sort / Directed Graph Cycle Detection (Kahn's Algorithm — BFS).

    Intuition:
        - Outgoing Map (`adj`): Maps each prerequisite course to the list of
          courses it unlocks (`prereq -> [courses]`) so we know who to notify
          once a course is completed.
        - Blocker Scoreboard (`indegree`): Tracks how many prerequisites are
          still blocking each course. A count of `0` means the course is
          unlocked and ready to take immediately.
        - Ready Queue (`unlocked`): A FIFO deque seeded with all `0`-indegree
          courses. Popping a course simulates taking it, decrements the
          `indegree` of each course it unlocks, and enqueues any neighbor that
          just dropped to `0`.
        - Cycle Detection via Count (`completed`): Courses trapped inside a
          cycle never reach `indegree == 0` and never enter `unlocked`. If the
          queue runs dry with `completed < numCourses`, a cycle exists.

    Complexity:
        - Time Complexity: O(V + E) — where V is `numCourses` (nodes) and E is
          `len(prerequisites)` (edges). Every course is enqueued and popped at
          most once, and every prerequisite edge is processed once.
        - Space Complexity: O(V + E) — auxiliary space for the `adj` dictionary
          (O(V + E)), plus the `indegree` list and `unlocked` deque (O(V)).
    """

    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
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
        completed = 0

        # Process unlocked courses until no legal next course remains
        while unlocked:
            # Take the next available course from the front of the queue
            unlock = unlocked.popleft()
            completed += 1

            # Notify every course that was waiting on `unlock`
            for x in adj[unlock]:
                indegree[x] -= 1
                # Only enqueue `x` once all of its prerequisites are finished
                if indegree[x] == 0:
                    unlocked.append(x)

            # Early exit as soon as every course has been completed
            if completed == numCourses:
                return True

        # Queue emptied before finishing all courses -> a cycle blocked the rest
        return False