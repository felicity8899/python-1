from typing import Any, Dict, List

STUDYPLAN_NEW_W1_W8: List[Dict[str, Any]] = [
    # ==================== WEEK 1 ====================
    {
        "id": "w1-contains-duplicate",
        "track": "studyplan",
        "week": 1,
        "order": 1,
        "is_bonus": False,
        "category": "Arrays",
        "title": "Contains Duplicate",
        "title_zh": "存在重复元素",
        "difficulty": "Easy",
        "source": "LeetCode #217 • Week 1 Arrays",
        "leetcode_url": "https://leetcode.com/problems/contains-duplicate/",
        "video_url": "https://youtu.be/4oZsPXG9B94",
        "tags": ["Hash Set", "Array"],
        "estimated_mins": 8,
        "description": (
            "给你一个整数数组 `nums`。如果任一值在数组中出现 **至少两次**，返回 `True`；如果数组中每个元素互不相同，返回 `False`。\n\n"
            "Given an integer array `nums`, return `True` if any value appears at least twice in the array, and return `False` if every element is distinct."
        ),
        "examples": [
            {"input": "nums = [1, 2, 3, 1]", "output": "True"},
            {"input": "nums = [1, 2, 3, 4]", "output": "False"},
        ],
        "hints": [
            "利用 Python 的 `set` 去重特性：比较 `len(set(nums))` 与 `len(nums)`，或边遍历边存入集合提前退出。",
        ],
        "starter_code": (
            "def contains_duplicate(nums: list[int]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def contains_duplicate(nums: list[int]) -> bool:\n"
            "    seen = set()\n"
            "    for x in nums:\n"
            "        if x in seen:\n"
            "            return True\n"
            "        seen.add(x)\n"
            "    return False\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "边遍历边检查可以在遇到第一个重复元素时立即返回；若空间受限可先排序做到 O(1) 额外空间（O(n log n) 时间）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "contains_duplicate", "args": [[1, 2, 3, 1]], "expected": True},
            {"kind": "function", "fn_name": "contains_duplicate", "args": [[1, 2, 3, 4]], "expected": False},
            {"kind": "function", "fn_name": "contains_duplicate", "args": [[1, 1, 1, 3, 3, 4, 3, 2, 4, 2]], "expected": True},
            {"kind": "function", "fn_name": "contains_duplicate", "args": [[]], "expected": False},
        ],
    },
    {
        "id": "w1-max-product-subarray",
        "track": "studyplan",
        "week": 1,
        "order": 6,
        "is_bonus": False,
        "category": "Arrays",
        "title": "Maximum Product Subarray",
        "title_zh": "乘积最大子数组",
        "difficulty": "Medium",
        "source": "LeetCode #152 • Week 1 Arrays",
        "leetcode_url": "https://leetcode.com/problems/maximum-product-subarray/",
        "video_url": "https://leetcode.com/problems/maximum-product-subarray/discuss/48276/Python-solution-with-detailed-explanation",
        "tags": ["DP", "Array"],
        "estimated_mins": 18,
        "description": (
            "给你一个整数数组 `nums`，请你找出数组中乘积最大的非空连续子数组（该子数组中至少包含一个数字），并返回该子数组所对应的乘积。\n\n"
            "Given an integer array `nums`, find a contiguous non-empty subarray that has the largest product, and return the product."
        ),
        "examples": [
            {"input": "nums = [2, 3, -2, 4]", "output": "6", "explanation": "子数组 [2, 3] 有最大乘积 6"},
            {"input": "nums = [-2, 0, -1]", "output": "0", "explanation": "结果不能为 2，因为 [-2, -1] 不是连续子数组"},
        ],
        "hints": [
            "负负得正！只维护当前最大乘积不够，因为一个很小的负数乘以另一个负数会变成最大正数。",
            "同时维护以当前位置结尾的最大乘积 `cur_max` 和最小乘积 `cur_min`。",
        ],
        "starter_code": (
            "def max_product(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_product(nums: list[int]) -> int:\n"
            "    cur_max = cur_min = ans = nums[0]\n"
            "    for x in nums[1:]:\n"
            "        candidates = (x, cur_max * x, cur_min * x)\n"
            "        cur_max = max(candidates)\n"
            "        cur_min = min(candidates)\n"
            "        ans = max(ans, cur_max)\n"
            "    return ans\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "遇到 0 时 `cur_max` 和 `cur_min` 会自动重置，也可以用前缀/后缀双向扫描乘积（遇 0 重置为 1）求解。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "max_product", "args": [[2, 3, -2, 4]], "expected": 6},
            {"kind": "function", "fn_name": "max_product", "args": [[-2, 0, -1]], "expected": 0},
            {"kind": "function", "fn_name": "max_product", "args": [[-2, 3, -4]], "expected": 24},
            {"kind": "function", "fn_name": "max_product", "args": [[-4]], "expected": -4},
        ],
    },
    {
        "id": "w1-game-of-life",
        "track": "studyplan",
        "week": 1,
        "order": 7,
        "is_bonus": True,
        "category": "Arrays",
        "title": "Game of Life",
        "title_zh": "生命游戏 (原地状态机)",
        "difficulty": "Medium",
        "source": "LeetCode #289 • Week 1 Bonus",
        "leetcode_url": "https://leetcode.com/problems/game-of-life/",
        "video_url": "https://youtu.be/YZ-W5DrKPQ0",
        "tags": ["Matrix", "In-place", "Simulation", "Bonus"],
        "estimated_mins": 20,
        "description": (
            "给定一个 `m × n` 的二维网格 `board`，每个格子初始为活细胞 `1` 或死细胞 `0`，同时按以下四条规则更新到下一代（**必须原地修改 `board`**）：\n"
            "1. 活细胞周围 8 个邻居中活细胞数 < 2，死亡；\n"
            "2. 活细胞周围活细胞数为 2 或 3，继续存活；\n"
            "3. 活细胞周围活细胞数 > 3，死亡；\n"
            "4. 死细胞周围活细胞数恰好为 3，复活。\n\n"
            "Update `board` in-place to its next state."
        ),
        "examples": [
            {
                "input": "board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]",
                "output": "[[0,0,0],[1,0,1],[0,1,1],[0,1,0]]",
            }
        ],
        "hints": [
            "原地修改不能直接覆盖 0/1，否则后续格子统计原始邻居状态时会出错。",
            "使用临时编码：`2` 表示「原为 1，现变为 0」；`-1`（或 `3`）表示「原为 0，现变为 1」。最后再统一映射回 0/1。",
        ],
        "starter_code": (
            "def game_of_life(board: list[list[int]]) -> None:\n"
            "    # Modify board in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def game_of_life(board: list[list[int]]) -> None:\n"
            "    m, n = len(board), len(board[0])\n"
            "    dirs = [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            live = 0\n"
            "            for dr, dc in dirs:\n"
            "                nr, nc = r + dr, c + dc\n"
            "                if 0 <= nr < m and 0 <= nc < n and abs(board[nr][nc]) == 1:\n"
            "                    live += 1\n"
            "            if board[r][c] == 1 and (live < 2 or live > 3):\n"
            "                board[r][c] = -1  # was 1, becomes 0\n"
            "            elif board[r][c] == 0 and live == 3:\n"
            "                board[r][c] = 2   # was 0, becomes 1\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            board[r][c] = 1 if board[r][c] > 0 else 0\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(1)",
            "notes": "用符号位或位掩码 (`new << 1 | old`) 实现 O(1) 原地状态转移；Follow-up：无限大稀疏棋盘只存活细胞坐标集合。",
        },
        "test_cases": [
            {
                "kind": "in_place_list",
                "fn_name": "game_of_life",
                "args": [[[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]],
                "expected": [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]],
            },
            {
                "kind": "in_place_list",
                "fn_name": "game_of_life",
                "args": [[[1, 1], [1, 0]]],
                "expected": [[1, 1], [1, 1]],
            },
        ],
    },

    # ==================== WEEK 2 ====================
    {
        "id": "w2-min-rotated-array",
        "track": "studyplan",
        "week": 2,
        "order": 1,
        "is_bonus": False,
        "category": "Arrays + Intervals",
        "title": "Find Minimum in Rotated Sorted Array",
        "title_zh": "寻找旋转排序数组中的最小值",
        "difficulty": "Medium",
        "source": "LeetCode #153 • Week 2 Arrays + Intervals",
        "leetcode_url": "https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/",
        "video_url": "https://youtu.be/IzHR_U8Ly6c",
        "tags": ["Binary Search", "Array"],
        "estimated_mins": 15,
        "description": (
            "已知一个长度为 `n` 的互不相同升序数组经过 1 到 n 次旋转后得到 `nums`。请你找出并返回数组中的 **最小元素**，要求时间复杂度为 `O(log n)`。\n\n"
            "Given the sorted rotated array `nums` of unique elements, return the minimum element of this array in O(log n) time."
        ),
        "examples": [
            {"input": "nums = [3, 4, 5, 1, 2]", "output": "1"},
            {"input": "nums = [4, 5, 6, 7, 0, 1, 2]", "output": "0"},
        ],
        "hints": [
            "比较 `nums[mid]` 和右端点 `nums[r]`：若 `nums[mid] > nums[r]`，最小值一定在右半区间 `[mid + 1, r]`；否则最小值在 `[l, mid]`。",
        ],
        "starter_code": (
            "def find_min(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def find_min(nums: list[int]) -> int:\n"
            "    l, r = 0, len(nums) - 1\n"
            "    while l < r:\n"
            "        mid = (l + r) // 2\n"
            "        if nums[mid] > nums[r]:\n"
            "            l = mid + 1\n"
            "        else:\n"
            "            r = mid\n"
            "    return nums[l]\n"
        ),
        "complexity": {
            "time": "O(log n)",
            "space": "O(1)",
            "notes": "闭区间 `[l, r]` 收缩，循环结束时 `l == r` 即为最小值下标。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "find_min", "args": [[3, 4, 5, 1, 2]], "expected": 1},
            {"kind": "function", "fn_name": "find_min", "args": [[4, 5, 6, 7, 0, 1, 2]], "expected": 0},
            {"kind": "function", "fn_name": "find_min", "args": [[11, 13, 15, 17]], "expected": 11},
            {"kind": "function", "fn_name": "find_min", "args": [[2, 1]], "expected": 1},
        ],
    },
    {
        "id": "w2-insert-interval",
        "track": "studyplan",
        "week": 2,
        "order": 5,
        "is_bonus": False,
        "category": "Arrays + Intervals",
        "title": "Insert Interval",
        "title_zh": "插入区间",
        "difficulty": "Medium",
        "source": "LeetCode #57 • Week 2 Arrays + Intervals",
        "leetcode_url": "https://leetcode.com/problems/insert-interval/",
        "video_url": "https://youtu.be/iT9_MU2L3H0",
        "tags": ["Intervals", "Greedy"],
        "estimated_mins": 15,
        "description": (
            "给你一个无重叠的、按起始端点升序排列的区间列表 `intervals`，以及一个新区间 `new_interval = [start, end]`。\n"
            "将 `new_interval` 插入到 `intervals` 中，如有重叠则合并，返回新的有序无重叠区间列表。\n\n"
            "Insert `new_interval` into sorted non-overlapping `intervals`, merging if necessary."
        ),
        "examples": [
            {"input": "intervals = [[1,3],[6,9]], new_interval = [2,5]", "output": "[[1,5],[6,9]]"},
            {"input": "intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], new_interval = [4,8]", "output": "[[1,2],[3,10],[12,16]]"},
        ],
        "hints": [
            "分三段扫描：`end < new_interval[0]` 的直接放入左边；有重叠 (`start <= new_interval[1]`) 的不断扩大 `new_interval` 的 `[min_start, max_end]`；剩下的全部放入右边。",
        ],
        "starter_code": (
            "def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def insert(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:\n"
            "    res = []\n"
            "    i, n = 0, len(intervals)\n"
            "    ns, ne = new_interval\n"
            "    while i < n and intervals[i][1] < ns:\n"
            "        res.append(intervals[i])\n"
            "        i += 1\n"
            "    while i < n and intervals[i][0] <= ne:\n"
            "        ns = min(ns, intervals[i][0])\n"
            "        ne = max(ne, intervals[i][1])\n"
            "        i += 1\n"
            "    res.append([ns, ne])\n"
            "    while i < n:\n"
            "        res.append(intervals[i])\n"
            "        i += 1\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "因为原列表已排序，无需重新排序即可 O(n) 三段式完成合并。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "insert", "args": [[[1, 3], [6, 9]], [2, 5]], "expected": [[1, 5], [6, 9]]},
            {"kind": "function", "fn_name": "insert", "args": [[[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]], "expected": [[1, 2], [3, 10], [12, 16]]},
            {"kind": "function", "fn_name": "insert", "args": [[], [5, 7]], "expected": [[5, 7]]},
            {"kind": "function", "fn_name": "insert", "args": [[[1, 5]], [0, 0]], "expected": [[0, 0], [1, 5]]},
        ],
    },
    {
        "id": "w2-happy-number",
        "track": "studyplan",
        "week": 2,
        "order": 7,
        "is_bonus": True,
        "category": "Arrays + Intervals",
        "title": "Happy Number",
        "title_zh": "快乐数",
        "difficulty": "Easy",
        "source": "LeetCode #202 • Week 2 Bonus",
        "leetcode_url": "https://leetcode.com/problems/happy-number/",
        "video_url": "https://youtu.be/gW4hSbRoQoY",
        "tags": ["Hash Set", "Two Pointers", "Math", "Bonus"],
        "estimated_mins": 10,
        "description": (
            "编写一个算法判断整数 `n` 是否是「快乐数」：不断将数字替换为它各位数字的平方和，若最终变为 `1` 则为 `True`，若陷入无限循环则为 `False`。\n\n"
            "Return `True` if `n` is a happy number (repeated sum of squares of digits reaches 1), else `False`."
        ),
        "examples": [
            {"input": "n = 19", "output": "True", "explanation": "1²+9²=82 -> 68 -> 100 -> 1"},
            {"input": "n = 2", "output": "False"},
        ],
        "hints": [
            "用 `set` 记录出现过的数字判断是否进入循环；进阶可用快慢指针将空间复杂度降到 O(1)。",
        ],
        "starter_code": (
            "def is_happy(n: int) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_happy(n: int) -> bool:\n"
            "    def next_num(x: int) -> int:\n"
            "        total = 0\n"
            "        while x:\n"
            "            x, d = divmod(x, 10)\n"
            "            total += d * d\n"
            "        return total\n"
            "    seen = set()\n"
            "    while n != 1 and n not in seen:\n"
            "        seen.add(n)\n"
            "        n = next_num(n)\n"
            "    return n == 1\n"
        ),
        "complexity": {
            "time": "O(log n)",
            "space": "O(log n)（快慢指针可做到 O(1)）",
            "notes": "任何大于 999 的数字在一次或数次变换后都会掉回 ≤ 243 的区间，因此状态空间有限。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "is_happy", "args": [19], "expected": True},
            {"kind": "function", "fn_name": "is_happy", "args": [2], "expected": False},
            {"kind": "function", "fn_name": "is_happy", "args": [1], "expected": True},
            {"kind": "function", "fn_name": "is_happy", "args": [7], "expected": True},
        ],
    },

    # ==================== WEEK 3 ====================
    {
        "id": "w3-non-overlapping-intervals",
        "track": "studyplan",
        "week": 3,
        "order": 1,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Non-overlapping Intervals",
        "title_zh": "无重叠区间",
        "difficulty": "Medium",
        "source": "LeetCode #435 • Week 3 Intervals + Matrix",
        "leetcode_url": "https://leetcode.com/problems/non-overlapping-intervals/",
        "video_url": "https://youtu.be/nXBQJoS1W8A",
        "tags": ["Intervals", "Greedy"],
        "estimated_mins": 15,
        "description": (
            "给定一个区间集合 `intervals`，返回 **需要移除区间的最小数量**，使剩余区间互不重叠（边界相接 `[1,2]` 与 `[2,3]` 不算重叠）。\n\n"
            "Return the minimum number of intervals you need to remove to make the rest non-overlapping."
        ),
        "examples": [
            {"input": "intervals = [[1,2],[2,3],[3,4],[1,3]]", "output": "1", "explanation": "移除 [1,3] 后其余互不重叠"},
            {"input": "intervals = [[1,2],[1,2],[1,2]]", "output": "2"},
        ],
        "hints": [
            "经典区间贪心：按 **右端点 `end` 升序** 排序！越早结束的区间越能为后面腾出空间。",
            "每次遇到重叠 (`start < prev_end`) 就移除当前区间（计数器 +1），不更新 `prev_end`。",
        ],
        "starter_code": (
            "def erase_overlap_intervals(intervals: list[list[int]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def erase_overlap_intervals(intervals: list[list[int]]) -> int:\n"
            "    if not intervals:\n"
            "        return 0\n"
            "    intervals.sort(key=lambda x: x[1])\n"
            "    removed = 0\n"
            "    prev_end = intervals[0][1]\n"
            "    for start, end in intervals[1:]:\n"
            "        if start < prev_end:\n"
            "            removed += 1\n"
            "        else:\n"
            "            prev_end = end\n"
            "    return removed\n"
        ),
        "complexity": {
            "time": "O(n log n)",
            "space": "O(1)",
            "notes": "按右端点排序等价于「最多能保留多少个不重叠区间」（Activity Selection Problem）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "erase_overlap_intervals", "args": [[[1, 2], [2, 3], [3, 4], [1, 3]]], "expected": 1},
            {"kind": "function", "fn_name": "erase_overlap_intervals", "args": [[[1, 2], [1, 2], [1, 2]]], "expected": 2},
            {"kind": "function", "fn_name": "erase_overlap_intervals", "args": [[[1, 2], [2, 3]]], "expected": 0},
        ],
    },
    {
        "id": "w3-meeting-rooms",
        "track": "studyplan",
        "week": 3,
        "order": 2,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Meeting Rooms I",
        "title_zh": "会议室 I (判断冲突)",
        "difficulty": "Easy",
        "source": "LeetCode #252 / LintCode #920 • Week 3",
        "leetcode_url": "https://www.lintcode.com/problem/meeting-rooms/",
        "video_url": "https://youtu.be/i2bBG7CaVxs",
        "tags": ["Intervals", "Sorting"],
        "estimated_mins": 8,
        "description": (
            "给定会议时间安排数组 `intervals`，每个元素为 `[start, end]`。判断一个人是否可以参加全部会议（即是否存在任何时间冲突，边界相接不算冲突）。\n\n"
            "Given an array of meeting time intervals `[start, end]`, determine if a person could attend all meetings."
        ),
        "examples": [
            {"input": "intervals = [[0,30],[5,10],[15,20]]", "output": "False"},
            {"input": "intervals = [[7,10],[2,4]]", "output": "True"},
        ],
        "hints": [
            "按开始时间排序后，只需检查相邻两场会议是否有 `prev_end > curr_start`。",
        ],
        "starter_code": (
            "def can_attend_meetings(intervals: list[list[int]]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def can_attend_meetings(intervals: list[list[int]]) -> bool:\n"
            "    intervals = sorted(intervals, key=lambda x: x[0])\n"
            "    for i in range(1, len(intervals)):\n"
            "        if intervals[i][0] < intervals[i - 1][1]:\n"
            "            return False\n"
            "    return True\n"
        ),
        "complexity": {
            "time": "O(n log n)",
            "space": "O(1) 或 O(n)",
            "notes": "与 Meeting Rooms II 对比：I 判断有没有重叠，II 计算最大同时重叠数（需要多少间会议室）。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "can_attend_meetings", "args": [[[0, 30], [5, 10], [15, 20]]], "expected": False},
            {"kind": "function", "fn_name": "can_attend_meetings", "args": [[[7, 10], [2, 4]]], "expected": True},
            {"kind": "function", "fn_name": "can_attend_meetings", "args": [[[1, 5], [5, 10]]], "expected": True},
            {"kind": "function", "fn_name": "can_attend_meetings", "args": [[]], "expected": True},
        ],
    },
    {
        "id": "w3-set-matrix-zeroes",
        "track": "studyplan",
        "week": 3,
        "order": 3,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Set Matrix Zeroes",
        "title_zh": "矩阵置零",
        "difficulty": "Medium",
        "source": "LeetCode #73 • Week 3 Intervals + Matrix",
        "leetcode_url": "https://leetcode.com/problems/set-matrix-zeroes/",
        "video_url": "https://youtu.be/l7_47vk7WFA",
        "tags": ["Matrix", "In-place"],
        "estimated_mins": 15,
        "description": (
            "给定一个 `m × n` 的矩阵 `matrix`，如果一个元素为 `0`，则将其所在行和列的所有元素都设为 `0`。请使用 **原地算法**。\n\n"
            "Given an `m x n` integer matrix, if an element is `0`, set its entire row and column to `0` in-place."
        ),
        "examples": [
            {"input": "matrix = [[1,1,1],[1,0,1],[1,1,1]]", "output": "[[1,0,1],[0,0,0],[1,0,1]]"},
        ],
        "hints": [
            "用第一行和第一列来充当「某行/某列是否需要置零」的标记位，再用两个布尔变量单独记录第一行和第一列原本是否含 0，实现 O(1) 空间。",
        ],
        "starter_code": (
            "def set_zeroes(matrix: list[list[int]]) -> None:\n"
            "    # Modify matrix in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def set_zeroes(matrix: list[list[int]]) -> None:\n"
            "    m, n = len(matrix), len(matrix[0])\n"
            "    first_row_zero = any(matrix[0][c] == 0 for c in range(n))\n"
            "    first_col_zero = any(matrix[r][0] == 0 for r in range(m))\n"
            "    for r in range(1, m):\n"
            "        for c in range(1, n):\n"
            "            if matrix[r][c] == 0:\n"
            "                matrix[r][0] = 0\n"
            "                matrix[0][c] = 0\n"
            "    for r in range(1, m):\n"
            "        for c in range(1, n):\n"
            "            if matrix[r][0] == 0 or matrix[0][c] == 0:\n"
            "                matrix[r][c] = 0\n"
            "    if first_row_zero:\n"
            "        for c in range(n):\n"
            "            matrix[0][c] = 0\n"
            "    if first_col_zero:\n"
            "        for r in range(m):\n"
            "            matrix[r][0] = 0\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(1)",
            "notes": "切记先保存 `first_row_zero` 和 `first_col_zero`，最后再处理第一行与第一列，否则标记信息会被覆盖。",
        },
        "test_cases": [
            {
                "kind": "in_place_list",
                "fn_name": "set_zeroes",
                "args": [[[1, 1, 1], [1, 0, 1], [1, 1, 1]]],
                "expected": [[1, 0, 1], [0, 0, 0], [1, 0, 1]],
            },
            {
                "kind": "in_place_list",
                "fn_name": "set_zeroes",
                "args": [[[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]],
                "expected": [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]],
            },
        ],
    },
    {
        "id": "w3-spiral-matrix",
        "track": "studyplan",
        "week": 3,
        "order": 4,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Spiral Matrix",
        "title_zh": "螺旋矩阵",
        "difficulty": "Medium",
        "source": "LeetCode #54 • Week 3 Intervals + Matrix",
        "leetcode_url": "https://leetcode.com/problems/spiral-matrix/",
        "video_url": "https://youtu.be/BdQ2AkaTgOA",
        "tags": ["Matrix", "Simulation"],
        "estimated_mins": 15,
        "description": (
            "给你一个 `m` 行 `n` 列的矩阵 `matrix`，请按照 **顺时针螺旋顺序** 返回矩阵中的所有元素。\n\n"
            "Given an `m x n` matrix, return all elements of the matrix in spiral order."
        ),
        "examples": [
            {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "output": "[1,2,3,6,9,8,7,4,5]"},
        ],
        "hints": [
            "维护四个边界：`top, bottom, left, right`。每遍历完一条边就收缩对应边界，并在转向后检查 `top <= bottom` 和 `left <= right` 防止单行/单列重复遍历。",
        ],
        "starter_code": (
            "def spiral_order(matrix: list[list[int]]) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def spiral_order(matrix: list[list[int]]) -> list[int]:\n"
            "    if not matrix or not matrix[0]:\n"
            "        return []\n"
            "    top, bottom = 0, len(matrix) - 1\n"
            "    left, right = 0, len(matrix[0]) - 1\n"
            "    res = []\n"
            "    while top <= bottom and left <= right:\n"
            "        for c in range(left, right + 1):\n"
            "            res.append(matrix[top][c])\n"
            "        top += 1\n"
            "        for r in range(top, bottom + 1):\n"
            "            res.append(matrix[r][right])\n"
            "        right -= 1\n"
            "        if top <= bottom:\n"
            "            for c in range(right, left - 1, -1):\n"
            "                res.append(matrix[bottom][c])\n"
            "            bottom -= 1\n"
            "        if left <= right:\n"
            "            for r in range(bottom, top - 1, -1):\n"
            "                res.append(matrix[r][left])\n"
            "            left += 1\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(m·n)",
            "space": "O(1)（不含输出数组）",
            "notes": "四边界收缩法是最不易写错 off-by-one 的模板。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "spiral_order", "args": [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], "expected": [1, 2, 3, 6, 9, 8, 7, 4, 5]},
            {"kind": "function", "fn_name": "spiral_order", "args": [[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]], "expected": [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]},
            {"kind": "function", "fn_name": "spiral_order", "args": [[[1], [2], [3]]], "expected": [1, 2, 3]},
        ],
    },
    {
        "id": "w3-rotate-image",
        "track": "studyplan",
        "week": 3,
        "order": 5,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Rotate Image",
        "title_zh": "旋转图像 (顺时针 90°)",
        "difficulty": "Medium",
        "source": "LeetCode #48 • Week 3 Intervals + Matrix",
        "leetcode_url": "https://leetcode.com/problems/rotate-image/",
        "video_url": "https://youtu.be/IdZlsG6P17w",
        "tags": ["Matrix", "In-place", "Math"],
        "estimated_mins": 12,
        "description": (
            "给定一个 `n × n` 的二维矩阵 `matrix` 表示一个图像，请你在 **原地** 将图像顺时针旋转 90 度。\n\n"
            "Rotate the `n x n` 2D matrix by 90 degrees clockwise in-place."
        ),
        "examples": [
            {"input": "matrix = [[1,2,3],[4,5,6],[7,8,9]]", "output": "[[7,4,1],[8,5,2],[9,6,3]]"},
        ],
        "hints": [
            "两步技巧：先沿主对角线 **转置** (`matrix[i][j] <-> matrix[j][i]`)，再将每一行 **左右翻转** (`row.reverse()`)！",
        ],
        "starter_code": (
            "def rotate(matrix: list[list[int]]) -> None:\n"
            "    # Modify matrix in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def rotate(matrix: list[list[int]]) -> None:\n"
            "    n = len(matrix)\n"
            "    for i in range(n):\n"
            "        for j in range(i + 1, n):\n"
            "            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]\n"
            "    for row in matrix:\n"
            "        row.reverse()\n"
        ),
        "complexity": {
            "time": "O(n²)",
            "space": "O(1)",
            "notes": "逆时针 90° 则是先左右翻转再转置（或先转置再上下翻转）。",
        },
        "test_cases": [
            {"kind": "in_place_list", "fn_name": "rotate", "args": [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], "expected": [[7, 4, 1], [8, 5, 2], [9, 6, 3]]},
            {"kind": "in_place_list", "fn_name": "rotate", "args": [[[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]], "expected": [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]},
        ],
    },
    {
        "id": "w3-word-search",
        "track": "studyplan",
        "week": 3,
        "order": 6,
        "is_bonus": False,
        "category": "Intervals + Matrix",
        "title": "Word Search",
        "title_zh": "单词搜索",
        "difficulty": "Medium",
        "source": "LeetCode #79 • Week 3 Intervals + Matrix",
        "leetcode_url": "https://leetcode.com/problems/word-search/",
        "video_url": "https://youtu.be/RqffW0smIbQ",
        "tags": ["Backtracking", "DFS", "Matrix"],
        "estimated_mins": 18,
        "description": (
            "给定一个 `m × n` 二维字符网格 `board` 和一个字符串单词 `word`。如果 `word` 存在于网格中，返回 `True`；否则返回 `False`。\n"
            "单词必须按照字母顺序，通过相邻（上下左右）单元格内的字母构成，同一个单元格内的字母不允许被重复使用。\n\n"
            "Given an `m x n` grid of characters `board` and a string `word`, return `True` if `word` exists in the grid."
        ),
        "examples": [
            {"input": 'board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"', "output": "True"},
        ],
        "hints": [
            "从每个等于 `word[0]` 的格子出发做 DFS 回溯，访问时临时改成 `'#'` 标记已用，回溯时恢复原字符。",
        ],
        "starter_code": (
            "def exist(board: list[list[str]], word: str) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def exist(board: list[list[str]], word: str) -> bool:\n"
            "    m, n = len(board), len(board[0])\n"
            "    def dfs(r: int, c: int, idx: int) -> bool:\n"
            "        if idx == len(word):\n"
            "            return True\n"
            "        if r < 0 or r >= m or c < 0 or c >= n or board[r][c] != word[idx]:\n"
            "            return False\n"
            "        ch = board[r][c]\n"
            "        board[r][c] = '#'\n"
            "        found = (\n"
            "            dfs(r + 1, c, idx + 1)\n"
            "            or dfs(r - 1, c, idx + 1)\n"
            "            or dfs(r, c + 1, idx + 1)\n"
            "            or dfs(r, c - 1, idx + 1)\n"
            "        )\n"
            "        board[r][c] = ch\n"
            "        return found\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            if dfs(r, c, 0):\n"
            "                return True\n"
            "    return False\n"
        ),
        "complexity": {
            "time": "O(m·n·3^L)",
            "space": "O(L)",
            "notes": "L 为单词长度。面试高频剪枝：先统计字符频次是否足够，若首字母出现次数多于尾字母则反转 word 再搜。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "exist", "args": [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"], "expected": True},
            {"kind": "function", "fn_name": "exist", "args": [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"], "expected": True},
            {"kind": "function", "fn_name": "exist", "args": [[["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"], "expected": False},
        ],
    },
    {
        "id": "w3-sliding-window-max",
        "track": "studyplan",
        "week": 3,
        "order": 7,
        "is_bonus": True,
        "category": "Intervals + Matrix",
        "title": "Sliding Window Maximum",
        "title_zh": "滑动窗口最大值 (单调队列)",
        "difficulty": "Hard",
        "source": "LeetCode #239 • Week 3 Bonus",
        "leetcode_url": "https://leetcode.com/problems/sliding-window-maximum/",
        "video_url": "https://youtu.be/LiSdD3ljCIE",
        "tags": ["Monotonic Queue", "Sliding Window", "Deque", "Bonus"],
        "estimated_mins": 22,
        "description": (
            "给你一个整数数组 `nums`，有一个大小为 `k` 的滑动窗口从数组的最左侧移动到最右侧。返回 **滑动窗口中的最大值** 列表。\n\n"
            "Return an array of the maximum value in each sliding window of size `k`."
        ),
        "examples": [
            {"input": "nums = [1,3,-1,-3,5,3,6,7], k = 3", "output": "[3,3,5,5,6,7]"},
        ],
        "hints": [
            "使用双端队列 `deque` 维护一个 **单调递减** 的下标序列：队头永远是当前窗口最大值下标。",
            "新元素入队前弹出队尾所有 `<= nums[i]` 的下标；若队头下标 `<= i - k` 说明已滑出窗口，弹出队头。",
        ],
        "starter_code": (
            "from collections import deque\n\n"
            "def max_sliding_window(nums: list[int], k: int) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def max_sliding_window(nums: list[int], k: int) -> list[int]:\n"
            "    dq = deque()\n"
            "    res = []\n"
            "    for i, x in enumerate(nums):\n"
            "        if dq and dq[0] <= i - k:\n"
            "            dq.popleft()\n"
            "        while dq and nums[dq[-1]] <= x:\n"
            "            dq.pop()\n"
            "        dq.append(i)\n"
            "        if i >= k - 1:\n"
            "            res.append(nums[dq[0]])\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(k)",
            "notes": "每个元素最多入队一次、出队一次，均摊 O(n)。比大顶堆懒删除 O(n log n) 更优。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "max_sliding_window", "args": [[1, 3, -1, -3, 5, 3, 6, 7], 3], "expected": [3, 3, 5, 5, 6, 7]},
            {"kind": "function", "fn_name": "max_sliding_window", "args": [[1], 1], "expected": [1]},
            {"kind": "function", "fn_name": "max_sliding_window", "args": [[9, 11], 2], "expected": [11]},
        ],
    },

    # ==================== WEEK 4 ====================
    {
        "id": "w4-remove-nth-node",
        "track": "studyplan",
        "week": 4,
        "order": 5,
        "is_bonus": False,
        "category": "Linked Lists",
        "title": "Remove Nth Node From End of List",
        "title_zh": "删除链表的倒数第 N 个结点",
        "difficulty": "Medium",
        "source": "LeetCode #19 • Week 4 Linked Lists",
        "leetcode_url": "https://leetcode.com/problems/remove-nth-node-from-end-of-list/",
        "tags": ["Linked List", "Two Pointers"],
        "estimated_mins": 12,
        "description": (
            "给你一个链表 `head`，删除链表的倒数第 `n` 个结点，并且返回链表的头结点（尝试使用一趟扫描完成）。\n\n"
            "Given the `head` of a linked list, remove the `n`th node from the end of the list and return its head."
        ),
        "examples": [
            {"input": "head = [1,2,3,4,5], n = 2", "output": "[1,2,3,5]"},
            {"input": "head = [1], n = 1", "output": "[]"},
        ],
        "hints": [
            "使用 `dummy` 哨兵节点处理删除头节点的边界情况；快指针先走 `n + 1` 步，然后快慢指针同时走，快指针到 `None` 时慢指针正好在待删节点的前驱。",
        ],
        "starter_code": (
            "def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:\n"
            "    dummy = ListNode(0, head)\n"
            "    fast = slow = dummy\n"
            "    for _ in range(n + 1):\n"
            "        fast = fast.next\n"
            "    while fast:\n"
            "        fast = fast.next\n"
            "        slow = slow.next\n"
            "    slow.next = slow.next.next\n"
            "    return dummy.next\n"
        ),
        "complexity": {
            "time": "O(L)",
            "space": "O(1)",
            "notes": "`dummy` 哨兵节点可以优雅消除 `n == len(list)` 时删除头节点的特殊判断。",
        },
        "test_cases": [
            {"kind": "linked_list", "fn_name": "remove_nth_from_end", "args": [[1, 2, 3, 4, 5], 2], "expected": [1, 2, 3, 5]},
            {"kind": "linked_list", "fn_name": "remove_nth_from_end", "args": [[1], 1], "expected": []},
            {"kind": "linked_list", "fn_name": "remove_nth_from_end", "args": [[1, 2], 2], "expected": [2]},
        ],
    },
    {
        "id": "w4-reorder-list",
        "track": "studyplan",
        "week": 4,
        "order": 6,
        "is_bonus": False,
        "category": "Linked Lists",
        "title": "Reorder List",
        "title_zh": "重排链表",
        "difficulty": "Medium",
        "source": "LeetCode #143 • Week 4 Linked Lists",
        "leetcode_url": "https://leetcode.com/problems/reorder-list/",
        "tags": ["Linked List", "Two Pointers"],
        "estimated_mins": 18,
        "description": (
            "给定单链表 `L0 → L1 → … → Ln-1 → Ln`，将其原地重新排列为 `L0 → Ln → L1 → Ln-1 → L2 → Ln-2 → …`。\n\n"
            "Reorder the linked list in-place into `L0 -> Ln -> L1 -> Ln-1 -> ...`."
        ),
        "examples": [
            {"input": "head = [1,2,3,4]", "output": "[1,4,2,3]"},
            {"input": "head = [1,2,3,4,5]", "output": "[1,5,2,4,3]"},
        ],
        "hints": [
            "三步经典组合拳：① 快慢指针找中点并断开；② 反转后半段链表；③ 交替合并前后两段链表。",
        ],
        "starter_code": (
            "def reorder_list(head: ListNode | None) -> None:\n"
            "    # Modify head in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def reorder_list(head: ListNode | None) -> None:\n"
            "    if not head or not head.next:\n"
            "        return\n"
            "    slow = fast = head\n"
            "    while fast.next and fast.next.next:\n"
            "        slow = slow.next\n"
            "        fast = fast.next.next\n"
            "    second = slow.next\n"
            "    slow.next = None\n"
            "    prev = None\n"
            "    cur = second\n"
            "    while cur:\n"
            "        nxt = cur.next\n"
            "        cur.next = prev\n"
            "        prev = cur\n"
            "        cur = nxt\n"
            "    first, second = head, prev\n"
            "    while second:\n"
            "        tmp1, tmp2 = first.next, second.next\n"
            "        first.next = second\n"
            "        second.next = tmp1\n"
            "        first, second = tmp1, tmp2\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "一次性综合考察找中点 + 反转链表 + 合并链表三大基本功。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Even length [1,2,3,4]",
                "input_text": "head = [1, 2, 3, 4]",
                "expected_text": "[1, 4, 2, 3]",
                "test_code": (
                    "h = build_linked_list([1, 2, 3, 4])\n"
                    "reorder_list(h)\n"
                    "out = linked_list_to_list(h)\n"
                    "actual_str = str(out)\n"
                    "expected_str = '[1, 4, 2, 3]'\n"
                    "passed = (out == [1, 4, 2, 3])\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Odd length [1,2,3,4,5]",
                "input_text": "head = [1, 2, 3, 4, 5]",
                "expected_text": "[1, 5, 2, 4, 3]",
                "test_code": (
                    "h = build_linked_list([1, 2, 3, 4, 5])\n"
                    "reorder_list(h)\n"
                    "out = linked_list_to_list(h)\n"
                    "actual_str = str(out)\n"
                    "expected_str = '[1, 5, 2, 4, 3]'\n"
                    "passed = (out == [1, 5, 2, 4, 3])\n"
                ),
            },
        ],
    },
    {
        "id": "w4-sort-colors",
        "track": "studyplan",
        "week": 4,
        "order": 7,
        "is_bonus": True,
        "category": "Linked Lists",
        "title": "Sort Colors",
        "title_zh": "颜色分类 (荷兰国旗三指针)",
        "difficulty": "Medium",
        "source": "LeetCode #75 • Week 4 Bonus",
        "leetcode_url": "https://leetcode.com/problems/sort-colors/",
        "tags": ["Two Pointers", "Sorting", "In-place", "Bonus"],
        "estimated_mins": 12,
        "description": (
            "给定包含红色(`0`)、白色(`1`)和蓝色(`2`)的数组 `nums`，**原地** 对它们进行排序，使相同颜色相邻并按 `0, 1, 2` 顺序排列（不可使用内置 `sort`）。\n\n"
            "Sort an array of `0`s, `1`s, and `2`s in-place in one pass."
        ),
        "examples": [
            {"input": "nums = [2,0,2,1,1,0]", "output": "[0,0,1,1,2,2]"},
        ],
        "hints": [
            "荷兰国旗问题：维护三个指针 `low`（0 的右边界）、`mid`（当前扫描）、`high`（2 的左边界）。注意与 `high` 交换后 `mid` 不能自增，因为换过来的元素还没检查过！",
        ],
        "starter_code": (
            "def sort_colors(nums: list[int]) -> None:\n"
            "    # Modify nums in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def sort_colors(nums: list[int]) -> None:\n"
            "    low, mid, high = 0, 0, len(nums) - 1\n"
            "    while mid <= high:\n"
            "        if nums[mid] == 0:\n"
            "            nums[low], nums[mid] = nums[mid], nums[low]\n"
            "            low += 1\n"
            "            mid += 1\n"
            "        elif nums[mid] == 1:\n"
            "            mid += 1\n"
            "        else:\n"
            "            nums[mid], nums[high] = nums[high], nums[mid]\n"
            "            high -= 1\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "一趟扫描常数空间三路划分模板，也是 QuickSort 三向切分的核心思想。",
        },
        "test_cases": [
            {"kind": "in_place_list", "fn_name": "sort_colors", "args": [[2, 0, 2, 1, 1, 0]], "expected": [0, 0, 1, 1, 2, 2]},
            {"kind": "in_place_list", "fn_name": "sort_colors", "args": [[2, 0, 1]], "expected": [0, 1, 2]},
            {"kind": "in_place_list", "fn_name": "sort_colors", "args": [[0]], "expected": [0]},
        ],
    },

    # ==================== WEEK 5 ====================
    {
        "id": "w5-reverse-string",
        "track": "studyplan",
        "week": 5,
        "order": 1,
        "is_bonus": False,
        "category": "String",
        "title": "Reverse String",
        "title_zh": "反转字符串",
        "difficulty": "Easy",
        "source": "LeetCode #344 • Week 5 String",
        "leetcode_url": "https://leetcode.com/problems/reverse-string/",
        "tags": ["Two Pointers", "String"],
        "estimated_mins": 6,
        "description": (
            "编写一个函数，将输入的字符数组 `s` **原地反转**，只使用 O(1) 额外空间。\n\n"
            "Reverse the character array `s` in-place with O(1) extra memory."
        ),
        "examples": [
            {"input": 's = ["h","e","l","l","o"]', "output": '["o","l","l","e","h"]'},
        ],
        "hints": [
            "左右双指针 `l = 0, r = len(s) - 1`，不断交换直到相遇。",
        ],
        "starter_code": (
            "def reverse_string(s: list[str]) -> None:\n"
            "    # Modify s in-place\n"
            "    pass\n"
        ),
        "solution_code": (
            "def reverse_string(s: list[str]) -> None:\n"
            "    l, r = 0, len(s) - 1\n"
            "    while l < r:\n"
            "        s[l], s[r] = s[r], s[l]\n"
            "        l += 1\n"
            "        r -= 1\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "注意 `s[:] = s[::-1]` 虽然简洁但切片会产生 O(n) 临时副本，双指针才是真正的 O(1) 空间。",
        },
        "test_cases": [
            {"kind": "in_place_list", "fn_name": "reverse_string", "args": [["h", "e", "l", "l", "o"]], "expected": ["o", "l", "l", "e", "h"]},
            {"kind": "in_place_list", "fn_name": "reverse_string", "args": [["H", "a", "n", "n", "a", "h"]], "expected": ["h", "a", "n", "n", "a", "H"]},
        ],
    },
    {
        "id": "w5-valid-palindrome",
        "track": "studyplan",
        "week": 5,
        "order": 4,
        "is_bonus": False,
        "category": "String",
        "title": "Valid Palindrome",
        "title_zh": "验证回文串",
        "difficulty": "Easy",
        "source": "LeetCode #125 • Week 5 String",
        "leetcode_url": "https://leetcode.com/problems/valid-palindrome/",
        "tags": ["Two Pointers", "String"],
        "estimated_mins": 10,
        "description": (
            "如果在将所有大写字符转换为小写字符、并移除所有非字母数字字符之后，短语正着读和反着读都一样，则认为它是回文串。给你一个字符串 `s`，返回 `True` 或 `False`。\n\n"
            "Return `True` if `s` is a palindrome after converting uppercase letters into lowercase and removing all non-alphanumeric characters."
        ),
        "examples": [
            {"input": 's = "A man, a plan, a canal: Panama"', "output": "True"},
            {"input": 's = "race a car"', "output": "False"},
        ],
        "hints": [
            "用左右双指针跳过非 `isalnum()` 字符，并比较 `.lower()` 是否相等，空间复杂度 O(1)。",
        ],
        "starter_code": (
            "def is_palindrome(s: str) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_palindrome(s: str) -> bool:\n"
            "    l, r = 0, len(s) - 1\n"
            "    while l < r:\n"
            "        while l < r and not s[l].isalnum():\n"
            "            l += 1\n"
            "        while l < r and not s[r].isalnum():\n"
            "            r -= 1\n"
            "        if s[l].lower() != s[r].lower():\n"
            "            return False\n"
            "        l += 1\n"
            "        r -= 1\n"
            "    return True\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "面试推荐 O(1) 原地双指针写法，而不是额外过滤构造新字符串。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "is_palindrome", "args": ["A man, a plan, a canal: Panama"], "expected": True},
            {"kind": "function", "fn_name": "is_palindrome", "args": ["race a car"], "expected": False},
            {"kind": "function", "fn_name": "is_palindrome", "args": [" "], "expected": True},
        ],
    },
    {
        "id": "w5-palindromic-substrings",
        "track": "studyplan",
        "week": 5,
        "order": 7,
        "is_bonus": False,
        "category": "String",
        "title": "Palindromic Substrings",
        "title_zh": "回文子串计数",
        "difficulty": "Medium",
        "source": "LeetCode #647 • Week 5 String",
        "leetcode_url": "https://leetcode.com/problems/palindromic-substrings/",
        "tags": ["Two Pointers", "String", "DP"],
        "estimated_mins": 14,
        "description": (
            "给你一个字符串 `s`，请你统计并返回这个字符串中 **回文子串** 的数目（具有不同开始位置或结束位置的子串，即使内容相同也计为不同）。\n\n"
            "Given a string `s`, return the number of palindromic substrings in it."
        ),
        "examples": [
            {"input": 's = "abc"', "output": "3", "explanation": '"a", "b", "c"'},
            {"input": 's = "aaa"', "output": "6", "explanation": '"a","a","a","aa","aa","aaa"'},
        ],
        "hints": [
            "中心扩展法：枚举每个中心 `(i, i)`（奇数长度）和 `(i, i+1)`（偶数长度），向两边扩展，每成功一次计数 +1。",
        ],
        "starter_code": (
            "def count_substrings(s: str) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def count_substrings(s: str) -> int:\n"
            "    def expand(l: int, r: int) -> int:\n"
            "        cnt = 0\n"
            "        while l >= 0 and r < len(s) and s[l] == s[r]:\n"
            "            cnt += 1\n"
            "            l -= 1\n"
            "            r += 1\n"
            "        return cnt\n"
            "    ans = 0\n"
            "    for i in range(len(s)):\n"
            "        ans += expand(i, i) + expand(i, i + 1)\n"
            "    return ans\n"
        ),
        "complexity": {
            "time": "O(n²)",
            "space": "O(1)",
            "notes": "中心扩展比二维 DP 省去 O(n²) 空间，且代码非常简洁。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "count_substrings", "args": ["abc"], "expected": 3},
            {"kind": "function", "fn_name": "count_substrings", "args": ["aaa"], "expected": 6},
            {"kind": "function", "fn_name": "count_substrings", "args": ["abba"], "expected": 6},
        ],
    },
    {
        "id": "w5-odd-even-linked-list",
        "track": "studyplan",
        "week": 5,
        "order": 8,
        "is_bonus": True,
        "category": "String",
        "title": "Odd Even Linked List",
        "title_zh": "奇偶链表",
        "difficulty": "Medium",
        "source": "LeetCode #328 • Week 5 Bonus",
        "leetcode_url": "https://leetcode.com/problems/odd-even-linked-list/",
        "tags": ["Linked List", "Bonus"],
        "estimated_mins": 14,
        "description": (
            "给定单链表的头节点 `head`，将所有 **索引为奇数** 的节点和 **索引为偶数** 的节点分别组合在一起，然后返回重新排序的链表（第一个节点索引为 1，要求 O(1) 额外空间、O(n) 时间）。\n\n"
            "Group all nodes with odd indices together followed by the nodes with even indices."
        ),
        "examples": [
            {"input": "head = [1,2,3,4,5]", "output": "[1,3,5,2,4]"},
            {"input": "head = [2,1,3,5,6,4,7]", "output": "[2,3,6,7,1,5,4]"},
        ],
        "hints": [
            "维护 `odd`、`even` 和 `even_head = head.next`，交替连接 `odd.next = even.next` 与 `even.next = odd.next`，最后 `odd.next = even_head`。",
        ],
        "starter_code": (
            "def odd_even_list(head: ListNode | None) -> ListNode | None:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def odd_even_list(head: ListNode | None) -> ListNode | None:\n"
            "    if not head or not head.next:\n"
            "        return head\n"
            "    odd, even = head, head.next\n"
            "    even_head = even\n"
            "    while even and even.next:\n"
            "        odd.next = even.next\n"
            "        odd = odd.next\n"
            "        even.next = odd.next\n"
            "        even = even.next\n"
            "    odd.next = even_head\n"
            "    return head\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "注意是按 **节点位置奇偶** 分组，不是按节点值 `val` 奇偶分组。",
        },
        "test_cases": [
            {"kind": "linked_list", "fn_name": "odd_even_list", "args": [[1, 2, 3, 4, 5]], "expected": [1, 3, 5, 2, 4]},
            {"kind": "linked_list", "fn_name": "odd_even_list", "args": [[2, 1, 3, 5, 6, 4, 7]], "expected": [2, 3, 6, 7, 1, 5, 4]},
            {"kind": "linked_list", "fn_name": "odd_even_list", "args": [[]], "expected": []},
        ],
    },

    # ==================== WEEK 6 ====================
    {
        "id": "w6-char-replacement",
        "track": "studyplan",
        "week": 6,
        "order": 2,
        "is_bonus": False,
        "category": "String + Trees",
        "title": "Longest Repeating Character Replacement",
        "title_zh": "替换后的最长重复字符",
        "difficulty": "Medium",
        "source": "LeetCode #424 • Week 6 String + Trees",
        "leetcode_url": "https://leetcode.com/problems/longest-repeating-character-replacement/",
        "tags": ["Sliding Window", "Hash Map", "String"],
        "estimated_mins": 18,
        "description": (
            "给你一个字符串 `s` 和一个整数 `k`。你可以选择字符串中的任一字符将其更改为任何其他大写英文字符，该操作最多可执行 `k` 次。返回在执行上述操作后包含相同字母的最长子串的长度。\n\n"
            "Return the length of the longest substring containing the same letter after at most `k` character replacements."
        ),
        "examples": [
            {"input": 's = "ABAB", k = 2', "output": "4"},
            {"input": 's = "AABABBA", k = 1', "output": "4"},
        ],
        "hints": [
            "窗口合法条件：`window_len - max_freq <= k`，即把非最高频字符全部替换掉所需的次数不超过 `k`。",
            "经典优化：`max_freq` 只需记录历史窗口出现过的最大频率即可（因为我们只关心能否找到更大的合法窗口）。",
        ],
        "starter_code": (
            "from collections import defaultdict\n\n"
            "def character_replacement(s: str, k: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict\n\n"
            "def character_replacement(s: str, k: int) -> int:\n"
            "    counts = defaultdict(int)\n"
            "    l = 0\n"
            "    max_freq = 0\n"
            "    best = 0\n"
            "    for r, ch in enumerate(s):\n"
            "        counts[ch] += 1\n"
            "        max_freq = max(max_freq, counts[ch])\n"
            "        while (r - l + 1) - max_freq > k:\n"
            "            counts[s[l]] -= 1\n"
            "            l += 1\n"
            "        best = max(best, r - l + 1)\n"
            "    return best\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)（最多 26 个字符）",
            "notes": "不缩减 `max_freq` 依然正确，因为只有当某个新字符让 `max_freq` 变大时窗口上限才会真正突破。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "character_replacement", "args": ["ABAB", 2], "expected": 4},
            {"kind": "function", "fn_name": "character_replacement", "args": ["AABABBA", 1], "expected": 4},
            {"kind": "function", "fn_name": "character_replacement", "args": ["AAAA", 0], "expected": 4},
        ],
    },
    {
        "id": "w6-inorder-traversal",
        "track": "studyplan",
        "week": 6,
        "order": 4,
        "is_bonus": False,
        "category": "String + Trees",
        "title": "Binary Tree Inorder Traversal",
        "title_zh": "二叉树的中序遍历 (迭代+递归)",
        "difficulty": "Easy",
        "source": "LeetCode #94 • Week 6 String + Trees",
        "leetcode_url": "https://leetcode.com/problems/binary-tree-inorder-traversal/",
        "tags": ["Binary Tree", "Stack", "DFS"],
        "estimated_mins": 10,
        "description": (
            "给定二叉树的根节点 `root`，返回它的 **中序遍历**（左 → 根 → 右）结果。\n"
            "Bonus 挑战：尝试不用递归，用显式栈 **迭代** 实现！\n\n"
            "Return the inorder traversal of a binary tree's nodes' values. Bonus: solve it iteratively."
        ),
        "examples": [
            {"input": "root = [1, None, 2, 3]", "output": "[1, 3, 2]"},
        ],
        "hints": [
            "迭代中序：用指针 `cur` 一路向左压栈，遇到空再弹出栈顶记录值并转向 `cur.right`。",
        ],
        "starter_code": (
            "def inorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    # Try iterative stack approach as a bonus!\n"
            "    pass\n"
        ),
        "solution_code": (
            "def inorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    res, stack = [], []\n"
            "    cur = root\n"
            "    while cur or stack:\n"
            "        while cur:\n"
            "            stack.append(cur)\n"
            "            cur = cur.left\n"
            "        cur = stack.pop()\n"
            "        res.append(cur.val)\n"
            "        cur = cur.right\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(h)",
            "notes": "Study Plan 特别强调 Bonus：把前序/中序/后序都用迭代写一遍。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "inorder_traversal", "args": [[1, None, 2, 3]], "expected": [1, 3, 2]},
            {"kind": "tree", "fn_name": "inorder_traversal", "args": [[]], "expected": []},
            {"kind": "tree", "fn_name": "inorder_traversal", "args": [[4, 2, 6, 1, 3, 5, 7]], "expected": [1, 2, 3, 4, 5, 6, 7]},
        ],
    },
    {
        "id": "w6-preorder-traversal",
        "track": "studyplan",
        "week": 6,
        "order": 5,
        "is_bonus": False,
        "category": "String + Trees",
        "title": "Binary Tree Preorder Traversal",
        "title_zh": "二叉树的前序遍历 (迭代+递归)",
        "difficulty": "Easy",
        "source": "LeetCode #144 • Week 6 String + Trees",
        "leetcode_url": "https://leetcode.com/problems/binary-tree-preorder-traversal/",
        "tags": ["Binary Tree", "Stack", "DFS"],
        "estimated_mins": 10,
        "description": (
            "给你二叉树的根节点 `root`，返回它节点值的 **前序遍历**（根 → 左 → 右）。Bonus：用迭代栈实现。\n\n"
            "Return the preorder traversal of a binary tree's nodes' values."
        ),
        "examples": [
            {"input": "root = [1, None, 2, 3]", "output": "[1, 2, 3]"},
        ],
        "hints": [
            "迭代前序：栈初始化 `[root]`，每次弹出访问 `node.val`，然后 **先压右子树、再压左子树**（LIFO 出栈即先左后右）。",
        ],
        "starter_code": (
            "def preorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def preorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    if not root:\n"
            "        return []\n"
            "    res, stack = [], [root]\n"
            "    while stack:\n"
            "        node = stack.pop()\n"
            "        res.append(node.val)\n"
            "        if node.right:\n"
            "            stack.append(node.right)\n"
            "        if node.left:\n"
            "            stack.append(node.left)\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(h)",
            "notes": "栈压入顺序与访问顺序相反，所以先压 `right` 再压 `left`。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "preorder_traversal", "args": [[1, None, 2, 3]], "expected": [1, 2, 3]},
            {"kind": "tree", "fn_name": "preorder_traversal", "args": [[]], "expected": []},
            {"kind": "tree", "fn_name": "preorder_traversal", "args": [[1, 2, 3, 4, 5]], "expected": [1, 2, 4, 5, 3]},
        ],
    },
    {
        "id": "w6-postorder-traversal",
        "track": "studyplan",
        "week": 6,
        "order": 6,
        "is_bonus": False,
        "category": "String + Trees",
        "title": "Binary Tree Postorder Traversal",
        "title_zh": "二叉树的后序遍历 (迭代+递归)",
        "difficulty": "Easy",
        "source": "LeetCode #145 • Week 6 String + Trees",
        "leetcode_url": "https://leetcode.com/problems/binary-tree-postorder-traversal/",
        "tags": ["Binary Tree", "Stack", "DFS"],
        "estimated_mins": 12,
        "description": (
            "给你一棵二叉树的根节点 `root`，返回其节点值的 **后序遍历**（左 → 右 → 根）。Bonus：用迭代栈实现。\n\n"
            "Return the postorder traversal of a binary tree's nodes' values."
        ),
        "examples": [
            {"input": "root = [1, None, 2, 3]", "output": "[3, 2, 1]"},
        ],
        "hints": [
            "巧思法：做一遍「根 → 右 → 左」的伪前序遍历，最后将结果 `reverse()` 即为「左 → 右 → 根」！或者记录 `last_visited` 指针判断右子树是否已访问。",
        ],
        "starter_code": (
            "def postorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def postorder_traversal(root: TreeNode | None) -> list[int]:\n"
            "    if not root:\n"
            "        return []\n"
            "    res, stack = [], [root]\n"
            "    while stack:\n"
            "        node = stack.pop()\n"
            "        res.append(node.val)\n"
            "        if node.left:\n"
            "            stack.append(node.left)\n"
            "        if node.right:\n"
            "            stack.append(node.right)\n"
            "    return res[::-1]\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(h)",
            "notes": "面试也可以用 `(node, visited)` 双状态压栈统一前/中/后序迭代模板。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "postorder_traversal", "args": [[1, None, 2, 3]], "expected": [3, 2, 1]},
            {"kind": "tree", "fn_name": "postorder_traversal", "args": [[]], "expected": []},
            {"kind": "tree", "fn_name": "postorder_traversal", "args": [[1, 2, 3, 4, 5]], "expected": [4, 5, 2, 3, 1]},
        ],
    },
    {
        "id": "w6-encode-decode-strings",
        "track": "studyplan",
        "week": 6,
        "order": 7,
        "is_bonus": False,
        "category": "String + Trees",
        "title": "Encode and Decode Strings",
        "title_zh": "字符串的编码与解码",
        "difficulty": "Medium",
        "source": "LeetCode #271 / LintCode #659 • Week 6",
        "leetcode_url": "https://www.lintcode.com/problem/encode-and-decode-strings/",
        "tags": ["String", "Design"],
        "estimated_mins": 14,
        "description": (
            "设计一个算法，将字符串列表 `strs` 编码为一个字符串 `encode(strs)`，再将该字符串解码回原始的字符串列表 `decode(s)`。\n"
            "注意：字符串中可能包含任意字符（如 `#`, `:`, `,`, 空格甚至空串 `\"\"`）！\n\n"
            "Design an algorithm to encode a list of strings to a string and decode it back."
        ),
        "examples": [
            {"input": 'strs = ["lint", "code", "love", "you"]', "output": '["lint", "code", "love", "you"]'},
            {"input": 'strs = ["we", "say", ":", "yes", "3#abc"]', "output": '["we", "say", ":", "yes", "3#abc"]'},
        ],
        "hints": [
            "不能只用单一分隔符，因为字符串内容本身可能包含该分隔符。",
            "经典长度前缀协议 (Length-Prefix Framing)：每个字符串编码为 `f\"{len(s)}#{s}\"`！解码时先读到 `#` 拿到长度 `L`，再直接切片取后面 `L` 个字符。",
        ],
        "starter_code": (
            "class Codec:\n"
            "    def encode(self, strs: list[str]) -> str:\n"
            "        # Write your solution here\n"
            "        pass\n\n"
            "    def decode(self, s: str) -> list[str]:\n"
            "        # Write your solution here\n"
            "        pass\n"
        ),
        "solution_code": (
            "class Codec:\n"
            "    def encode(self, strs: list[str]) -> str:\n"
            "        return ''.join(f'{len(s)}#{s}' for s in strs)\n\n"
            "    def decode(self, s: str) -> list[str]:\n"
            "        res = []\n"
            "        i = 0\n"
            "        while i < len(s):\n"
            "            j = s.index('#', i)\n"
            "            length = int(s[i:j])\n"
            "            start = j + 1\n"
            "            res.append(s[start:start + length])\n"
            "            i = start + length\n"
            "        return res\n"
        ),
        "complexity": {
            "time": "O(N)（N 为所有字符总长）",
            "space": "O(N)",
            "notes": "长度前缀法是真实网络协议（HTTP/Redis RESP/gRPC）通用的无歧义序列化方式。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Standard + special chars",
                "input_text": 'strs = ["we", "say", ":", "yes", "3#abc", ""]',
                "expected_text": '["we", "say", ":", "yes", "3#abc", ""]',
                "test_code": (
                    "c = Codec()\n"
                    "inp = ['we', 'say', ':', 'yes', '3#abc', '']\n"
                    "enc = c.encode(inp)\n"
                    "out = c.decode(enc)\n"
                    "actual_str = repr(out)\n"
                    "expected_str = repr(inp)\n"
                    "passed = isinstance(enc, str) and (out == inp)\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Empty list",
                "input_text": "strs = []",
                "expected_text": "[]",
                "test_code": (
                    "c = Codec()\n"
                    "out = c.decode(c.encode([]))\n"
                    "actual_str = repr(out)\n"
                    "expected_str = '[]'\n"
                    "passed = (out == [])\n"
                ),
            },
        ],
    },
    {
        "id": "w6-find-duplicate",
        "track": "studyplan",
        "week": 6,
        "order": 9,
        "is_bonus": True,
        "category": "String + Trees",
        "title": "Find the Duplicate Number",
        "title_zh": "寻找重复数 (Floyd 判圈)",
        "difficulty": "Medium",
        "source": "LeetCode #287 • Week 6 Bonus",
        "leetcode_url": "https://leetcode.com/problems/find-the-duplicate-number/",
        "tags": ["Two Pointers", "Cycle Detection", "Bonus"],
        "estimated_mins": 16,
        "description": (
            "给定一个包含 `n + 1` 个整数的数组 `nums`，其数字都在 `[1, n]` 范围内，可知至少存在一个重复的整数。假设 **只有一个重复的整数**，返回这个重复的数（要求不修改原数组，只用 O(1) 额外空间）。\n\n"
            "Find the single duplicate number in `nums` without modifying the array and using O(1) extra space."
        ),
        "examples": [
            {"input": "nums = [1,3,4,2,2]", "output": "2"},
            {"input": "nums = [3,1,3,4,2]", "output": "3"},
        ],
        "hints": [
            "把 `i -> nums[i]` 看作链表指针！因为有重复值且下标 `0` 无人指向，图必然形成一个「带环链表」，环入口就是重复数字。",
            "使用 Floyd 快慢指针：第一阶段找相遇点；第二阶段一个放回 `0`，同步每次走一步再次相遇即环入口。",
        ],
        "starter_code": (
            "def find_duplicate(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def find_duplicate(nums: list[int]) -> int:\n"
            "    slow = fast = 0\n"
            "    while True:\n"
            "        slow = nums[slow]\n"
            "        fast = nums[nums[fast]]\n"
            "        if slow == fast:\n"
            "            break\n"
            "    slow2 = 0\n"
            "    while slow != slow2:\n"
            "        slow = nums[slow]\n"
            "        slow2 = nums[slow2]\n"
            "    return slow\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(1)",
            "notes": "Floyd 判圈算法将数组转化为隐式链表，满足只读 + O(1) 空间全部限制。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "find_duplicate", "args": [[1, 3, 4, 2, 2]], "expected": 2},
            {"kind": "function", "fn_name": "find_duplicate", "args": [[3, 1, 3, 4, 2]], "expected": 3},
            {"kind": "function", "fn_name": "find_duplicate", "args": [[3, 3, 3, 3, 3]], "expected": 3},
        ],
    },

    # ==================== WEEK 7 ====================
    {
        "id": "w7-same-tree",
        "track": "studyplan",
        "week": 7,
        "order": 1,
        "is_bonus": False,
        "category": "Trees",
        "title": "Same Tree",
        "title_zh": "相同的树",
        "difficulty": "Easy",
        "source": "LeetCode #100 • Week 7 Trees",
        "leetcode_url": "https://leetcode.com/problems/same-tree/",
        "tags": ["Binary Tree", "Recursion", "DFS"],
        "estimated_mins": 8,
        "description": (
            "给你两棵二叉树的根节点 `p` 和 `q`，编写一个函数来检验这两棵树是否相同（结构相同且节点具有相同的值）。\n\n"
            "Given the roots of two binary trees `p` and `q`, check if they are structurally identical with the same node values."
        ),
        "examples": [
            {"input": "p = [1,2,3], q = [1,2,3]", "output": "True"},
            {"input": "p = [1,2], q = [1,None,2]", "output": "False"},
        ],
        "hints": [
            "两节点都空返回 `True`；只有一个空或值不等返回 `False`；否则递归对比左子树与右子树。",
        ],
        "starter_code": (
            "def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_same_tree(p: TreeNode | None, q: TreeNode | None) -> bool:\n"
            "    if not p and not q:\n"
            "        return True\n"
            "    if not p or not q or p.val != q.val:\n"
            "        return False\n"
            "    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(h)",
            "notes": "也是 Subtree of Another Tree 的直接子程序。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "is_same_tree", "args": [[1, 2, 3], [1, 2, 3]], "expected": True},
            {"kind": "tree", "fn_name": "is_same_tree", "args": [[1, 2], [1, None, 2]], "expected": False},
            {"kind": "tree", "fn_name": "is_same_tree", "args": [[], []], "expected": True},
        ],
    },
    {
        "id": "w7-max-path-sum",
        "track": "studyplan",
        "week": 7,
        "order": 3,
        "is_bonus": False,
        "category": "Trees",
        "title": "Binary Tree Maximum Path Sum",
        "title_zh": "二叉树中的最大路径和",
        "difficulty": "Hard",
        "source": "LeetCode #124 • Week 7 Trees",
        "leetcode_url": "https://leetcode.com/problems/binary-tree-maximum-path-sum/",
        "tags": ["Binary Tree", "DFS", "DP"],
        "estimated_mins": 22,
        "description": (
            "路径被定义为一条从树中任意节点出发，沿父节点-子节点连接，达到任意节点的序列（同一节点最多经过一次，至少包含一个节点）。\n"
            "给你一个二叉树的根节点 `root`，返回其 **最大路径和**。\n\n"
            "Return the maximum path sum of any non-empty path in a binary tree."
        ),
        "examples": [
            {"input": "root = [1, 2, 3]", "output": "6"},
            {"input": "root = [-10, 9, 20, None, None, 15, 7]", "output": "42", "explanation": "15 -> 20 -> 7 = 42"},
        ],
        "hints": [
            "区分两个量：1) 以当前节点为「拐点」连接左右子树的总路径和 `node.val + left_gain + right_gain`（用来更新全局 `best`）；2) 向上层父节点提供的单边最大贡献 `node.val + max(left_gain, right_gain)`（负贡献与 0 取 max 截断）。",
        ],
        "starter_code": (
            "def max_path_sum(root: TreeNode | None) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_path_sum(root: TreeNode | None) -> int:\n"
            "    best = float('-inf')\n"
            "    def dfs(node: TreeNode | None) -> int:\n"
            "        nonlocal best\n"
            "        if not node:\n"
            "            return 0\n"
            "        left = max(0, dfs(node.left))\n"
            "        right = max(0, dfs(node.right))\n"
            "        best = max(best, node.val + left + right)\n"
            "        return node.val + max(left, right)\n"
            "    dfs(root)\n"
            "    return int(best)\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(h)",
            "notes": "树形 DP 经典代表：全局答案在拐点更新，函数返回值只能选单侧分支向上延伸。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "max_path_sum", "args": [[1, 2, 3]], "expected": 6},
            {"kind": "tree", "fn_name": "max_path_sum", "args": [[-10, 9, 20, None, None, 15, 7]], "expected": 42},
            {"kind": "tree", "fn_name": "max_path_sum", "args": [[-3]], "expected": -3},
        ],
    },
    {
        "id": "w7-subtree-of-tree",
        "track": "studyplan",
        "week": 7,
        "order": 6,
        "is_bonus": False,
        "category": "Trees",
        "title": "Subtree of Another Tree",
        "title_zh": "另一棵树的子树",
        "difficulty": "Easy",
        "source": "LeetCode #572 • Week 7 Trees",
        "leetcode_url": "https://leetcode.com/problems/subtree-of-another-tree/",
        "tags": ["Binary Tree", "DFS"],
        "estimated_mins": 12,
        "description": (
            "给你两棵二叉树 `root` 和 `sub_root`。检验 `root` 中是否包含和 `sub_root` 具有相同结构和节点值的子树。\n\n"
            "Return `True` if there is a subtree of `root` with the same structure and node values as `sub_root`."
        ),
        "examples": [
            {"input": "root = [3,4,5,1,2], sub_root = [4,1,2]", "output": "True"},
            {"input": "root = [3,4,5,1,2,None,None,None,None,0], sub_root = [4,1,2]", "output": "False"},
        ],
        "hints": [
            "遍历 `root` 的每个节点，对每个节点调用 `is_same_tree(node, sub_root)`。",
        ],
        "starter_code": (
            "def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_subtree(root: TreeNode | None, sub_root: TreeNode | None) -> bool:\n"
            "    if not sub_root:\n"
            "        return True\n"
            "    if not root:\n"
            "        return False\n"
            "    def same(a: TreeNode | None, b: TreeNode | None) -> bool:\n"
            "        if not a and not b:\n"
            "            return True\n"
            "        if not a or not b or a.val != b.val:\n"
            "            return False\n"
            "        return same(a.left, b.left) and same(a.right, b.right)\n"
            "    return same(root, sub_root) or is_subtree(root.left, sub_root) or is_subtree(root.right, sub_root)\n"
        ),
        "complexity": {
            "time": "O(|root| · |sub_root|)",
            "space": "O(h)",
            "notes": "进阶可用前序序列化（加分隔符和空节点标记）+ KMP/Z-function 做到线性 O(m + n)。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "is_subtree", "args": [[3, 4, 5, 1, 2], [4, 1, 2]], "expected": True},
            {"kind": "tree", "fn_name": "is_subtree", "args": [[3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]], "expected": False},
        ],
    },

    # ==================== WEEK 8 ====================
    {
        "id": "w8-build-tree-pre-in",
        "track": "studyplan",
        "week": 8,
        "order": 1,
        "is_bonus": False,
        "category": "Trees",
        "title": "Construct Binary Tree from Preorder and Inorder Traversal",
        "title_zh": "从前序与中序遍历序列构造二叉树",
        "difficulty": "Medium",
        "source": "LeetCode #105 • Week 8 Trees",
        "leetcode_url": "https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/",
        "tags": ["Binary Tree", "Divide and Conquer", "Hash Map"],
        "estimated_mins": 18,
        "description": (
            "给定两个整数数组 `preorder` 和 `inorder`（无重复元素），构造并返回这棵二叉树。\n\n"
            "Construct the binary tree from its `preorder` and `inorder` traversal arrays."
        ),
        "examples": [
            {"input": "preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]", "output": "[3,9,20,None,None,15,7]"},
        ],
        "hints": [
            "`preorder` 的首元素一定是当前子树的根节点；用哈希表记录 `inorder` 每个值对应的下标，可在 O(1) 内切分左子树和右子树的大小。",
        ],
        "starter_code": (
            "def build_tree_pre_in(preorder: list[int], inorder: list[int]) -> TreeNode | None:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def build_tree_pre_in(preorder: list[int], inorder: list[int]) -> TreeNode | None:\n"
            "    idx_map = {val: i for i, val in enumerate(inorder)}\n"
            "    pre_idx = 0\n"
            "    def helper(l: int, r: int) -> TreeNode | None:\n"
            "        nonlocal pre_idx\n"
            "        if l > r:\n"
            "            return None\n"
            "        root_val = preorder[pre_idx]\n"
            "        pre_idx += 1\n"
            "        root = TreeNode(root_val)\n"
            "        mid = idx_map[root_val]\n"
            "        root.left = helper(l, mid - 1)\n"
            "        root.right = helper(mid + 1, r)\n"
            "        return root\n"
            "    return helper(0, len(inorder) - 1)\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "传左右下标指针而不是切片数组，避免 O(n²) 拷贝；且注意先递归构建左子树再构建右子树，配合递增 `pre_idx`。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "name": "Standard 5-node tree",
                "input_text": "preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]",
                "expected_text": "[3, 9, 20, None, None, 15, 7]",
                "test_code": (
                    "t = build_tree_pre_in([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])\n"
                    "out = tree_to_list(t)\n"
                    "actual_str = str(out)\n"
                    "expected_str = '[3, 9, 20, None, None, 15, 7]'\n"
                    "passed = (out == [3, 9, 20, None, None, 15, 7])\n"
                ),
            },
            {
                "kind": "custom",
                "name": "Single node [-1]",
                "input_text": "preorder = [-1], inorder = [-1]",
                "expected_text": "[-1]",
                "test_code": (
                    "t = build_tree_pre_in([-1], [-1])\n"
                    "out = tree_to_list(t)\n"
                    "actual_str = str(out)\n"
                    "expected_str = '[-1]'\n"
                    "passed = (out == [-1])\n"
                ),
            },
        ],
    },
    {
        "id": "w8-kth-smallest-bst",
        "track": "studyplan",
        "week": 8,
        "order": 3,
        "is_bonus": False,
        "category": "Trees",
        "title": "Kth Smallest Element in a BST",
        "title_zh": "二叉搜索树中第 K 小的元素",
        "difficulty": "Medium",
        "source": "LeetCode #230 • Week 8 Trees",
        "leetcode_url": "https://leetcode.com/problems/kth-smallest-element-in-a-bst/",
        "tags": ["BST", "Stack", "Inorder"],
        "estimated_mins": 12,
        "description": (
            "给定一个二叉搜索树的根节点 `root` 和整数 `k`（1-indexed），返回其中第 `k` 小的元素。\n\n"
            "Given the `root` of a binary search tree and an integer `k`, return the `k`th smallest value."
        ),
        "examples": [
            {"input": "root = [3,1,4,None,2], k = 1", "output": "1"},
            {"input": "root = [5,3,6,2,4,None,None,1], k = 3", "output": "3"},
        ],
        "hints": [
            "BST 的中序遍历是严格递增序列！用迭代栈中序遍历，弹栈第 `k` 次直接返回即可提前结束。",
        ],
        "starter_code": (
            "def kth_smallest(root: TreeNode | None, k: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def kth_smallest(root: TreeNode | None, k: int) -> int:\n"
            "    stack = []\n"
            "    cur = root\n"
            "    while cur or stack:\n"
            "        while cur:\n"
            "            stack.append(cur)\n"
            "            cur = cur.left\n"
            "        cur = stack.pop()\n"
            "        k -= 1\n"
            "        if k == 0:\n"
            "            return cur.val\n"
            "        cur = cur.right\n"
            "    return -1\n"
        ),
        "complexity": {
            "time": "O(h + k)",
            "space": "O(h)",
            "notes": "Follow-up：如果 BST 频繁插入/删除并频繁查询第 k 小，可在每个节点维护 `left_size` 做到 O(h) 查询。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "kth_smallest", "args": [[3, 1, 4, None, 2], 1], "expected": 1},
            {"kind": "tree", "fn_name": "kth_smallest", "args": [[5, 3, 6, 2, 4, None, None, 1], 3], "expected": 3},
        ],
    },
    {
        "id": "w8-lca-bst",
        "track": "studyplan",
        "week": 8,
        "order": 4,
        "is_bonus": False,
        "category": "Trees",
        "title": "Lowest Common Ancestor of a BST",
        "title_zh": "二叉搜索树的最近公共祖先",
        "difficulty": "Medium",
        "source": "LeetCode #235 • Week 8 Trees",
        "leetcode_url": "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/",
        "tags": ["BST", "Tree"],
        "estimated_mins": 10,
        "description": (
            "给定一个 **二叉搜索树 (BST)** 的根节点 `root` 以及两个存在的值 `p_val` 和 `q_val`，返回它们最近公共祖先节点的值。\n\n"
            "Find the lowest common ancestor (LCA) value of two given values `p_val` and `q_val` in a BST."
        ),
        "examples": [
            {"input": "root = [6,2,8,0,4,7,9,None,None,3,5], p_val = 2, q_val = 8", "output": "6"},
            {"input": "root = [6,2,8,0,4,7,9,None,None,3,5], p_val = 2, q_val = 4", "output": "2"},
        ],
        "hints": [
            "利用 BST 性质：如果 `p_val` 和 `q_val` 都小于 `cur.val` 就向左走；都大于就向右走；否则 `cur` 就是分叉点即 LCA！",
        ],
        "starter_code": (
            "def lowest_common_ancestor_bst(root: TreeNode | None, p_val: int, q_val: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def lowest_common_ancestor_bst(root: TreeNode | None, p_val: int, q_val: int) -> int:\n"
            "    cur = root\n"
            "    while cur:\n"
            "        if p_val < cur.val and q_val < cur.val:\n"
            "            cur = cur.left\n"
            "        elif p_val > cur.val and q_val > cur.val:\n"
            "            cur = cur.right\n"
            "        else:\n"
            "            return cur.val\n"
            "    return -1\n"
        ),
        "complexity": {
            "time": "O(h)",
            "space": "O(1)",
            "notes": "与普通二叉树 LCA（O(n)）不同，BST 只需沿单一路径往下走即可，迭代 O(1) 空间。",
        },
        "test_cases": [
            {"kind": "tree", "fn_name": "lowest_common_ancestor_bst", "args": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8], "expected": 6},
            {"kind": "tree", "fn_name": "lowest_common_ancestor_bst", "args": [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4], "expected": 2},
        ],
    },
    {
        "id": "w8-word-dictionary",
        "track": "studyplan",
        "week": 8,
        "order": 6,
        "is_bonus": False,
        "category": "Trees",
        "title": "Design Add and Search Words Data Structure",
        "title_zh": "添加与搜索单词（支持通配符 . ）",
        "difficulty": "Medium",
        "source": "LeetCode #211 • Week 8 Trees",
        "leetcode_url": "https://leetcode.com/problems/design-add-and-search-words-data-structure/",
        "tags": ["Trie", "DFS", "Design"],
        "estimated_mins": 18,
        "description": (
            "设计一个数据结构 `WordDictionary`，支持：\n"
            "- `addWord(word)`：向数据结构中添加单词；\n"
            "- `search(word)`：若存在匹配 `word` 的单词则返回 `True`，其中 `'.'` 可以匹配任意一个字母。\n\n"
            "Design a data structure that supports adding new words and finding if a string matches any previously added string (where `'.'` matches any letter)."
        ),
        "examples": [
            {"input": 'addWord("bad"), addWord("dad"), search("pad"), search("bad"), search(".ad"), search("b..")', "output": "[False, True, True, True]"},
        ],
        "hints": [
            "在标准 Trie 基础上，`search` 遇到 `'.'` 时用 DFS 尝试当前节点的所有子节点即可。",
        ],
        "starter_code": (
            "class WordDictionary:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def addWord(self, word: str) -> None:\n"
            "        pass\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class WordDictionary:\n"
            "    def __init__(self):\n"
            "        self.root = {}\n\n"
            "    def addWord(self, word: str) -> None:\n"
            "        node = self.root\n"
            "        for ch in word:\n"
            "            node = node.setdefault(ch, {})\n"
            "        node['#'] = True\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        def dfs(idx: int, node: dict) -> bool:\n"
            "            if idx == len(word):\n"
            "                return '#' in node\n"
            "            ch = word[idx]\n"
            "            if ch == '.':\n"
            "                return any(dfs(idx + 1, child) for k, child in node.items() if k != '#')\n"
            "            if ch not in node:\n"
            "                return False\n"
            "            return dfs(idx + 1, node[ch])\n"
            "        return dfs(0, self.root)\n"
        ),
        "complexity": {
            "time": "addWord O(L)；search 无通配符 O(L)，最坏 O(26^L)",
            "space": "O(总字符数)",
            "notes": "用嵌套 dict + `'#'` 作为结束哨兵，Python 实现极简。",
        },
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "WordDictionary",
                "ops": ["WordDictionary", "addWord", "addWord", "addWord", "search", "search", "search", "search"],
                "args": [[], ["bad"], ["dad"], ["mad"], ["pad"], ["bad"], [".ad"], ["b.."]],
                "expected": [None, None, None, None, False, True, True, True],
            },
        ],
    },
    {
        "id": "w8-university-career-fair",
        "track": "studyplan",
        "week": 8,
        "order": 7,
        "is_bonus": True,
        "category": "Trees",
        "title": "University Career Fair",
        "title_zh": "校园招聘会最大宣讲场次",
        "difficulty": "Medium",
        "source": "HackerRank / OA • Week 8 Bonus",
        "leetcode_url": "https://cdn.discordapp.com/attachments/758353765174083595/840082064090595388/cHg7Bod.png",
        "tags": ["Intervals", "Greedy", "OA", "Bonus"],
        "estimated_mins": 14,
        "description": (
            "某大学举办校园招聘会，共有 `n` 家公司想要举办宣讲。给出两个长度相等的数组 `arrival` 和 `duration`，第 `i` 家公司的宣讲时间段为 `[arrival[i], arrival[i] + duration[i]]`。\n"
            "同一时间只能有一家公司在舞台上宣讲（前一家结束时刻等于下一家开始时刻是允许的）。返回 **最多可以举办多少场** 宣讲。\n\n"
            "Given `arrival` and `duration` arrays, return the maximum number of non-overlapping promotional events that can be scheduled."
        ),
        "examples": [
            {"input": "arrival = [1, 3, 3, 5, 7], duration = [2, 2, 1, 2, 1]", "output": "4", "explanation": "可安排 [1,3], [3,4], [5,7], [7,8] 共 4 场"},
        ],
        "hints": [
            "转化为区间 `(start, start + duration)`，按结束时间升序贪心选取即可！",
        ],
        "starter_code": (
            "def max_events(arrival: list[int], duration: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_events(arrival: list[int], duration: list[int]) -> int:\n"
            "    intervals = sorted((a, a + d) for a, d in zip(arrival, duration))\n"
            "    intervals.sort(key=lambda x: x[1])\n"
            "    count = 0\n"
            "    cur_end = float('-inf')\n"
            "    for s, e in intervals:\n"
            "        if s >= cur_end:\n"
            "            count += 1\n"
            "            cur_end = e\n"
            "    return count\n"
        ),
        "complexity": {
            "time": "O(n log n)",
            "space": "O(n)",
            "notes": "与 Week 3 Non-overlapping Intervals 同源，典型 OA 高频区间贪心。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "max_events", "args": [[1, 3, 3, 5, 7], [2, 2, 1, 2, 1]], "expected": 4},
            {"kind": "function", "fn_name": "max_events", "args": [[1, 3, 5], [2, 2, 2]], "expected": 3},
            {"kind": "function", "fn_name": "max_events", "args": [[1, 1, 1], [5, 2, 3]], "expected": 1},
        ],
    },
]
