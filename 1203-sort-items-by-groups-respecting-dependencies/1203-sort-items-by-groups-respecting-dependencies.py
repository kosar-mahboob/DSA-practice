class Solution:
    def sortItems(self, n: int, m: int, group: List[int], beforeItems: List[List[int]]) -> List[int]:
        # Assign unique group IDs to items that belong to no group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Build graphs
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1
                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        def topo_sort(graph, indegree):
            q = deque([i for i in range(len(graph)) if indegree[i] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in graph[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)
            return order if len(order) == len(graph) else []

        # Topological sort groups
        group_order = topo_sort(group_graph, group_indegree)
        if not group_order:
            return []

        # Topological sort items within each group
        items_in_group = defaultdict(list)
        for i in range(n):
            items_in_group[group[i]].append(i)

        res = []
        for g in group_order:
            if not items_in_group[g]:
                continue
            # Subgraph for items in this group
            sub_nodes = items_in_group[g]
            sub_set = set(sub_nodes)
            local_indegree = {}
            local_graph = defaultdict(list)
            for u in sub_nodes:
                local_indegree[u] = 0
            for u in sub_nodes:
                for v in item_graph[u]:
                    if v in sub_set:
                        local_graph[u].append(v)
                        local_indegree[v] += 1
            
            q = deque([u for u in sub_nodes if local_indegree[u] == 0])
            order = []
            while q:
                u = q.popleft()
                order.append(u)
                for v in local_graph[u]:
                    local_indegree[v] -= 1
                    if local_indegree[v] == 0:
                        q.append(v)
            
            if len(order) != len(sub_nodes):
                return []
            res.extend(order)

        return res