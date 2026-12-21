class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        
        adj = {i: [] for i in range(numCourses)}

        for course, prereq in prerequisites:
            adj[prereq].append(course)

        visit = set()
        def dfs(course):
            if course in visit:
                return False

            if adj[course] == []:
                return True
            
            visit.add(course)

            for prereq in adj[course]:
                if dfs(prereq) == False:
                    return False

            visit.remove(course)
            adj[course]=[]

            return True
        
        for x in range(numCourses):
            if dfs(x) == False:
                return False
        return True



            
            
