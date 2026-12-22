class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Build an empty adjacency list for every course (0 to numCourses - 1)
        adj = {i: [] for i in range(numCourses)}

        indegree = []
        for ind in range(numCourses):
            indegree.append(0)

        # Populate directed edges: `prereq` unlocks `course`
        for course, prereq in prerequisites:
            adj[prereq].append(course)
            indegree[course] += 1
        
        unlocked = collections.deque()
        for course in range(0, numCourses):
            if indegree[course] == 0:
                unlocked.append(course)
                
        completed = 0

        while unlocked:
            unlock = unlocked.popleft()
            completed += 1
            for x in adj[unlock]:
                indegree[x] -= 1
                if indegree[x] == 0:
                    unlocked.append(x)

            if completed == numCourses:
                return True

        return False

