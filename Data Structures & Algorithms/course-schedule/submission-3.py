from collections import deque
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        dependency = {}
        indegree = [0] * numCourses

        for course, pre in prerequisites:
            if course in dependency:
                dependency[course].append(pre)
            else:
                dependency[course] = [pre]
            
            indegree[pre] += 1

        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)

        while queue:

            node = queue.popleft()

            for neighbor in dependency.get(node, []):
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
            
        for i in range(numCourses):
            if indegree[i] != 0:
                return False
        return True


        



        