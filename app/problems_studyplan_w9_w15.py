from typing import Any, Dict, List

STUDYPLAN_NEW_W9_W15: List[Dict[str, Any]] = [
    # ==================== WEEK 9 ====================
    {
        "id": "w9-all-paths-source-target",
        "track": "studyplan",
        "week": 9,
        "order": 2,
        "is_bonus": False,
        "category": "Graphs",
        "title": "All Paths From Source to Target",
        "title_zh": "所有可能的路径 (DAG 回溯)",
        "difficulty": "Medium",
        "source": "LeetCode #797 • Week 9 Graphs",
        "leetcode_url": "https://leetcode.com/problems/all-paths-from-source-to-target/",
        "tags": ["Graph", "DFS", "Backtracking"],
        "estimated_mins": 12,
        "description": (
            "给你一个有 `n` 个节点的 **有向无环图 (DAG)** `graph`，其中 `graph[i]` 是节点 `i` 可以访问的所有节点列表。\n"
            "请你找出所有从节点 `0` 到节点 `n - 1` 的路径并输出（按任意顺序返回）。\n\n"
            "Given a DAG, return all possible paths from node `0` to node `n - 1`."
        ),
        "examples": [
            {"input": "graph = [[1,2],[3],[3],[]]", "output": "[[0,1,3],[0,2,3]]"},
        ],
        "hints": [
            "因为是有向无环图 (DAG)，不存在环，所以不需要 `visited` 集合！从 `0` 开始 DFS 回溯即可。",
        ],
        "starter_code": (
            "def all_paths_source_target(graph: list[list[int]]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def all_paths_source_target(graph: list[list[int]]) -> list[list[int]]:\n"
            "    target = len(graph) - 1\n"
            "    res = []\n"
            "    path = [0]\n"
            "    def dfs(u: int) -> None:\n"
            "        if u == target:\n"
            "            res.append(path[:])\n"
            "            return\n"
            "        for v in graph[u]:\n"
            "            path.append(v)\n"
            "            dfs(v)\n"
            "            path.pop()\n"
            "    dfs(0)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(2^n · n)",
            "space": "O(n)",
            "notes": "记住 `res.append(path[:])` 要拷贝快照，否则后续 `pop()` 会修改已存入的结果。",
        },
        "test_cases": [
            {"kind": "unordered_outer_list", "fn_name": "all_paths_source_target", "args": [[[1, 2], [3], [3], []]], "expected": [[0, 1, 3], [0, 2, 3]]},
            {"kind": "unordered_outer_list", "fn_name": "all_paths_source_target", "args": [[[4, 3, 1], [3, 2, 4], [3], [4], []]], "expected": [[0, 4], [0, 3, 4], [0, 1, 3, 4], [0, 1, 2, 3, 4], [0, 1, 4]]},
        ],
    },
    {
        "id": "w9-word-search-ii",
        "track": "studyplan",
        "week": 9,
        "order": 3,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Word Search II",
        "title_zh": "单词搜索 II (Trie + 剪枝回溯)",
        "difficulty": "Hard",
        "source": "LeetCode #212 • Week 9 Graphs",
        "leetcode_url": "https://leetcode.com/problems/word-search-ii/",
        "tags": ["Trie", "Backtracking", "Matrix"],
        "estimated_mins": 25,
        "description": (
            "给定一个 `m × n` 二维字符网格 `board` 和一个单词列表 `words`，找出所有同时在二维网格和字典中出现的单词（不能在同一单词中重复使用同一单元格）。\n\n"
            "Return all words on the `board` from the given `words` list."
        ),
        "examples": [
            {"input": 'board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]], words = ["oath","pea","eat","rain"]', "output": '["eat","oath"]'},
        ],
        "hints": [
            "将 `words` 全部插入一棵 Trie，然后从网格每个格子出发同步在 Trie 中游走！",
            "关键剪枝：找到单词后将 Trie 节点的 `'#'` 置空防止重复加入，并在子节点为空时从父节点删除叶节点（Trie 剪枝），避免超时。",
        ],
        "starter_code": (
            "def find_words(board: list[list[str]], words: list[str]) -> list[str]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def find_words(board: list[list[str]], words: list[str]) -> list[str]:\n"
            "    trie = {}\n"
            "    for w in words:\n"
            "        node = trie\n"
            "        for ch in w:\n"
            "            node = node.setdefault(ch, {})\n"
            "        node['#'] = w\n"
            "    m, n = len(board), len(board[0])\n"
            "    res = []\n"
            "    def dfs(r: int, c: int, parent: dict) -> None:\n"
            "        ch = board[r][c]\n"
            "        cur = parent[ch]\n"
            "        word = cur.pop('#', None)\n"
            "        if word is not None:\n"
            "            res.append(word)\n"
            "        board[r][c] = '*'\n"
            "        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n"
            "            nr, nc = r + dr, c + dc\n"
            "            if 0 <= nr < m and 0 <= nc < n and board[nr][nc] in cur:\n"
            "                dfs(nr, nc, cur)\n"
            "        board[r][c] = ch\n"
            "        if not cur:\n"
            "            parent.pop(ch)\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            if board[r][c] in trie:\n"
            "                dfs(r, c, trie)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(m·n·4·3^(L-1))",
            "space": "O(总字典字符数)",
            "notes": "`if not cur: parent.pop(ch)` 是 LeetCode 212 避免大数据 TLE 的杀手级剪枝。",
        },
        "test_cases": [
            {
                "kind": "unordered_list",
                "fn_name": "find_words",
                "args": [[["o", "a", "a", "n"], ["e", "t", "a", "e"], ["i", "h", "k", "r"], ["i", "f", "l", "v"]], ["oath", "pea", "eat", "rain"]],
                "expected": ["eat", "oath"],
            },
            {
                "kind": "unordered_list",
                "fn_name": "find_words",
                "args": [[["a", "b"], ["c", "d"]], ["abcb"]],
                "expected": [],
            },
        ],
    },
    {
        "id": "w9-clone-graph",
        "track": "studyplan",
        "week": 9,
        "order": 4,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Clone Graph",
        "title_zh": "克隆图 (深拷贝无向图)",
        "difficulty": "Medium",
        "source": "LeetCode #133 • Week 9 Graphs",
        "leetcode_url": "https://leetcode.com/problems/clone-graph/",
        "tags": ["Graph", "DFS", "BFS", "Hash Map"],
        "estimated_mins": 15,
        "description": (
            "给你无向连通图中一个节点的引用 `node`（`Node(val, neighbors)`），请你返回该图的 **深拷贝**。\n\n"
            "Return a deep copy (clone) of a connected undirected graph given a `Node` reference."
        ),
        "examples": [
            {"input": "adjList = [[2,4],[1,3],[2,4],[1,3]]", "output": "[[2,4],[1,3],[2,4],[1,3]]"},
        ],
        "hints": [
            "用哈希表 `clones: dict[Node, Node]` 记录「原节点 -> 新节点」映射，遇到已克隆过的节点直接返回 `clones[cur]` 防止死循环！",
        ],
        "starter_code": (
            "# Available class: Node(val=0, neighbors=None)\n"
            "def clone_graph(node: Node | None) -> Node | None:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def clone_graph(node: Node | None) -> Node | None:\n"
            "    if not node:\n"
            "        return None\n"
            "    clones = {}\n"
            "    def dfs(cur: Node) -> Node:\n"
            "        if cur in clones:\n"
            "            return clones[cur]\n"
            "        copy = Node(cur.val)\n"
            "        clones[cur] = copy\n"
            "        for nb in cur.neighbors:\n"
            "            copy.neighbors.append(dfs(nb))\n"
            "        return copy\n"
            "    return dfs(node)\n"
        ),
        "complexity": {
            "time": "O(V + E)",
            "space": "O(V)",
            "notes": "必须先将 `clones[cur] = copy` 存入字典再递归邻居，否则遇到环会无限递归。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "4-node cycle graph",
                "input_text": "adjList = [[2,4],[1,3],[2,4],[1,3]]",
                "expected_text": "Deep copy with matching structure & distinct object ids",
                "test_code": (
                    "n1, n2, n3, n4 = Node(1), Node(2), Node(3), Node(4)\n"
                    "n1.neighbors = [n2, n4]; n2.neighbors = [n1, n3]\n"
                    "n3.neighbors = [n2, n4]; n4.neighbors = [n1, n3]\n"
                    "c1 = clone_graph(n1)\n"
                    "def serialize(start):\n"
                    "    if not start: return {}\n"
                    "    seen = {}; q = [start]; ids = set()\n"
                    "    while q:\n"
                    "        u = q.pop(0)\n"
                    "        if u.val in seen: continue\n"
                    "        ids.add(id(u))\n"
                    "        seen[u.val] = sorted(v.val for v in u.neighbors)\n"
                    "        for v in u.neighbors:\n"
                    "            if v.val not in seen: q.append(v)\n"
                    "    return seen, ids\n"
                    "orig_adj, orig_ids = serialize(n1)\n"
                    "clone_adj, clone_ids = serialize(c1) if c1 else ({}, set())\n"
                    "actual_str = f'{clone_adj} (distinct={len(orig_ids & clone_ids) == 0})'\n"
                    "expected_str = f'{orig_adj} (distinct=True)'\n"
                    "passed = (clone_adj == orig_adj) and len(orig_ids & clone_ids) == 0 and len(clone_ids) == 4\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Empty graph None",
                "input_text": "node = None",
                "expected_text": "None",
                "test_code": (
                    "out = clone_graph(None)\n"
                    "actual_str = repr(out)\n"
                    "expected_str = 'None'\n"
                    "passed = (out is None)\n"
                ),
            },
        ],
    },
    {
        "id": "w9-course-schedule",
        "track": "studyplan",
        "week": 9,
        "order": 5,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Course Schedule",
        "title_zh": "课程表 (判断有向图是否有环)",
        "difficulty": "Medium",
        "source": "LeetCode #207 • Week 9 Graphs",
        "leetcode_url": "https://leetcode.com/problems/course-schedule/",
        "tags": ["Graph", "Topological Sort", "BFS", "DFS"],
        "estimated_mins": 15,
        "description": (
            "你这个学期必须选修 `num_courses` 门课程，记为 `0` 到 `num_courses - 1`。先修条件 `[a, b]` 表示修 `a` 之前必须先修 `b`。\n"
            "判断是否可能完成所有课程的学习（即图中是否存在环）。\n\n"
            "Return `True` if you can finish all courses given prerequisites, else `False`."
        ),
        "examples": [
            {"input": "num_courses = 2, prerequisites = [[1,0]]", "output": "True"},
            {"input": "num_courses = 2, prerequisites = [[1,0],[0,1]]", "output": "False"},
        ],
        "hints": [
            "Kahn 算法（入度表 + BFS）：每次把入度为 0 的课加入队列弹出，将其后继课入度减 1，最后看修完的课数是否等于 `num_courses`。",
        ],
        "starter_code": (
            "from collections import deque\n\n"
            "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:\n"
            "    adj = [[] for _ in range(num_courses)]\n"
            "    indeg = [0] * num_courses\n"
            "    for a, b in prerequisites:\n"
            "        adj[b].append(a)\n"
            "        indeg[a] += 1\n"
            "    q = deque(i for i in range(num_courses) if indeg[i] == 0)\n"
            "    taken = 0\n"
            "    while q:\n"
            "        u = q.popleft()\n"
            "        taken += 1\n"
            "        for v in adj[u]:\n"
            "            indeg[v] -= 1\n"
            "            if indeg[v] == 0:\n"
            "                q.append(v)\n"
            "    return taken == num_courses\n"
        ),
        "complexity": {
            "time": "O(V + E)",
            "space": "O(V + E)",
            "notes": "也可以用三色 DFS（0=未访问, 1=访问中/在栈内, 2=已完成）检测回边。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "can_finish", "args": [2, [[1, 0]]], "expected": True},
            {"kind": "function", "fn_name": "can_finish", "args": [2, [[1, 0], [0, 1]]], "expected": False},
            {"kind": "function", "fn_name": "can_finish", "args": [4, [[1, 0], [2, 0], [3, 1], [3, 2]]], "expected": True},
        ],
    },
    {
        "id": "w9-pacific-atlantic",
        "track": "studyplan",
        "week": 9,
        "order": 6,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Pacific Atlantic Water Flow",
        "title_zh": "太平洋大西洋水流问题",
        "difficulty": "Medium",
        "source": "LeetCode #417 • Week 9 Graphs",
        "leetcode_url": "https://leetcode.com/problems/pacific-atlantic-water-flow/",
        "tags": ["Graph", "BFS", "DFS", "Matrix"],
        "estimated_mins": 20,
        "description": (
            "有一个 `m × n` 的矩形岛屿，左边界和上边界临 **太平洋**，右边界和下边界临 **大西洋**。`heights[r][c]` 表示该单元格海拔高度，雨水只能从高处或等高处流向相邻低处。\n"
            "返回既可以流向太平洋也可以流向大西洋的所有网格坐标 `[r, c]`。\n\n"
            "Return all coordinates `[r, c]` from which rainwater can flow to both the Pacific and Atlantic oceans."
        ),
        "examples": [
            {"input": "heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]", "output": "[[0,4],[1,3],[1,4],[2,2],[3,0],[3,1],[4,0]]"},
        ],
        "hints": [
            "正难则反！分别从太平洋边界和大西洋边界 **逆流而上**（只往高度 `>= 当前高度` 的邻居走），分别得到可达集合 `pac` 和 `atl`，取交集即可！",
        ],
        "starter_code": (
            "def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def pacific_atlantic(heights: list[list[int]]) -> list[list[int]]:\n"
            "    if not heights or not heights[0]:\n"
            "        return []\n"
            "    m, n = len(heights), len(heights[0])\n"
            "    def dfs(r: int, c: int, visited: set) -> None:\n"
            "        visited.add((r, c))\n"
            "        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n"
            "            nr, nc = r + dr, c + dc\n"
            "            if (\n"
            "                0 <= nr < m and 0 <= nc < n\n"
            "                and (nr, nc) not in visited\n"
            "                and heights[nr][nc] >= heights[r][c]\n"
            "            ):\n"
            "                dfs(nr, nc, visited)\n"
            "    pac, atl = set(), set()\n"
            "    for r in range(m):\n"
            "        dfs(r, 0, pac)\n"
            "        dfs(r, n - 1, atl)\n"
            "    for c in range(n):\n"
            "        dfs(0, c, pac)\n"
            "        dfs(m - 1, c, atl)\n"
            "    return [[r, c] for r, c in sorted(pac & atl)]\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(m·n)",
            "notes": "从海洋边界逆向爬坡，把 O((mn)²) 暴力搜索优化为线性 O(mn)。",
        },
        "test_cases": [
            {
                "kind": "unordered_outer_list",
                "fn_name": "pacific_atlantic",
                "args": [[[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]]],
                "expected": [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
            },
            {
                "kind": "unordered_outer_list",
                "fn_name": "pacific_atlantic",
                "args": [[[1]]],
                "expected": [[0, 0]],
            },
        ],
    },
    {
        "id": "w9-longest-common-prefix",
        "track": "studyplan",
        "week": 9,
        "order": 8,
        "is_bonus": True,
        "category": "Graphs",
        "title": "Longest Common Prefix",
        "title_zh": "最长公共前缀",
        "difficulty": "Easy",
        "source": "LeetCode #14 • Week 9 Bonus",
        "leetcode_url": "https://leetcode.com/problems/longest-common-prefix/",
        "tags": ["String", "Trie", "Bonus"],
        "estimated_mins": 8,
        "description": (
            "编写一个函数来查找字符串数组中的最长公共前缀。如果不存在公共前缀，返回空字符串 `\"\"`。\n\n"
            "Find the longest common prefix string amongst an array of strings."
        ),
        "examples": [
            {"input": 'strs = ["flower","flow","flight"]', "output": '"fl"'},
            {"input": 'strs = ["dog","racecar","car"]', "output": '""'},
        ],
        "hints": [
            "纵向扫描每一列字符，或巧妙利用字典序排序后只需比较 `min(strs)` 与 `max(strs)` 的公共前缀。",
        ],
        "starter_code": (
            "def longest_common_prefix(strs: list[str]) -> str:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def longest_common_prefix(strs: list[str]) -> str:\n"
            "    if not strs:\n"
            "        return ''\n"
            "    for i in range(len(strs[0])):\n"
            "        ch = strs[0][i]\n"
            "        for s in strs[1:]:\n"
            "            if i >= len(s) or s[i] != ch:\n"
            "                return strs[0][:i]\n"
            "    return strs[0]\n"
        ),
        "complexity": {
            "time": "O(S)（S 为所有字符串字符总数）",
            "space": "O(1)",
            "notes": "也可用 `zip(*strs)` 搭配 `len(set(chars)) == 1` 写出非常 Pythonic 的解法。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "longest_common_prefix", "args": [["flower", "flow", "flight"]], "expected": "fl"},
            {"kind": "function", "fn_name": "longest_common_prefix", "args": [["dog", "racecar", "car"]], "expected": ""},
            {"kind": "function", "fn_name": "longest_common_prefix", "args": [["ab", "a"]], "expected": "a"},
        ],
    },

    # ==================== WEEK 10 ====================
    {
        "id": "w10-connected-components",
        "track": "studyplan",
        "week": 10,
        "order": 1,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Number of Connected Components in an Undirected Graph",
        "title_zh": "无向图中连通分量的数目 (并查集)",
        "difficulty": "Medium",
        "source": "LeetCode #323 • Week 10 Graphs",
        "leetcode_url": "https://protegejj.gitbook.io/algorithm-practice/leetcode/graph/323-number-of-connected-components-in-an-undirected-graph",
        "tags": ["Union Find", "Graph", "DFS"],
        "estimated_mins": 14,
        "description": (
            "给定编号从 `0` 到 `n - 1` 的 `n` 个节点和一个无向边列表 `edges`，请计算图中 **连通分量** 的数目。\n\n"
            "Given `n` nodes and undirected `edges`, return the number of connected components in the graph."
        ),
        "examples": [
            {"input": "n = 5, edges = [[0,1],[1,2],[3,4]]", "output": "2"},
            {"input": "n = 5, edges = [[0,1],[1,2],[2,3],[3,4]]", "output": "1"},
        ],
        "hints": [
            "并查集 (Union-Find) 经典模板题：初始连通分量数 `components = n`，每次成功合并两个原本不同集合的节点，就 `components -= 1`。",
        ],
        "starter_code": (
            "def count_components(n: int, edges: list[list[int]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def count_components(n: int, edges: list[list[int]]) -> int:\n"
            "    parent = list(range(n))\n"
            "    rank = [1] * n\n"
            "    def find(x: int) -> int:\n"
            "        while parent[x] != x:\n"
            "            parent[x] = parent[parent[x]]\n"
            "            x = parent[x]\n"
            "        return x\n"
            "    components = n\n"
            "    for a, b in edges:\n"
            "        ra, rb = find(a), find(b)\n"
            "        if ra != rb:\n"
            "            if rank[ra] < rank[rb]:\n"
            "                ra, rb = rb, ra\n"
            "            parent[rb] = ra\n"
            "            rank[ra] += rank[rb]\n"
            "            components -= 1\n"
            "    return components\n"
        ),
        "complexity": {
            "time": "O(V + E·α(V))",
            "space": "O(V)",
            "notes": "路径压缩 + 按秩合并后单次操作均摊接近 O(1)。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "count_components", "args": [5, [[0, 1], [1, 2], [3, 4]]], "expected": 2},
            {"kind": "function", "fn_name": "count_components", "args": [5, [[0, 1], [1, 2], [2, 3], [3, 4]]], "expected": 1},
            {"kind": "function", "fn_name": "count_components", "args": [4, []], "expected": 4},
        ],
    },
    {
        "id": "w10-alien-dictionary",
        "track": "studyplan",
        "week": 10,
        "order": 3,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Alien Dictionary",
        "title_zh": "火星词典 (拓扑排序建图)",
        "difficulty": "Hard",
        "source": "LeetCode #269 / LintCode #892 • Week 10 Graphs",
        "leetcode_url": "https://www.lintcode.com/problem/alien-dictionary/",
        "tags": ["Topological Sort", "Graph", "BFS"],
        "estimated_mins": 25,
        "description": (
            "给你一个按火星文非严格递增排列的单词列表 `words`。请推导出火星文字母表的 **任意一个合法顺序**；如果不存在合法顺序（如存在环或前缀不合法 `[\"abc\", \"ab\"]`），返回 `\"\"`。\n\n"
            "Given a list of words sorted lexicographically in an alien language, return a valid ordering of its characters (or `\"\"` if invalid)."
        ),
        "examples": [
            {"input": 'words = ["wrt","wrf","er","ett","rftt"]', "output": '"wertf"'},
            {"input": 'words = ["z","x","z"]', "output": '""'},
        ],
        "hints": [
            "比较相邻两个单词 `w1, w2` 找到 **第一个不同字符** `c1 != c2`，建立有向边 `c1 -> c2`！",
            "易漏边界：如果 `len(w1) > len(w2)` 且 `w1.startswith(w2)`（例如 `[\"abc\", \"ab\"]`），直接返回 `\"\"`！最后用 Kahn 拓扑排序判断是否所有出现过的字符都能输出。",
        ],
        "starter_code": (
            "from collections import deque\n\n"
            "def alien_order(words: list[str]) -> str:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def alien_order(words: list[str]) -> str:\n"
            "    adj = {ch: set() for w in words for ch in w}\n"
            "    indeg = {ch: 0 for ch in adj}\n"
            "    for w1, w2 in zip(words, words[1:]):\n"
            "        if len(w1) > len(w2) and w1.startswith(w2):\n"
            "            return ''\n"
            "        for c1, c2 in zip(w1, w2):\n"
            "            if c1 != c2:\n"
            "                if c2 not in adj[c1]:\n"
            "                    adj[c1].add(c2)\n"
            "                    indeg[c2] += 1\n"
            "                break\n"
            "    q = deque(ch for ch, d in indeg.items() if d == 0)\n"
            "    order = []\n"
            "    while q:\n"
            "        ch = q.popleft()\n"
            "        order.append(ch)\n"
            "        for nxt in adj[ch]:\n"
            "            indeg[nxt] -= 1\n"
            "            if indeg[nxt] == 0:\n"
            "                q.append(nxt)\n"
            "    return ''.join(order) if len(order) == len(adj) else ''\n"
        ),
        "complexity": {
            "time": "O(C)（C 为所有单词总字符数）",
            "space": "O(1) 或 O(U + min(U², N))（U 为唯一字母数）",
            "notes": "注意去重边 `if c2 not in adj[c1]` 否则 `indeg[c2]` 会重复增加。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Standard alien dict",
                "input_text": 'words = ["wrt","wrf","er","ett","rftt"]',
                "expected_text": '"wertf"',
                "test_code": (
                    "out = alien_order(['wrt', 'wrf', 'er', 'ett', 'rftt'])\n"
                    "actual_str = repr(out)\n"
                    "expected_str = \"'wertf'\"\n"
                    "passed = (out == 'wertf')\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Cycle invalid",
                "input_text": 'words = ["z","x","z"]',
                "expected_text": '""',
                "test_code": (
                    "out = alien_order(['z', 'x', 'z'])\n"
                    "actual_str = repr(out)\n"
                    "expected_str = \"''\"\n"
                    "passed = (out == '')\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Prefix invalid [abc, ab]",
                "input_text": 'words = ["abc","ab"]',
                "expected_text": '""',
                "test_code": (
                    "out = alien_order(['abc', 'ab'])\n"
                    "actual_str = repr(out)\n"
                    "expected_str = \"''\"\n"
                    "passed = (out == '')\n"
                ),
            },
        ],
    },
    {
        "id": "w10-graph-valid-tree",
        "track": "studyplan",
        "week": 10,
        "order": 4,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Graph Valid Tree",
        "title_zh": "以图判树",
        "difficulty": "Medium",
        "source": "LeetCode #261 / LintCode #178 • Week 10 Graphs",
        "leetcode_url": "https://www.lintcode.com/problem/graph-valid-tree/",
        "tags": ["Union Find", "Graph", "DFS"],
        "estimated_mins": 14,
        "description": (
            "给定编号从 `0` 到 `n - 1` 的 `n` 个节点和无向边列表 `edges`，判断这些边是否能构成一棵合法的 **树**。\n\n"
            "Check whether `n` nodes and undirected `edges` form a valid tree."
        ),
        "examples": [
            {"input": "n = 5, edges = [[0,1],[0,2],[0,3],[1,4]]", "output": "True"},
            {"input": "n = 5, edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]", "output": "False"},
        ],
        "hints": [
            "一棵包含 `n` 个节点的树满足两个充要条件：1) 边数恰好等于 `n - 1`；2) 无环（或全图连通）。用并查集检查是否存在自环/重复连接，并在开始前直接判断 `len(edges) == n - 1`。",
        ],
        "starter_code": (
            "def valid_tree(n: int, edges: list[list[int]]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def valid_tree(n: int, edges: list[list[int]]) -> bool:\n"
            "    if len(edges) != n - 1:\n"
            "        return False\n"
            "    parent = list(range(n))\n"
            "    def find(x: int) -> int:\n"
            "        while parent[x] != x:\n"
            "            parent[x] = parent[parent[x]]\n"
            "            x = parent[x]\n"
            "        return x\n"
            "    for a, b in edges:\n"
            "        ra, rb = find(a), find(b)\n"
            "        if ra == rb:\n"
            "            return False\n"
            "        parent[rb] = ra\n"
            "    return True\n"
        ),
        "complexity": {
            "time": "O(V·α(V))",
            "space": "O(V)",
            "notes": "`len(edges) == n - 1` 且无环 ⇔ 连通且无环 ⇔ 是一棵树。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "valid_tree", "args": [5, [[0, 1], [0, 2], [0, 3], [1, 4]]], "expected": True},
            {"kind": "function", "fn_name": "valid_tree", "args": [5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], "expected": False},
            {"kind": "function", "fn_name": "valid_tree", "args": [1, []], "expected": True},
        ],
    },
    {
        "id": "w10-median-finder",
        "track": "studyplan",
        "week": 10,
        "order": 6,
        "is_bonus": False,
        "category": "Graphs",
        "title": "Find Median from Data Stream",
        "title_zh": "数据流的中位数 (对顶双堆)",
        "difficulty": "Hard",
        "source": "LeetCode #295 • Week 10 Graphs",
        "leetcode_url": "https://leetcode.com/problems/find-median-from-data-stream/",
        "tags": ["Heap", "Design", "Data Stream"],
        "estimated_mins": 20,
        "description": (
            "设计一个支持以下两种操作的数据结构 `MedianFinder`：\n"
            "- `addNum(num)`：从数据流中添加一个整数到数据结构中；\n"
            "- `findMedian()`：返回目前所有元素的中位数（浮点数）。\n\n"
            "Design `MedianFinder` with `addNum` and `findMedian` in O(log n) / O(1)."
        ),
        "examples": [
            {"input": "addNum(1), addNum(2), findMedian(), addNum(3), findMedian()", "output": "[None, None, 1.5, None, 2.0]"},
        ],
        "hints": [
            "对顶双堆：大顶堆 `low`（Python 中存 `-val`）存放较小的一半元素，小顶堆 `high` 存放较大的一半元素。",
            "保持 `len(low) == len(high)` 或 `len(low) == len(high) + 1`，且 `low` 的堆顶 `<= high` 的堆顶。",
        ],
        "starter_code": (
            "import heapq\n\n"
            "class MedianFinder:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def addNum(self, num: int) -> None:\n"
            "        pass\n\n"
            "    def findMedian(self) -> float:\n"
            "        pass\n"
        ),
        "solution_code": (
            "import heapq\n\n"
            "class MedianFinder:\n"
            "    def __init__(self):\n"
            "        self.low = []   # max-heap via negation\n"
            "        self.high = []  # min-heap\n\n"
            "    def addNum(self, num: int) -> None:\n"
            "        heapq.heappush(self.low, -num)\n"
            "        heapq.heappush(self.high, -heapq.heappop(self.low))\n"
            "        if len(self.high) > len(self.low):\n"
            "            heapq.heappush(self.low, -heapq.heappop(self.high))\n\n"
            "    def findMedian(self) -> float:\n"
            "        if len(self.low) > len(self.high):\n"
            "            return float(-self.low[0])\n"
            "        return (-self.low[0] + self.high[0]) / 2.0\n"
        ),
        "complexity": {
            "time": "addNum O(log n)，findMedian O(1)",
            "space": "O(n)",
            "notes": "先入 `low` 再把最大值弹进 `high` 的两步平衡法极其简洁，不会破坏有序性。",
        },
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "MedianFinder",
                "ops": ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"],
                "args": [[], [1], [2], [], [3], []],
                "expected": [None, None, None, 1.5, None, 2.0],
            },
            {
                "kind": "class_ops",
                "class_name": "MedianFinder",
                "ops": ["MedianFinder", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"],
                "args": [[], [-1], [], [-2], [], [-3], []],
                "expected": [None, None, -1.0, None, -1.5, None, -2.0],
            },
        ],
    },

    # ==================== WEEK 11 ====================
    {
        "id": "w11-house-robber-ii",
        "track": "studyplan",
        "week": 11,
        "order": 3,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "House Robber II",
        "title_zh": "打家劫舍 II (环形房屋)",
        "difficulty": "Medium",
        "source": "LeetCode #213 • Week 11 DP",
        "leetcode_url": "https://leetcode.com/problems/house-robber-ii/",
        "tags": ["DP"],
        "estimated_mins": 14,
        "description": (
            "所有房屋围成 **一个圈**（第一间与最后一间相邻），其余规则与打家劫舍相同。返回今晚能偷窃到的最高金额。\n\n"
            "Houses are arranged in a circle; return the maximum amount you can rob without alerting the police."
        ),
        "examples": [
            {"input": "nums = [2,3,2]", "output": "3"},
            {"input": "nums = [1,2,3,1]", "output": "4"},
        ],
        "hints": [
            "首尾不能同时偷！拆成两个线性子问题取最大值：`rob_linear(nums[:-1])` 与 `rob_linear(nums[1:])`（注意 `len(nums) == 1` 的特判）。",
        ],
        "starter_code": (
            "def rob_ii(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def rob_ii(nums: list[int]) -> int:\n"
            "    if len(nums) == 1:\n"
            "        return nums[0]\n"
            "    def rob_linear(arr: list[int]) -> int:\n"
            "        prev2 = prev1 = 0\n"
            "        for x in arr:\n"
            "            prev2, prev1 = prev1, max(prev1, prev2 + x)\n"
            "        return prev1\n"
            "    return max(rob_linear(nums[:-1]), rob_linear(nums[1:]))\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)（如用下标切片可零拷贝）",
            "notes": "把环形 DP 破环为两条链是处理环形约束的标准技巧。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "rob_ii", "args": [[2, 3, 2]], "expected": 3},
            {"kind": "function", "fn_name": "rob_ii", "args": [[1, 2, 3, 1]], "expected": 4},
            {"kind": "function", "fn_name": "rob_ii", "args": [[5]], "expected": 5},
        ],
    },
    {
        "id": "w11-longest-common-subseq",
        "track": "studyplan",
        "week": 11,
        "order": 5,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "Longest Common Subsequence",
        "title_zh": "最长公共子序列 (LCS)",
        "difficulty": "Medium",
        "source": "LeetCode #1143 • Week 11 DP",
        "leetcode_url": "https://leetcode.com/problems/longest-common-subsequence/",
        "tags": ["DP", "String"],
        "estimated_mins": 16,
        "description": (
            "给定两个字符串 `text1` 和 `text2`，返回这两个字符串的最长 **公共子序列** 的长度（子序列不要求连续，但保持相对顺序）。\n\n"
            "Return the length of the longest common subsequence of `text1` and `text2`."
        ),
        "examples": [
            {"input": 'text1 = "abcde", text2 = "ace"', "output": "3"},
            {"input": 'text1 = "abc", text2 = "def"', "output": "0"},
        ],
        "hints": [
            "`dp[i][j]` 表示 `text1[:i]` 与 `text2[:j]` 的 LCS 长度：若 `text1[i-1] == text2[j-1]` 则 `1 + dp[i-1][j-1]`，否则 `max(dp[i-1][j], dp[i][j-1])`。",
        ],
        "starter_code": (
            "def longest_common_subsequence(text1: str, text2: str) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def longest_common_subsequence(text1: str, text2: str) -> int:\n"
            "    if len(text1) < len(text2):\n"
            "        text1, text2 = text2, text1\n"
            "    prev = [0] * (len(text2) + 1)\n"
            "    for c1 in text1:\n"
            "        cur = [0] * (len(text2) + 1)\n"
            "        for j, c2 in enumerate(text2, 1):\n"
            "            if c1 == c2:\n"
            "                cur[j] = prev[j - 1] + 1\n"
            "            else:\n"
            "                cur[j] = max(prev[j], cur[j - 1])\n"
            "        prev = cur\n"
            "    return prev[-1]\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(min(m, n))",
            "notes": "双字符串二维 DP 核心母题（Edit Distance、Distinct Subsequences 等都源于此）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "longest_common_subsequence", "args": ["abcde", "ace"], "expected": 3},
            {"kind": "function", "fn_name": "longest_common_subsequence", "args": ["abc", "abc"], "expected": 3},
            {"kind": "function", "fn_name": "longest_common_subsequence", "args": ["abc", "def"], "expected": 0},
        ],
    },
    {
        "id": "w11-bst-iterator",
        "track": "studyplan",
        "week": 11,
        "order": 6,
        "is_bonus": True,
        "category": "Dynamic Programming",
        "title": "Binary Search Tree Iterator",
        "title_zh": "二叉搜索树迭代器 (受控中序栈)",
        "difficulty": "Medium",
        "source": "LeetCode #173 • Week 11 Bonus",
        "leetcode_url": "https://leetcode.com/problems/binary-search-tree-iterator/",
        "tags": ["BST", "Stack", "Iterator", "Bonus"],
        "estimated_mins": 16,
        "description": (
            "实现一个二叉搜索树迭代器类 `BSTIterator`：\n"
            "- `__init__(root)`：初始化迭代器；\n"
            "- `next()`：返回下一个最小的数；\n"
            "- `hasNext()`：若存在下一个数返回 `True`，否则 `False`。\n"
            "要求均摊时间复杂度 `O(1)`，空间复杂度 `O(h)`（h 为树高）。\n\n"
            "Implement `BSTIterator` with O(1) amortized `next()` and O(h) memory."
        ),
        "examples": [
            {"input": "root = [7,3,15,None,None,9,20], ops: next, next, hasNext, next, ...", "output": "[3, 7, True, 9, True, 15, True, 20, False]"},
        ],
        "hints": [
            "把迭代中序遍历拆成受控惰性步进：辅助方法 `_push_left(node)` 一路向左压栈；`next()` 弹出栈顶并把 `node.right` 及其左链压栈。",
        ],
        "starter_code": (
            "class BSTIterator:\n"
            "    def __init__(self, root: TreeNode | None):\n"
            "        pass\n\n"
            "    def next(self) -> int:\n"
            "        pass\n\n"
            "    def hasNext(self) -> bool:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class BSTIterator:\n"
            "    def __init__(self, root: TreeNode | None):\n"
            "        self.stack = []\n"
            "        self._push_left(root)\n\n"
            "    def _push_left(self, node: TreeNode | None) -> None:\n"
            "        while node:\n"
            "            self.stack.append(node)\n"
            "            node = node.left\n\n"
            "    def next(self) -> int:\n"
            "        node = self.stack.pop()\n"
            "        if node.right:\n"
            "            self._push_left(node.right)\n"
            "        return node.val\n\n"
            "    def hasNext(self) -> bool:\n"
            "        return len(self.stack) > 0\n"
        ),
        "complexity": {
            "time": "hasNext O(1)，next 均摊 O(1)",
            "space": "O(h)",
            "notes": "每个节点恰好入栈一次、出栈一次，均摊每次 `next()` 为 O(1)。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Standard BST sequence",
                "input_text": "root = [7,3,15,None,None,9,20]",
                "expected_text": "[3, 7, True, 9, True, 15, True, 20, False]",
                "test_code": (
                    "it = BSTIterator(build_tree([7, 3, 15, None, None, 9, 20]))\n"
                    "out = [it.next(), it.next(), it.hasNext(), it.next(), it.hasNext(), it.next(), it.hasNext(), it.next(), it.hasNext()]\n"
                    "exp = [3, 7, True, 9, True, 15, True, 20, False]\n"
                    "actual_str = repr(out)\n"
                    "expected_str = repr(exp)\n"
                    "passed = (out == exp)\n"
                ),
            },
        ],
    },

    # ==================== WEEK 12 ====================
    {
        "id": "w12-unique-paths",
        "track": "studyplan",
        "week": 12,
        "order": 1,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "Unique Paths",
        "title_zh": "不同路径",
        "difficulty": "Medium",
        "source": "LeetCode #62 • Week 12 DP",
        "leetcode_url": "https://leetcode.com/problems/unique-paths/",
        "tags": ["DP", "Combinatorics"],
        "estimated_mins": 10,
        "description": (
            "一个机器人位于 `m × n` 网格左上角，每次只能向下或者向右移动一步，问总共有多少条不同的路径可以到达右下角？\n\n"
            "Return the number of possible unique paths from top-left to bottom-right of an `m x n` grid."
        ),
        "examples": [
            {"input": "m = 3, n = 7", "output": "28"},
            {"input": "m = 3, n = 2", "output": "3"},
        ],
        "hints": [
            "1D 滚动数组 DP：`dp = [1] * n`，每行从左到右更新 `dp[j] += dp[j - 1]`（或直接组合数 `math.comb(m + n - 2, m - 1)`）。",
        ],
        "starter_code": (
            "def unique_paths(m: int, n: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def unique_paths(m: int, n: int) -> int:\n"
            "    dp = [1] * n\n"
            "    for _ in range(1, m):\n"
            "        for j in range(1, n):\n"
            "            dp[j] += dp[j - 1]\n"
            "    return dp[-1]\n"
        ),
        "complexity": {
            "time": "O(m·n)（组合数 `math.comb` 可达 O(min(m, n))）",
            "space": "O(n)",
            "notes": "如果有障碍物（Unique Paths II），必须用 DP 而不能直接组合数。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "unique_paths", "args": [3, 7], "expected": 28},
            {"kind": "function", "fn_name": "unique_paths", "args": [3, 2], "expected": 3},
            {"kind": "function", "fn_name": "unique_paths", "args": [1, 1], "expected": 1},
        ],
    },
    {
        "id": "w12-decode-ways",
        "track": "studyplan",
        "week": 12,
        "order": 3,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "Decode Ways",
        "title_zh": "解码方法",
        "difficulty": "Medium",
        "source": "LeetCode #91 • Week 12 DP",
        "leetcode_url": "https://leetcode.com/problems/decode-ways/",
        "tags": ["DP", "String"],
        "estimated_mins": 16,
        "description": (
            "字母 `'A'`~`'Z'` 分别编码为 `'1'`~`'26'`。给你一个只含数字的非空字符串 `s`，请计算并返回解码方法的总数。\n\n"
            "Given a string `s` containing only digits, return the total number of ways to decode it."
        ),
        "examples": [
            {"input": 's = "12"', "output": "2", "explanation": '"AB" (1 2) 或 "L" (12)'},
            {"input": 's = "226"', "output": "3"},
            {"input": 's = "06"', "output": "0"},
        ],
        "hints": [
            "注意 `'0'` 的处理：`s[i-1] != '0'` 时可以单字符解码（累加 `dp[i-1]`）；`10 <= int(s[i-2:i]) <= 26` 时可以双字符解码（累加 `dp[i-2]`）。",
        ],
        "starter_code": (
            "def num_decodings(s: str) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def num_decodings(s: str) -> int:\n"
            "    if not s or s[0] == '0':\n"
            "        return 0\n"
            "    prev2, prev1 = 1, 1\n"
            "    for i in range(1, len(s)):\n"
            "        cur = 0\n"
            "        if s[i] != '0':\n"
            "            cur += prev1\n"
            "        two = int(s[i - 1:i + 1])\n"
            "        if 10 <= two <= 26:\n"
            "            cur += prev2\n"
            "        prev2, prev1 = prev1, cur\n"
            "    return prev1\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "带约束条件的 Climbing Stairs，重点考察 `'0'` 和 `'27'` 等非法边界。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "num_decodings", "args": ["12"], "expected": 2},
            {"kind": "function", "fn_name": "num_decodings", "args": ["226"], "expected": 3},
            {"kind": "function", "fn_name": "num_decodings", "args": ["06"], "expected": 0},
            {"kind": "function", "fn_name": "num_decodings", "args": ["10"], "expected": 1},
        ],
    },
    {
        "id": "w12-longest-inc-subseq",
        "track": "studyplan",
        "week": 12,
        "order": 4,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "Longest Increasing Subsequence",
        "title_zh": "最长递增子序列 (LIS · O(n log n))",
        "difficulty": "Medium",
        "source": "LeetCode #300 • Week 12 DP",
        "leetcode_url": "https://leetcode.com/problems/longest-increasing-subsequence/",
        "tags": ["Binary Search", "DP", "Patience Sorting"],
        "estimated_mins": 18,
        "description": (
            "给你一个整数数组 `nums`，找到其中最长 **严格递增** 子序列的长度。\n\n"
            "Return the length of the longest strictly increasing subsequence."
        ),
        "examples": [
            {"input": "nums = [10,9,2,5,3,7,101,18]", "output": "4", "explanation": "[2,3,7,101]"},
        ],
        "hints": [
            "基础 DP 为 O(n²)。",
            "进阶 O(n log n)：维护数组 `tails`，其中 `tails[k]` 表示长度为 `k + 1` 的递增子序列的最小末尾值，遍历每个数用 `bisect_left` 替换或追加！",
        ],
        "starter_code": (
            "import bisect\n\n"
            "def length_of_lis(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import bisect\n\n"
            "def length_of_lis(nums: list[int]) -> int:\n"
            "    tails = []\n"
            "    for x in nums:\n"
            "        idx = bisect.bisect_left(tails, x)\n"
            "        if idx == len(tails):\n"
            "            tails.append(x)\n"
            "        else:\n"
            "            tails[idx] = x\n"
            "    return len(tails)\n"
        ),
        "complexity": {
            "time": "O(n log n)",
            "space": "O(n)",
            "notes": "注意 `tails` 长度等于 LIS 长度，但 `tails` 本身并不一定是合法的 LIS（只有长度保证正确）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "length_of_lis", "args": [[10, 9, 2, 5, 3, 7, 101, 18]], "expected": 4},
            {"kind": "function", "fn_name": "length_of_lis", "args": [[0, 1, 0, 3, 2, 3]], "expected": 4},
            {"kind": "function", "fn_name": "length_of_lis", "args": [[7, 7, 7, 7, 7]], "expected": 1},
        ],
    },
    {
        "id": "w12-combination-sum-iv",
        "track": "studyplan",
        "week": 12,
        "order": 6,
        "is_bonus": False,
        "category": "Dynamic Programming",
        "title": "Combination Sum IV",
        "title_zh": "组合总和 Ⅳ (排列背包)",
        "difficulty": "Medium",
        "source": "LeetCode #377 • Week 12 DP",
        "leetcode_url": "https://leetcode.com/problems/combination-sum-iv/",
        "tags": ["DP", "Knapsack"],
        "estimated_mins": 14,
        "description": (
            "给你一个由 **不同** 整数组成的数组 `nums` 和一个目标整数 `target`。请找出并返回总和为 `target` 的元素组合的个数（顺序不同的序列视作不同的组合）。\n\n"
            "Return the number of possible combinations (ordered sequences) that add up to `target`."
        ),
        "examples": [
            {"input": "nums = [1,2,3], target = 4", "output": "7", "explanation": "(1,1,1,1), (1,1,2), (1,2,1), (1,3), (2,1,1), (2,2), (3,1)"},
        ],
        "hints": [
            "完全背包求排列数：**外层循环背包容量 `t` (1..target)，内层循环物品 `num`**！如果反过来外层物品内层容量，算的是不考虑顺序的组合数。",
        ],
        "starter_code": (
            "def combination_sum4(nums: list[int], target: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def combination_sum4(nums: list[int], target: int) -> int:\n"
            "    dp = [0] * (target + 1)\n"
            "    dp[0] = 1\n"
            "    for t in range(1, target + 1):\n"
            "        for x in nums:\n"
            "            if t >= x:\n"
            "                dp[t] += dp[t - x]\n"
            "    return dp[target]\n"
        ),
        "complexity": {
            "time": "O(target · len(nums))",
            "space": "O(target)",
            "notes": "Follow-up：若允许负数，必须限制序列最大长度，否则正负抵消会产生无限多种组合。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "combination_sum4", "args": [[1, 2, 3], 4], "expected": 7},
            {"kind": "function", "fn_name": "combination_sum4", "args": [[9], 3], "expected": 0},
        ],
    },
    {
        "id": "w12-max-area-of-island",
        "track": "studyplan",
        "week": 12,
        "order": 7,
        "is_bonus": True,
        "category": "Dynamic Programming",
        "title": "Max Area of Island",
        "title_zh": "岛屿的最大面积",
        "difficulty": "Medium",
        "source": "LeetCode #695 • Week 12 Bonus",
        "leetcode_url": "https://leetcode.com/problems/max-area-of-island/",
        "tags": ["Graph", "DFS", "Matrix", "Bonus"],
        "estimated_mins": 12,
        "description": (
            "给你一个大小为 `m × n` 的二进制矩阵 `grid`，`1` 代表陆地、`0` 代表水域。计算并返回 `grid` 中最大的岛屿面积（如果没有岛屿则返回 `0`）。\n\n"
            "Return the maximum area of an island in `grid`."
        ),
        "examples": [
            {"input": "grid = [[0,0,1,0],[0,1,1,0],[0,0,0,0],[1,1,0,0]]", "output": "3"},
        ],
        "hints": [
            "与 Number of Islands 相同模板，只是 DFS 返回当前连通块大小 `1 + up + down + left + right`。",
        ],
        "starter_code": (
            "def max_area_of_island(grid: list[list[int]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_area_of_island(grid: list[list[int]]) -> int:\n"
            "    m, n = len(grid), len(grid[0])\n"
            "    def dfs(r: int, c: int) -> int:\n"
            "        if r < 0 or r >= m or c < 0 or c >= n or grid[r][c] == 0:\n"
            "            return 0\n"
            "        grid[r][c] = 0\n"
            "        return 1 + dfs(r + 1, c) + dfs(r - 1, c) + dfs(r, c + 1) + dfs(r, c - 1)\n"
            "    best = 0\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            if grid[r][c] == 1:\n"
            "                best = max(best, dfs(r, c))\n"
            "    return best\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(m·n)",
            "notes": "注意把原矩阵 `1` 改成 `0` 沉岛标记已访问，若不允许修改原图可改用 `visited` 集合。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "max_area_of_island", "args": [[[0, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0], [1, 1, 0, 0]]], "expected": 3},
            {"kind": "function", "fn_name": "max_area_of_island", "args": [[[0, 0, 0, 0]]], "expected": 0},
        ],
    },

    # ==================== WEEK 13 (BONUS) - BINARY ====================
    {
        "id": "w13-sum-of-two-integers",
        "track": "studyplan",
        "week": 13,
        "order": 1,
        "is_bonus": False,
        "category": "Binary",
        "title": "Sum of Two Integers",
        "title_zh": "两整数之和 (位运算无加号)",
        "difficulty": "Medium",
        "source": "LeetCode #371 • Week 13 (Bonus) Binary",
        "leetcode_url": "https://leetcode.com/problems/sum-of-two-integers/",
        "tags": ["Bit Manipulation", "Math"],
        "estimated_mins": 15,
        "description": (
            "给你两个整数 `a` 和 `b`，不使用运算符 `+` 和 `-`，计算并返回两整数之和。\n"
            "Python 提示：Python 整数是无限精度且没有固定 32 位符号位溢出，需要用 `0xFFFFFFFF` 掩码模拟 32 位有符号整数！\n\n"
            "Calculate the sum of two integers `a` and `b` without using `+` or `-`."
        ),
        "examples": [
            {"input": "a = 1, b = 2", "output": "3"},
            {"input": "a = -2, b = 3", "output": "1"},
        ],
        "hints": [
            "`a ^ b` 得到无进位加法结果；`(a & b) << 1` 得到进位。",
            "在 Python 中每步对 `0xFFFFFFFF` 取 `&`，当进位变为 0 时，若结果 `> 0x7FFFFFFF` 说明是负数，返回 `~(a ^ 0xFFFFFFFF)`。",
        ],
        "starter_code": (
            "def get_sum(a: int, b: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def get_sum(a: int, b: int) -> int:\n"
            "    MASK = 0xFFFFFFFF\n"
            "    MAX_INT = 0x7FFFFFFF\n"
            "    while b != 0:\n"
            "        carry = ((a & b) << 1) & MASK\n"
            "        a = (a ^ b) & MASK\n"
            "        b = carry\n"
            "    return a if a <= MAX_INT else ~(a ^ MASK)\n"
        ),
        "complexity": {
            "time": "O(1)（最多 32 次位运算）",
            "space": "O(1)",
            "notes": "Python 做位运算负数题的必考坑：Python 没有 32-bit 溢出，必须手动 `MASK = 0xFFFFFFFF`。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "get_sum", "args": [1, 2], "expected": 3},
            {"kind": "function", "fn_name": "get_sum", "args": [-2, 3], "expected": 1},
            {"kind": "function", "fn_name": "get_sum", "args": [-5, -7], "expected": -12},
        ],
    },
    {
        "id": "w13-number-of-1-bits",
        "track": "studyplan",
        "week": 13,
        "order": 2,
        "is_bonus": False,
        "category": "Binary",
        "title": "Number of 1 Bits",
        "title_zh": "位 1 的个数 (Hamming Weight)",
        "difficulty": "Easy",
        "source": "LeetCode #191 • Week 13 (Bonus) Binary",
        "leetcode_url": "https://leetcode.com/problems/number-of-1-bits/",
        "tags": ["Bit Manipulation"],
        "estimated_mins": 8,
        "description": (
            "编写一个函数，输入是一个无符号整数（以二进制串形式表示的整数 `n`），返回其二进制表达式中数字位数为 `'1'` 的个数（汉明重量）。\n\n"
            "Return the number of `'1'` bits (Hamming weight) in an unsigned integer `n`."
        ),
        "examples": [
            {"input": "n = 11 (0b1011)", "output": "3"},
            {"input": "n = 128 (0b10000000)", "output": "1"},
        ],
        "hints": [
            "Brian Kernighan 技巧：`n &= (n - 1)` 每次都会精确消掉二进制表示中最低位的 `1`！",
        ],
        "starter_code": (
            "def hamming_weight(n: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def hamming_weight(n: int) -> int:\n"
            "    count = 0\n"
            "    while n:\n"
            "        n &= n - 1\n"
            "        count += 1\n"
            "    return count\n"
        ),
        "complexity": {
            "time": "O(k)（k 为 1 的个数，最坏 O(1)）",
            "space": "O(1)",
            "notes": "`n & (n - 1)` 也是 O(1) 判断 2 的幂 (`n > 0 and (n & (n - 1)) == 0`) 的核心技巧。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "hamming_weight", "args": [11], "expected": 3},
            {"kind": "function", "fn_name": "hamming_weight", "args": [128], "expected": 1},
            {"kind": "function", "fn_name": "hamming_weight", "args": [0], "expected": 0},
            {"kind": "function", "fn_name": "hamming_weight", "args": [0xFFFFFFFD], "expected": 31},
        ],
    },
    {
        "id": "w13-counting-bits",
        "track": "studyplan",
        "week": 13,
        "order": 3,
        "is_bonus": False,
        "category": "Binary",
        "title": "Counting Bits",
        "title_zh": "比特位计数 (O(n) 位运算 DP)",
        "difficulty": "Easy",
        "source": "LeetCode #338 • Week 13 (Bonus) Binary",
        "leetcode_url": "https://leetcode.com/problems/counting-bits/",
        "tags": ["Bit Manipulation", "DP"],
        "estimated_mins": 10,
        "description": (
            "给你一个整数 `n`，对于 `0 <= i <= n` 中的每个 `i`，计算其二进制表示中 `1` 的个数，返回一个长度为 `n + 1` 的数组 `ans`（要求 `O(n)` 时间）。\n\n"
            "For every `0 <= i <= n`, compute the number of `1`'s in the binary representation of `i` in O(n) time."
        ),
        "examples": [
            {"input": "n = 5", "output": "[0, 1, 1, 2, 1, 2]"},
        ],
        "hints": [
            "`dp[i] = dp[i >> 1] + (i & 1)`，或者 `dp[i] = dp[i & (i - 1)] + 1`。",
        ],
        "starter_code": (
            "def count_bits(n: int) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def count_bits(n: int) -> list[int]:\n"
            "    dp = [0] * (n + 1)\n"
            "    for i in range(1, n + 1):\n"
            "        dp[i] = dp[i >> 1] + (i & 1)\n"
            "    return dp\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)（不含返回数组）",
            "notes": "`i >> 1` 相当于去掉最低位，再加上最低位 `(i & 1)` 即可。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "count_bits", "args": [2], "expected": [0, 1, 1]},
            {"kind": "function", "fn_name": "count_bits", "args": [5], "expected": [0, 1, 1, 2, 1, 2]},
            {"kind": "function", "fn_name": "count_bits", "args": [0], "expected": [0]},
        ],
    },
    {
        "id": "w13-missing-number",
        "track": "studyplan",
        "week": 13,
        "order": 4,
        "is_bonus": False,
        "category": "Binary",
        "title": "Missing Number",
        "title_zh": "丢失的数字 (XOR 异或)",
        "difficulty": "Easy",
        "source": "LeetCode #268 • Week 13 (Bonus) Binary",
        "leetcode_url": "https://leetcode.com/problems/missing-number/",
        "tags": ["Bit Manipulation", "Math"],
        "estimated_mins": 8,
        "description": (
            "给定一个包含 `[0, n]` 中 `n` 个数的数组 `nums`，找出 `[0, n]` 这个范围内没有出现在数组中的那个数（要求 O(1) 额外空间、O(n) 时间）。\n\n"
            "Find the only number in the range `[0, n]` that is missing from `nums`."
        ),
        "examples": [
            {"input": "nums = [3, 0, 1]", "output": "2"},
            {"input": "nums = [9,6,4,2,3,5,7,0,1]", "output": "8"},
        ],
        "hints": [
            "利用异或 `x ^ x == 0` 的性质，将 `0..n` 与数组所有元素全部异或，剩下的就是缺失数字（或等差数列求和做差）。",
        ],
        "starter_code": (
            "def missing_number(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def missing_number(nums: list[int]) -> int:\n"
            "    ans = len(nums)\n"
            "    for i, x in enumerate(nums):\n"
            "        ans ^= i ^ x\n"
            "    return ans\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "相比求和做差，XOR 异或在 C++/Java 中完全不会发生整数溢出。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "missing_number", "args": [[3, 0, 1]], "expected": 2},
            {"kind": "function", "fn_name": "missing_number", "args": [[0, 1]], "expected": 2},
            {"kind": "function", "fn_name": "missing_number", "args": [[9, 6, 4, 2, 3, 5, 7, 0, 1]], "expected": 8},
        ],
    },
    {
        "id": "w13-reverse-bits",
        "track": "studyplan",
        "week": 13,
        "order": 5,
        "is_bonus": False,
        "category": "Binary",
        "title": "Reverse Bits",
        "title_zh": "颠倒二进制位 (32 位)",
        "difficulty": "Easy",
        "source": "LeetCode #190 • Week 13 (Bonus) Binary",
        "leetcode_url": "https://leetcode.com/problems/reverse-bits/",
        "tags": ["Bit Manipulation"],
        "estimated_mins": 10,
        "description": (
            "颠倒给定的 32 位无符号整数 `n` 的二进制位，返回颠倒后的 32 位无符号整数。\n\n"
            "Reverse bits of a given 32 bits unsigned integer `n`."
        ),
        "examples": [
            {"input": "n = 43261596 (00000010100101000001111010011100)", "output": "964176192 (00111001011110000010100101000000)"},
        ],
        "hints": [
            "循环 32 次：每次 `res = (res << 1) | (n & 1)`，再 `n >>= 1`。",
        ],
        "starter_code": (
            "def reverse_bits(n: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def reverse_bits(n: int) -> int:\n"
            "    res = 0\n"
            "    for _ in range(32):\n"
            "        res = (res << 1) | (n & 1)\n"
            "        n >>= 1\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(1)（固定 32 次）",
            "space": "O(1)",
            "notes": "Follow-up：如果该函数被高频调用，可按字节 (8-bit, 256 项) 查表或分治掩码交换（16→8→4→2→1 位）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "reverse_bits", "args": [43261596], "expected": 964176192},
            {"kind": "function", "fn_name": "reverse_bits", "args": [4294967293], "expected": 3221225471},
            {"kind": "function", "fn_name": "reverse_bits", "args": [0], "expected": 0},
        ],
    },
    {
        "id": "w13-developer-tester",
        "track": "studyplan",
        "week": 13,
        "order": 6,
        "is_bonus": True,
        "category": "Binary",
        "title": "Developer-Tester Integration",
        "title_zh": "开发与测试团队组合数 (Snowflake OA)",
        "difficulty": "Hard",
        "source": "Snowflake OA • Week 13 Bonus",
        "leetcode_url": "https://leetcode.com/discuss/interview-question/882739/Snowflake-or-Summer-2021-Internship-OA-or-Developer-Tester-Integration",
        "tags": ["DP", "Prefix Sum", "OA", "Bonus"],
        "estimated_mins": 25,
        "description": (
            "Snowflake 经典 OA 题：要组成一支长度为 `n` 的队列（每位成员是 Developer `D` 或 Tester `T`），要求：\n"
            "- 连续出现的 `D` **严格少于** `d` 个（即不能出现连续 `d` 个 `D`）；\n"
            "- 连续出现的 `T` **严格少于** `t` 个（即不能出现连续 `t` 个 `T`）。\n"
            "给定 `d`, `t` 和查询数组 `queries`（每个元素为队伍长度 `n`），返回每个查询对应的合法方案数（对 `10^9 + 7` 取模）。\n\n"
            "For each team size `n` in `queries`, return the number of valid `D`/`T` sequences modulo `10^9 + 7` where no `d` consecutive `D`s and no `t` consecutive `T`s appear."
        ),
        "examples": [
            {"input": "d = 2, t = 2, queries = [1, 2, 3]", "output": "[2, 2, 2]", "explanation": "不能连续2个D也不能连续2个T，只能DT交替，每长度只有2种"},
            {"input": "d = 2, t = 3, queries = [3]", "output": "[4]", "explanation": "长度为3共8种序列，排除含DD或TTT的(DDD/DDT/TDD/TTT)后剩4种：DTD, DTT, TDT, TTD"},
        ],
        "hints": [
            "设 `dp_d[i]` 为长度 `i` 且以 `D` 结尾的合法方案数，`dp_t[i]` 为长度 `i` 且以 `T` 结尾的合法方案数。",
            "容斥滑窗转移：以 `D` 结尾长度 `i` 的方案，等于所有长度 `i-1` 方案之和 `total[i-1]`，减去「末尾恰好连续 `d` 个 `D`」的非法部分 `dp_t[i - d]`（当 `i == d` 时减 `1`）！",
        ],
        "starter_code": (
            "def developer_tester_integration(d: int, t: int, queries: list[int]) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def developer_tester_integration(d: int, t: int, queries: list[int]) -> list[int]:\n"
            "    MOD = 10**9 + 7\n"
            "    max_n = max(queries) if queries else 0\n"
            "    dp_d = [0] * (max_n + 1)\n"
            "    dp_t = [0] * (max_n + 1)\n"
            "    total = [0] * (max_n + 1)\n"
            "    total[0] = 1\n"
            "    for i in range(1, max_n + 1):\n"
            "        if d > 1:\n"
            "            dp_d[i] = total[i - 1]\n"
            "            if i == d:\n"
            "                dp_d[i] = (dp_d[i] - 1) % MOD\n"
            "            elif i > d:\n"
            "                dp_d[i] = (dp_d[i] - dp_t[i - d]) % MOD\n"
            "        if t > 1:\n"
            "            dp_t[i] = total[i - 1]\n"
            "            if i == t:\n"
            "                dp_t[i] = (dp_t[i] - 1) % MOD\n"
            "            elif i > t:\n"
            "                dp_t[i] = (dp_t[i] - dp_d[i - t]) % MOD\n"
            "        total[i] = (dp_d[i] + dp_t[i]) % MOD\n"
            "    return [total[q] for q in queries]\n"
        ),
        "complexity": {
            "time": "O(max(queries))",
            "space": "O(max(queries))",
            "notes": "用 `dp_t[i - d]` 扣减恰好连续 `d` 个 `D` 的尾段，比维护二维长度状态快一个维度（等价于 LeetCode 1223 Roll Dice Simulation）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "developer_tester_integration", "args": [2, 2, [1, 2, 3, 4]], "expected": [2, 2, 2, 2]},
            {"kind": "function", "fn_name": "developer_tester_integration", "args": [2, 3, [1, 2, 3]], "expected": [2, 3, 4]},
            {"kind": "function", "fn_name": "developer_tester_integration", "args": [3, 3, [1, 2, 3, 4]], "expected": [2, 4, 6, 10]},
        ],
    },

    # ==================== WEEK 14 (BONUS) - RECURSION & BACKTRACKING ====================
    {
        "id": "w14-permutations",
        "track": "studyplan",
        "week": 14,
        "order": 1,
        "is_bonus": False,
        "category": "Recursion & Backtracking",
        "title": "Permutations",
        "title_zh": "全排列",
        "difficulty": "Medium",
        "source": "LeetCode #46 • Week 14 (Bonus) Backtracking",
        "leetcode_url": "https://leetcode.com/problems/permutations/",
        "tags": ["Backtracking"],
        "estimated_mins": 12,
        "description": (
            "给定一个不含重复数字的数组 `nums`，返回其 **所有可能的全排列**（可以按任意顺序返回）。\n\n"
            "Given an array `nums` of distinct integers, return all the possible permutations."
        ),
        "examples": [
            {"input": "nums = [1, 2, 3]", "output": "[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]"},
        ],
        "hints": [
            "回溯模板：用 `used` 布尔数组或 `in path` 跳过已选元素，当 `len(path) == len(nums)` 时记录 `path[:]`。",
        ],
        "starter_code": (
            "def permute(nums: list[int]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def permute(nums: list[int]) -> list[list[int]]:\n"
            "    res = []\n"
            "    used = [False] * len(nums)\n"
            "    path = []\n"
            "    def dfs() -> None:\n"
            "        if len(path) == len(nums):\n"
            "            res.append(path[:])\n"
            "            return\n"
            "        for i, x in enumerate(nums):\n"
            "            if used[i]:\n"
            "                continue\n"
            "            used[i] = True\n"
            "            path.append(x)\n"
            "            dfs()\n"
            "            path.pop()\n"
            "            used[i] = False\n"
            "    dfs()\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n · n!)",
            "space": "O(n)",
            "notes": "排列问题每次从 0 枚举（借助 `used`），组合/子集问题从 `start` 往后枚举。",
        },
        "test_cases": [
            {
                "kind": "unordered_outer_list",
                "fn_name": "permute",
                "args": [[1, 2, 3]],
                "expected": [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]],
            },
            {
                "kind": "unordered_outer_list",
                "fn_name": "permute",
                "args": [[0, 1]],
                "expected": [[0, 1], [1, 0]],
            },
        ],
    },
    {
        "id": "w14-letter-combinations",
        "track": "studyplan",
        "week": 14,
        "order": 2,
        "is_bonus": False,
        "category": "Recursion & Backtracking",
        "title": "Letter Combinations of a Phone Number",
        "title_zh": "电话号码的字母组合",
        "difficulty": "Medium",
        "source": "LeetCode #17 • Week 14 (Bonus) Backtracking",
        "leetcode_url": "https://leetcode.com/problems/letter-combinations-of-a-phone-number/",
        "tags": ["Backtracking", "String"],
        "estimated_mins": 12,
        "description": (
            "给定一个仅包含数字 `2-9` 的字符串 `digits`，返回所有它能表示的字母组合（手机九宫格键盘映射）。\n\n"
            "Return all possible letter combinations that the digit string `digits` could represent."
        ),
        "examples": [
            {"input": 'digits = "23"', "output": '["ad","ae","af","bd","be","bf","cd","ce","cf"]'},
            {"input": 'digits = ""', "output": "[]"},
        ],
        "hints": [
            "注意 `digits == \"\"` 时应返回 `[]` 而不是 `[\"\"]`！映射表 `2:abc, 3:def, ...`，按索引 `idx` 逐位 DFS。",
        ],
        "starter_code": (
            "def letter_combinations(digits: str) -> list[str]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def letter_combinations(digits: str) -> list[str]:\n"
            "    if not digits:\n"
            "        return []\n"
            "    phone = {\n"
            "        '2': 'abc', '3': 'def', '4': 'ghi', '5': 'jkl',\n"
            "        '6': 'mno', '7': 'pqrs', '8': 'tuv', '9': 'wxyz',\n"
            "    }\n"
            "    res = []\n"
            "    path = []\n"
            "    def dfs(idx: int) -> None:\n"
            "        if idx == len(digits):\n"
            "            res.append(''.join(path))\n"
            "            return\n"
            "        for ch in phone[digits[idx]]:\n"
            "            path.append(ch)\n"
            "            dfs(idx + 1)\n"
            "            path.pop()\n"
            "    dfs(0)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(4^n · n)",
            "space": "O(n)",
            "notes": "经典多叉树笛卡尔积回溯问题。",
        },
        "test_cases": [
            {"kind": "unordered_list", "fn_name": "letter_combinations", "args": ["23"], "expected": ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]},
            {"kind": "unordered_list", "fn_name": "letter_combinations", "args": [""], "expected": []},
            {"kind": "unordered_list", "fn_name": "letter_combinations", "args": ["2"], "expected": ["a", "b", "c"]},
        ],
    },
    {
        "id": "w14-sudoku-solver",
        "track": "studyplan",
        "week": 14,
        "order": 3,
        "is_bonus": False,
        "category": "Recursion & Backtracking",
        "title": "Sudoku Solver",
        "title_zh": "解数独 (回溯 + 集合约束)",
        "difficulty": "Hard",
        "source": "LeetCode #37 • Week 14 (Bonus) Backtracking",
        "leetcode_url": "https://leetcode.com/problems/sudoku-solver/",
        "tags": ["Backtracking", "Matrix", "Hash Set"],
        "estimated_mins": 25,
        "description": (
            "编写一个程序，通过填充空格来解决 `9 × 9` 数独问题。空白格用 `'.'` 表示，**原地修改** `board` 使其成为唯一有效解。\n\n"
            "Write a program to solve a Sudoku puzzle by filling the empty cells in-place."
        ),
        "examples": [
            {"input": "9x9 board with '.' placeholders", "output": "Solved 9x9 board"},
        ],
        "hints": [
            "预处理所有空格位置列表 `empties`，并维护 `rows[r]`, `cols[c]`, `boxes[(r//3)*3 + c//3]` 三个集合数组，做到 O(1) 判断合法候选数字！",
            "进阶剪枝：每次挑选候选数最少的空格（MRV 启发式）能把搜索提速 10 倍以上。",
        ],
        "starter_code": (
            "def solve_sudoku(board: list[list[str]]) -> None:\n"
            "    # Modify board in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def solve_sudoku(board: list[list[str]]) -> None:\n"
            "    rows = [set() for _ in range(9)]\n"
            "    cols = [set() for _ in range(9)]\n"
            "    boxes = [set() for _ in range(9)]\n"
            "    empties = []\n"
            "    for r in range(9):\n"
            "        for c in range(9):\n"
            "            v = board[r][c]\n"
            "            if v == '.':\n"
            "                empties.append((r, c))\n"
            "            else:\n"
            "                rows[r].add(v)\n"
            "                cols[c].add(v)\n"
            "                boxes[(r // 3) * 3 + c // 3].add(v)\n"
            "    digits = '123456789'\n"
            "    def dfs(idx: int) -> bool:\n"
            "        if idx == len(empties):\n"
            "            return True\n"
            "        r, c = empties[idx]\n"
            "        b = (r // 3) * 3 + c // 3\n"
            "        for ch in digits:\n"
            "            if ch not in rows[r] and ch not in cols[c] and ch not in boxes[b]:\n"
            "                board[r][c] = ch\n"
            "                rows[r].add(ch); cols[c].add(ch); boxes[b].add(ch)\n"
            "                if dfs(idx + 1):\n"
            "                    return True\n"
            "                rows[r].remove(ch); cols[c].remove(ch); boxes[b].remove(ch)\n"
            "                board[r][c] = '.'\n"
            "        return False\n"
            "    dfs(0)\n"
        ),
        "complexity": {
            "time": "O(9^m)（m 为空格数，受行/列/宫剪枝实际极快）",
            "space": "O(1)（固定 9×9）",
            "notes": "用 `rows/cols/boxes` 三个集合查重取代每次扫描整行整列，是代码清晰又高效的关键。",
        },
        "test_cases": [
            {
                "kind": "in_place_list",
                "fn_name": "solve_sudoku",
                "args": [[
                    ["5", "3", ".", ".", "7", ".", ".", ".", "."],
                    ["6", ".", ".", "1", "9", "5", ".", ".", "."],
                    [".", "9", "8", ".", ".", ".", ".", "6", "."],
                    ["8", ".", ".", ".", "6", ".", ".", ".", "3"],
                    ["4", ".", ".", "8", ".", "3", ".", ".", "1"],
                    ["7", ".", ".", ".", "2", ".", ".", ".", "6"],
                    [".", "6", ".", ".", ".", ".", "2", "8", "."],
                    [".", ".", ".", "4", "1", "9", ".", ".", "5"],
                    [".", ".", ".", ".", "8", ".", ".", "7", "9"],
                ]],
                "expected": [
                    ["5", "3", "4", "6", "7", "8", "9", "1", "2"],
                    ["6", "7", "2", "1", "9", "5", "3", "4", "8"],
                    ["1", "9", "8", "3", "4", "2", "5", "6", "7"],
                    ["8", "5", "9", "7", "6", "1", "4", "2", "3"],
                    ["4", "2", "6", "8", "5", "3", "7", "9", "1"],
                    ["7", "1", "3", "9", "2", "4", "8", "5", "6"],
                    ["9", "6", "1", "5", "3", "7", "2", "8", "4"],
                    ["2", "8", "7", "4", "1", "9", "6", "3", "5"],
                    ["3", "4", "5", "2", "8", "6", "1", "7", "9"],
                ],
            },
        ],
    },
    {
        "id": "w14-generate-parentheses",
        "track": "studyplan",
        "week": 14,
        "order": 5,
        "is_bonus": False,
        "category": "Recursion & Backtracking",
        "title": "Generate Parentheses",
        "title_zh": "括号生成",
        "difficulty": "Medium",
        "source": "LeetCode #22 • Week 14 (Bonus) Backtracking",
        "leetcode_url": "https://leetcode.com/problems/generate-parentheses/",
        "tags": ["Backtracking", "String"],
        "estimated_mins": 12,
        "description": (
            "数字 `n` 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且 **有效的** 括号组合。\n\n"
            "Given `n` pairs of parentheses, generate all combinations of well-formed parentheses."
        ),
        "examples": [
            {"input": "n = 3", "output": '["((()))","(()())","(())()","()(())","()()()"]'},
        ],
        "hints": [
            "维护已使用的左括号数 `open_cnt` 和右括号数 `close_cnt`：只要 `open_cnt < n` 就能加 `'('`；只要 `close_cnt < open_cnt` 就能加 `')'`。",
        ],
        "starter_code": (
            "def generate_parenthesis(n: int) -> list[str]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def generate_parenthesis(n: int) -> list[str]:\n"
            "    res = []\n"
            "    path = []\n"
            "    def dfs(op: int, cl: int) -> None:\n"
            "        if len(path) == 2 * n:\n"
            "            res.append(''.join(path))\n"
            "            return\n"
            "        if op < n:\n"
            "            path.append('(')\n"
            "            dfs(op + 1, cl)\n"
            "            path.pop()\n"
            "        if cl < op:\n"
            "            path.append(')')\n"
            "            dfs(op, cl + 1)\n"
            "            path.pop()\n"
            "    dfs(0, 0)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(4^n / √n)（第 n 个卡特兰数）",
            "space": "O(n)",
            "notes": "通过 `cl < op` 剪枝保证生成的每一步前缀都合法，无需最后再验证括号匹配。",
        },
        "test_cases": [
            {"kind": "unordered_list", "fn_name": "generate_parenthesis", "args": [3], "expected": ["((()))", "(()())", "(())()", "()(())", "()()()"]},
            {"kind": "unordered_list", "fn_name": "generate_parenthesis", "args": [1], "expected": ["()"]},
        ],
    },
    {
        "id": "w14-palindrome-partitioning",
        "track": "studyplan",
        "week": 14,
        "order": 6,
        "is_bonus": False,
        "category": "Recursion & Backtracking",
        "title": "Palindrome Partitioning",
        "title_zh": "分割回文串",
        "difficulty": "Medium",
        "source": "LeetCode #131 • Week 14 (Bonus) Backtracking",
        "leetcode_url": "https://leetcode.com/problems/palindrome-partitioning/",
        "tags": ["Backtracking", "String", "DP"],
        "estimated_mins": 16,
        "description": (
            "给你一个字符串 `s`，请你将 `s` 分割成一些子串，使每个子串都是 **回文串**。返回 `s` 所有可能的分割方案。\n\n"
            "Partition `s` such that every substring of the partition is a palindrome. Return all possible palindrome partitioning of `s`."
        ),
        "examples": [
            {"input": 's = "aab"', "output": '[["a","a","b"],["aa","b"]]'},
        ],
        "hints": [
            "从 `start` 枚举切分终点 `end`，若 `s[start:end+1]` 是回文串就加入路径并递归 `dfs(end + 1)`。",
        ],
        "starter_code": (
            "def partition(s: str) -> list[list[str]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def partition(s: str) -> list[list[str]]:\n"
            "    res = []\n"
            "    path = []\n"
            "    def dfs(start: int) -> None:\n"
            "        if start == len(s):\n"
            "            res.append(path[:])\n"
            "            return\n"
            "        for end in range(start, len(s)):\n"
            "            sub = s[start:end + 1]\n"
            "            if sub == sub[::-1]:\n"
            "                path.append(sub)\n"
            "                dfs(end + 1)\n"
            "                path.pop()\n"
            "    dfs(0)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n · 2^n)",
            "space": "O(n)",
            "notes": "可预计算 `is_pal[i][j]` DP 表将回文判断降到 O(1)。",
        },
        "test_cases": [
            {"kind": "unordered_outer_list", "fn_name": "partition", "args": ["aab"], "expected": [["a", "a", "b"], ["aa", "b"]]},
            {"kind": "unordered_outer_list", "fn_name": "partition", "args": ["a"], "expected": [["a"]]},
        ],
    },
    {
        "id": "w14-flatten-nested-iterator",
        "track": "studyplan",
        "week": 14,
        "order": 7,
        "is_bonus": True,
        "category": "Recursion & Backtracking",
        "title": "Flatten Nested List Iterator",
        "title_zh": "扁平化嵌套列表迭代器",
        "difficulty": "Medium",
        "source": "LeetCode #341 • Week 14 Bonus",
        "leetcode_url": "https://leetcode.com/problems/flatten-nested-list-iterator/",
        "tags": ["Stack", "Design", "Iterator", "Bonus"],
        "estimated_mins": 16,
        "description": (
            "给你一个嵌套的整数列表 `nestedList`（元素类型为 `NestedInteger`，提供 `isInteger()`, `getInteger()`, `getList()`）。请实现迭代器 `NestedIterator` 按顺序返回其中所有整数。\n\n"
            "Implement `NestedIterator` to flatten a nested list of `NestedInteger` objects lazily (using a stack) or eagerly."
        ),
        "examples": [
            {"input": "nestedList = [[1,1],2,[1,1]]", "output": "[1,1,2,1,1]"},
            {"input": "nestedList = [1,[4,[6]]]", "output": "[1,4,6]"},
        ],
        "hints": [
            "面试加分惰性栈写法：构造函数倒序压栈，在 `hasNext()` 中循环展开栈顶直到栈顶是单个整数为止（注意跳过空列表 `[[]]`！）。",
        ],
        "starter_code": (
            "# Available methods on NestedInteger: .isInteger(), .getInteger(), .getList()\n"
            "class NestedIterator:\n"
            "    def __init__(self, nestedList: list):\n"
            "        pass\n\n"
            "    def next(self) -> int:\n"
            "        pass\n\n"
            "    def hasNext(self) -> bool:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class NestedIterator:\n"
            "    def __init__(self, nestedList: list):\n"
            "        self.stack = list(reversed(nestedList))\n\n"
            "    def next(self) -> int:\n"
            "        return self.stack.pop().getInteger()\n\n"
            "    def hasNext(self) -> bool:\n"
            "        while self.stack:\n"
            "            top = self.stack[-1]\n"
            "            if top.isInteger():\n"
            "                return True\n"
            "            self.stack.pop()\n"
            "            self.stack.extend(reversed(top.getList()))\n"
            "        return False\n"
        ),
        "complexity": {
            "time": "均摊 O(1)",
            "space": "O(嵌套深度 + 列表元素数)",
            "notes": "用 `hasNext()` 负责把栈顶展开成整数，保证了空嵌套列表 `[[]]` 也能正确返回 `False`。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Nested [[1,1],2,[1,1]] & empty [[]]",
                "input_text": "[[1,1], 2, [1,1], [[]]]",
                "expected_text": "[1, 1, 2, 1, 1]",
                "test_code": (
                    "nl = [NestedInteger([1, 1]), NestedInteger(2), NestedInteger([1, 1]), NestedInteger([[]])]\n"
                    "it = NestedIterator(nl)\n"
                    "out = []\n"
                    "while it.hasNext():\n"
                    "    out.append(it.next())\n"
                    "actual_str = repr(out)\n"
                    "expected_str = '[1, 1, 2, 1, 1]'\n"
                    "passed = (out == [1, 1, 2, 1, 1])\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Deeply nested [1,[4,[6]]]",
                "input_text": "[1, [4, [6]]]",
                "expected_text": "[1, 4, 6]",
                "test_code": (
                    "nl = [NestedInteger(1), NestedInteger([4, [6]])]\n"
                    "it = NestedIterator(nl)\n"
                    "out = []\n"
                    "while it.hasNext():\n"
                    "    out.append(it.next())\n"
                    "actual_str = repr(out)\n"
                    "expected_str = '[1, 4, 6]'\n"
                    "passed = (out == [1, 4, 6])\n"
                ),
            },
        ],
    },

    # ==================== WEEK 15 (BONUS) - BINARY SEARCH ====================
    {
        "id": "w15-first-bad-version",
        "track": "studyplan",
        "week": 15,
        "order": 1,
        "is_bonus": False,
        "category": "Binary Search",
        "title": "First Bad Version",
        "title_zh": "第一个错误的版本",
        "difficulty": "Easy",
        "source": "LeetCode #278 • Week 15 (Bonus) Binary Search",
        "leetcode_url": "https://leetcode.com/problems/first-bad-version/",
        "tags": ["Binary Search"],
        "estimated_mins": 8,
        "description": (
            "你有 `n` 个版本 `[1, 2, ..., n]`，其中某个版本出错后导致后续所有版本都出错。给定判断接口 `is_bad_version(version) -> bool`，找出 **第一个错误的版本**。\n\n"
            "Given `n` and `is_bad_version`, find the first bad version in O(log n) calls."
        ),
        "examples": [
            {"input": "n = 5, bad = 4", "output": "4"},
        ],
        "hints": [
            "套用 Ultimate Binary Search Template：在 `[1, n]` 上找满足 `is_bad_version(mid) == True` 的最小 `mid` (`r = mid` vs `l = mid + 1`)。",
        ],
        "starter_code": (
            "from typing import Callable\n\n"
            "def first_bad_version(n: int, is_bad_version: Callable[[int], bool]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from typing import Callable\n\n"
            "def first_bad_version(n: int, is_bad_version: Callable[[int], bool]) -> int:\n"
            "    l, r = 1, n\n"
            "    while l < r:\n"
            "        mid = l + (r - l) // 2\n"
            "        if is_bad_version(mid):\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l\n"
        ),
        "complexity": {
            "time": "O(log n)",
            "space": "O(1)",
            "notes": "求满足单调条件的 **最小可行解** 标准模板。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "n=5, bad=4",
                "input_text": "n = 5, bad = 4",
                "expected_text": "4",
                "test_code": (
                    "calls = 0\n"
                    "def api(v):\n"
                    "    nonlocal_calls = globals()\n"
                    "    return v >= 4\n"
                    "out = first_bad_version(5, api)\n"
                    "actual_str = repr(out)\n"
                    "expected_str = '4'\n"
                    "passed = (out == 4)\n"
                ),
            },
            {
                "kind": "custom",
                "name": "n=100000, bad=73421 (check O(log n))",
                "input_text": "n = 100000, bad = 73421",
                "expected_text": "73421",
                "test_code": (
                    "cnt = [0]\n"
                    "def api(v):\n"
                    "    cnt[0] += 1\n"
                    "    return v >= 73421\n"
                    "out = first_bad_version(100000, api)\n"
                    "actual_str = f'{out} (calls={cnt[0]})'\n"
                    "expected_str = '73421 (calls <= 25)'\n"
                    "passed = (out == 73421 and cnt[0] <= 25)\n"
                ),
            },
        ],
    },
    {
        "id": "w15-sqrtx",
        "track": "studyplan",
        "week": 15,
        "order": 2,
        "is_bonus": False,
        "category": "Binary Search",
        "title": "Sqrt(x)",
        "title_zh": "x 的平方根 (向下取整)",
        "difficulty": "Easy",
        "source": "LeetCode #69 • Week 15 (Bonus) Binary Search",
        "leetcode_url": "https://leetcode.com/problems/sqrtx/",
        "tags": ["Binary Search", "Math"],
        "estimated_mins": 10,
        "description": (
            "给你一个非负整数 `x`，计算并返回 `x` 的 **算术平方根**（只保留整数部分，禁止使用内置指数函数或 `** 0.5`）。\n\n"
            "Compute and return the integer square root of `x` without using built-in exponent functions."
        ),
        "examples": [
            {"input": "x = 8", "output": "2"},
            {"input": "x = 4", "output": "2"},
        ],
        "hints": [
            "利用 Ultimate Binary Search Template 找满足 `mid * mid > x` 的最小 `mid`，然后返回 `mid - 1`（搜索区间 `[0, x + 1]`）！",
        ],
        "starter_code": (
            "def my_sqrt(x: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def my_sqrt(x: int) -> int:\n"
            "    l, r = 0, x + 1\n"
            "    while l < r:\n"
            "        mid = l + (r - l) // 2\n"
            "        if mid * mid > x:\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l - 1\n"
        ),
        "complexity": {
            "time": "O(log x)",
            "space": "O(1)",
            "notes": "找第一个 `mid² > x` 再减 1，天然覆盖 `x = 0` 和 `x = 1` 所有边界。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "my_sqrt", "args": [4], "expected": 2},
            {"kind": "function", "fn_name": "my_sqrt", "args": [8], "expected": 2},
            {"kind": "function", "fn_name": "my_sqrt", "args": [0], "expected": 0},
            {"kind": "function", "fn_name": "my_sqrt", "args": [1], "expected": 1},
            {"kind": "function", "fn_name": "my_sqrt", "args": [2147395599], "expected": 46339},
        ],
    },
    {
        "id": "w15-search-insert-position",
        "track": "studyplan",
        "week": 15,
        "order": 3,
        "is_bonus": False,
        "category": "Binary Search",
        "title": "Search Insert Position",
        "title_zh": "搜索插入位置",
        "difficulty": "Easy",
        "source": "LeetCode #35 • Week 15 (Bonus) Binary Search",
        "leetcode_url": "https://leetcode.com/problems/search-insert-position/",
        "tags": ["Binary Search"],
        "estimated_mins": 8,
        "description": (
            "给定一个排序数组 `nums` 和一个目标值 `target`，在数组中找到目标值并返回其索引；如果目标值不存在，返回它将会被按顺序插入的位置。要求 `O(log n)`。\n\n"
            "Given a sorted array and a `target` value, return the index if found, else the index where it would be inserted."
        ),
        "examples": [
            {"input": "nums = [1,3,5,6], target = 5", "output": "2"},
            {"input": "nums = [1,3,5,6], target = 2", "output": "1"},
            {"input": "nums = [1,3,5,6], target = 7", "output": "4"},
        ],
        "hints": [
            "找第一个 `nums[mid] >= target` 的下标，右边界设为 `len(nums)`！",
        ],
        "starter_code": (
            "def search_insert(nums: list[int], target: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def search_insert(nums: list[int], target: int) -> int:\n"
            "    l, r = 0, len(nums)\n"
            "    while l < r:\n"
            "        mid = l + (r - l) // 2\n"
            "        if nums[mid] >= target:\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l\n"
        ),
        "complexity": {
            "time": "O(log n)",
            "space": "O(1)",
            "notes": "这就是 Python 标准库 `bisect.bisect_left(nums, target)` 的底层实现！",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "search_insert", "args": [[1, 3, 5, 6], 5], "expected": 2},
            {"kind": "function", "fn_name": "search_insert", "args": [[1, 3, 5, 6], 2], "expected": 1},
            {"kind": "function", "fn_name": "search_insert", "args": [[1, 3, 5, 6], 7], "expected": 4},
            {"kind": "function", "fn_name": "search_insert", "args": [[1, 3, 5, 6], 0], "expected": 0},
        ],
    },
    {
        "id": "w15-ship-packages",
        "track": "studyplan",
        "week": 15,
        "order": 4,
        "is_bonus": False,
        "category": "Binary Search",
        "title": "Capacity To Ship Packages Within D Days",
        "title_zh": "在 D 天内送达包裹的能力 (二分答案)",
        "difficulty": "Medium",
        "source": "LeetCode #1011 • Week 15 (Bonus) Binary Search",
        "leetcode_url": "https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/",
        "tags": ["Binary Search", "Greedy"],
        "estimated_mins": 16,
        "description": (
            "传送带上的包裹必须按顺序在 `days` 天内运走，第 `i` 个包裹重量为 `weights[i]`。求船的 **最低运载能力**，使得能在 `days` 天内运完所有包裹。\n\n"
            "Return the least weight capacity of the ship that will result in all packages being shipped within `days` days."
        ),
        "examples": [
            {"input": "weights = [1,2,3,4,5,6,7,8,9,10], days = 5", "output": "15"},
            {"input": "weights = [3,2,2,4,1,4], days = 3", "output": "6"},
        ],
        "hints": [
            "答案范围是 `[max(weights), sum(weights)]`，二分运载能力 `cap` 并用贪心模拟验证所需天数 `<= days`。",
        ],
        "starter_code": (
            "def ship_within_days(weights: list[int], days: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def ship_within_days(weights: list[int], days: int) -> int:\n"
            "    def feasible(cap: int) -> bool:\n"
            "        needed = 1\n"
            "        cur = 0\n"
            "        for w in weights:\n"
            "            if cur + w > cap:\n"
            "                needed += 1\n"
            "                cur = 0\n"
            "            cur += w\n"
            "        return needed <= days\n"
            "    l, r = max(weights), sum(weights)\n"
            "    while l < r:\n"
            "        mid = l + (r - l) // 2\n"
            "        if feasible(mid):\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l\n"
        ),
        "complexity": {
            "time": "O(n · log(sum(weights)))",
            "space": "O(1)",
            "notes": "与 Koko Eating Bananas、Split Array Largest Sum 属于同一套 Binary Search on Answer 模板。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "ship_within_days", "args": [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5], "expected": 15},
            {"kind": "function", "fn_name": "ship_within_days", "args": [[3, 2, 2, 4, 1, 4], 3], "expected": 6},
            {"kind": "function", "fn_name": "ship_within_days", "args": [[1, 2, 3, 1, 1], 4], "expected": 3},
        ],
    },
    {
        "id": "w15-split-array-largest-sum",
        "track": "studyplan",
        "week": 15,
        "order": 5,
        "is_bonus": False,
        "category": "Binary Search",
        "title": "Split Array Largest Sum",
        "title_zh": "分割数组的最大值 (二分答案)",
        "difficulty": "Hard",
        "source": "LeetCode #410 • Week 15 (Bonus) Binary Search",
        "leetcode_url": "https://leetcode.com/problems/split-array-largest-sum/",
        "tags": ["Binary Search", "Greedy"],
        "estimated_mins": 18,
        "description": (
            "给定一个非负整数数组 `nums` 和一个整数 `k`，你需要将这个数组分成 `k` 个非空的连续子数组，使这 `k` 个子数组各自和的最大值 **最小**。返回该最小化的最大子数组和。\n\n"
            "Split `nums` into `k` non-empty contiguous subarrays such that the largest sum among these subarrays is minimized."
        ),
        "examples": [
            {"input": "nums = [7,2,5,10,8], k = 2", "output": "18", "explanation": "[7,2,5] 和 [10,8]，最大和为 18"},
        ],
        "hints": [
            "跟「在 D 天内送达包裹」完全同构！将每段子数组和上限 `limit` 在 `[max(nums), sum(nums)]` 上二分，贪心切分看段数是否 `<= k`。",
        ],
        "starter_code": (
            "def split_array(nums: list[int], k: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def split_array(nums: list[int], k: int) -> int:\n"
            "    def can_split(limit: int) -> bool:\n"
            "        parts = 1\n"
            "        cur = 0\n"
            "        for x in nums:\n"
            "            if cur + x > limit:\n"
            "                parts += 1\n"
            "                cur = 0\n"
            "            cur += x\n"
            "        return parts <= k\n"
            "    l, r = max(nums), sum(nums)\n"
            "    while l < r:\n"
            "        mid = l + (r - l) // 2\n"
            "        if can_split(mid):\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l\n"
        ),
        "complexity": {
            "time": "O(n · log(sum(nums)))",
            "space": "O(1)",
            "notes": "直接复用 LC 1011 模板秒杀的 Hard 题！",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "split_array", "args": [[7, 2, 5, 10, 8], 2], "expected": 18},
            {"kind": "function", "fn_name": "split_array", "args": [[1, 2, 3, 4, 5], 2], "expected": 9},
            {"kind": "function", "fn_name": "split_array", "args": [[1, 4, 4], 3], "expected": 4},
        ],
    },
    {
        "id": "w15-range-sum-query",
        "track": "studyplan",
        "week": 15,
        "order": 7,
        "is_bonus": True,
        "category": "Binary Search",
        "title": "Range Sum Query - Immutable",
        "title_zh": "区域和检索 - 数组不可变 (1D 前缀和)",
        "difficulty": "Easy",
        "source": "LeetCode #303 • Week 15 Bonus",
        "leetcode_url": "https://leetcode.com/problems/range-sum-query-immutable/",
        "tags": ["Prefix Sum", "Design", "Bonus"],
        "estimated_mins": 8,
        "description": (
            "给定整数数组 `nums`，实现 `NumArray` 类支持多次调用 `sumRange(left, right)`，返回闭区间 `[left, right]` 的元素之和（O(1) 查询）。\n\n"
            "Implement `NumArray` supporting O(1) `sumRange(left, right)` queries using prefix sums."
        ),
        "examples": [
            {"input": "nums = [-2,0,3,-5,2,-1], sumRange(0,2), sumRange(2,5), sumRange(0,5)", "output": "[1, -1, -3]"},
        ],
        "hints": [
            "构造长度 `n + 1` 的前缀和数组 `prefix`，`sumRange(l, r) = prefix[r + 1] - prefix[l]`。",
        ],
        "starter_code": (
            "class NumArray:\n"
            "    def __init__(self, nums: list[int]):\n"
            "        pass\n\n"
            "    def sumRange(self, left: int, right: int) -> int:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class NumArray:\n"
            "    def __init__(self, nums: list[int]):\n"
            "        self.prefix = [0]\n"
            "        for x in nums:\n"
            "            self.prefix.append(self.prefix[-1] + x)\n\n"
            "    def sumRange(self, left: int, right: int) -> int:\n"
            "        return self.prefix[right + 1] - self.prefix[left]\n"
        ),
        "complexity": {
            "time": "初始化 O(n)，查询 O(1)",
            "space": "O(n)",
            "notes": "前缀和加前置 0 哨兵可消除 `left == 0` 的判断。",
        },
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "NumArray",
                "ops": ["NumArray", "sumRange", "sumRange", "sumRange"],
                "args": [[[-2, 0, 3, -5, 2, -1]], [0, 2], [2, 5], [0, 5]],
                "expected": [None, 1, -1, -3],
            },
        ],
    },
    {
        "id": "w15-range-sum-query-2d",
        "track": "studyplan",
        "week": 15,
        "order": 8,
        "is_bonus": True,
        "category": "Binary Search",
        "title": "Range Sum Query 2D - Immutable",
        "title_zh": "二维区域和检索 - 矩阵不可变 (2D 前缀和)",
        "difficulty": "Medium",
        "source": "LeetCode #304 • Week 15 Bonus",
        "leetcode_url": "https://leetcode.com/problems/range-sum-query-2d-immutable/",
        "tags": ["Prefix Sum", "Matrix", "Design", "Bonus"],
        "estimated_mins": 14,
        "description": (
            "给定二维矩阵 `matrix`，实现 `NumMatrix` 类支持 O(1) 时间复杂度查询子矩形 `(row1, col1)` 到 `(row2, col2)` 的元素之和 `sumRegion(row1, col1, row2, col2)`。\n\n"
            "Implement `NumMatrix` supporting O(1) 2D `sumRegion` queries."
        ),
        "examples": [
            {"input": "sumRegion(2,1,4,3), sumRegion(1,1,2,2), sumRegion(1,2,2,4)", "output": "[8, 11, 12]"},
        ],
        "hints": [
            "构造 `(m + 1) × (n + 1)` 的二维前缀和 `pref`：容斥公式 `pref[r2+1][c2+1] - pref[r1][c2+1] - pref[r2+1][c1] + pref[r1][c1]`。",
        ],
        "starter_code": (
            "class NumMatrix:\n"
            "    def __init__(self, matrix: list[list[int]]):\n"
            "        pass\n\n"
            "    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class NumMatrix:\n"
            "    def __init__(self, matrix: list[list[int]]):\n"
            "        m, n = len(matrix), len(matrix[0]) if matrix else 0\n"
            "        self.pref = [[0] * (n + 1) for _ in range(m + 1)]\n"
            "        for r in range(m):\n"
            "            for c in range(n):\n"
            "                self.pref[r + 1][c + 1] = (\n"
            "                    matrix[r][c]\n"
            "                    + self.pref[r][c + 1]\n"
            "                    + self.pref[r + 1][c]\n"
            "                    - self.pref[r][c]\n"
            "                )\n\n"
            "    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:\n"
            "        return (\n"
            "            self.pref[row2 + 1][col2 + 1]\n"
            "            - self.pref[row1][col2 + 1]\n"
            "            - self.pref[row2 + 1][col1]\n"
            "            + self.pref[row1][col1]\n"
            "        )\n"
        ),
        "complexity": {
            "time": "初始化 O(m·n)，查询 O(1)",
            "space": "O(m·n)",
            "notes": "1-indexed 偏移补零彻底免除边界特判。",
        },
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "NumMatrix",
                "ops": ["NumMatrix", "sumRegion", "sumRegion", "sumRegion"],
                "args": [
                    [[[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]]],
                    [2, 1, 4, 3],
                    [1, 1, 2, 2],
                    [1, 2, 2, 4],
                ],
                "expected": [None, 8, 11, 12],
            },
        ],
    },
]
