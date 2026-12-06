from collections import deque
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        dependency = {}
        indegree = [0] * numCourses

        for pre, course in prerequisites:
            if course in dependency:
                dependency[course].append(pre)
            else:
                dependency[course] = [pre]
            
            indegree[pre] += 1

        result = [] 
        queue = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                queue.append(i)
                result.append(i)

        while queue:

            node = queue.popleft()

            for neighbor in dependency.get(node, []):
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)
                    result.append(neighbor)
            
        for i in range(numCourses):
            if indegree[i] != 0:
                return []
        return result


        