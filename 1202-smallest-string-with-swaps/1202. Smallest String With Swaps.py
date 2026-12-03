class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        
        graph = {i: [] for i in range(len(s))}
        for a, b in pairs:
            graph[a].append(b)
            graph[b].append(a)
        
        comps = defaultdict(list)
        letters = defaultdict(list)

        #all the letters in the connected component can be changed
        ID = 0
        seen = set()
        def dfs(node):
            for nei in graph[node]:
                if nei not in seen:
                    seen.add(nei)
                    comps[ID].append(nei)
                    letters[ID].append(s[nei])
                    dfs(nei)
        for node in graph:
            if node not in seen:
                seen.add(node)
                comps[ID].append(node)
                letters[ID].append(s[node])
                dfs(node)
                ID += 1
        

        for key, value in letters.items():
            value.sort()
        
        list_s = list(s)
        for key, value in comps.items():
            value.sort()
            for i in range(len(value)):
                list_s[value[i]] = letters[key][i]
        return "".join(list_s)
        