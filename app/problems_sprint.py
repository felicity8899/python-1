from typing import Any, Dict, List

DAYS_META: List[Dict[str, Any]] = [
    {
        "day": 1,
        "title": "Arrays, Hashing & Dict/Set Mastery",
        "title_zh": "Day 1 · 数组、哈希表与集合高频模板",
        "focus": "O(1) lookup with dict/set, frequency counting (Counter), grouping keys, sequence detection.",
        "trend_note": "Reddit r/dataengineering & r/leetcode 2026: Dict/Set 是 Python 面试出现率最高的基础工具（Meta/Amazon/Startups 必考）。",
    },
    {
        "day": 2,
        "title": "Two Pointers & Sliding Window",
        "title_zh": "Day 2 · 双指针与滑动窗口",
        "focus": "Sorted two pointers, shrinking/expanding window invariants, substring matching.",
        "trend_note": "LeetCode 75 / Top 150 核心高频：处理字符串子串、连续区间最值与去重。",
    },
    {
        "day": 3,
        "title": "Stacks, Queues & Expression Parsing",
        "title_zh": "Day 3 · 栈、单调栈与表达式解析",
        "focus": "Bracket matching, monotonic stack (next greater element), parser without eval(), O(1) MinStack.",
        "trend_note": "Apple 2026 高频榜单中 Basic Calculator II (62.5%) 与括号匹配极常出现。",
    },
    {
        "day": 4,
        "title": "Intervals, Custom Sorting & Binary Search",
        "title_zh": "Day 4 · 区间合并、自定义排序与二分答案",
        "focus": "Sorting with lambda key, merging overlapping intervals, sweep-line/heap rooms, binary search on answer space.",
        "trend_note": "Apple Jan 2026 高频：Merge Intervals (62.5%), Meeting Rooms II (75%), Minimum Speed (62.5%)；Reddit 强调考 sorted(..., key=...) 与 bisect。",
    },
    {
        "day": 5,
        "title": "Linked Lists & Stateful OOP Class Design",
        "title_zh": "Day 5 · 链表与面向对象系统设计 (高频 100%)",
        "focus": "Pointer reversal, dummy node merge, OrderedDict/DLL LRU Cache, Binary Search TimeMap.",
        "trend_note": "Apple Jan 2026 榜首：LRU Cache (100% 频率)、Reverse Linked List (87.5%)、Time Based Key-Value Store (75%)。",
    },
    {
        "day": 6,
        "title": "Binary Trees, BST & Recursion (BFS/DFS)",
        "title_zh": "Day 6 · 二叉树、BST 与递归/层序遍历",
        "focus": "DFS recursion return patterns, deque BFS level traversal, BST bounds validation, LCA, Serialization.",
        "trend_note": "Serialize & Deserialize Binary Tree 与 LCA 是 FAANG 考察递归与编码清晰度的试金石。",
    },
    {
        "day": 7,
        "title": "Graphs, Topological Sort & Heaps",
        "title_zh": "Day 7 · 图论 BFS/DFS、拓扑排序与优先队列",
        "focus": "Grid flood-fill, Kahn's BFS topological sort (cycle detection), heapq Top-K & k-way merge.",
        "trend_note": "Course Schedule I/II 在 2026 频率高达 87.5%，heapq 是 Reddit 提到最常考的内置模块之一。",
    },
    {
        "day": 8,
        "title": "Dynamic Programming & Backtracking",
        "title_zh": "Day 8 · 动态规划与回溯模板",
        "focus": "Kadane's max subarray, 1D DP state transition, unbounded knapsack (Coin Change), backtracking subsets.",
        "trend_note": "Maximum Subarray (87.5%) 与 Coin Change / House Robber 覆盖 80% 面试 DP 题型。",
    },
    {
        "day": 9,
        "title": "Pythonic Data Engineering & Stats Coding",
        "title_zh": "Day 9 · Python 实战：无 Pandas 数据聚合、设计与统计函数",
        "focus": "Nested dict ETL without Pandas, Rate Limiter, Generator/Comprehension pipelines, Bootstrap/Moving stats.",
        "trend_note": "Reddit r/datascience & r/dataengineering 2026 实测：非 LeetCode 轮常考纯 Python 日志聚合、统计函数实现与 OOP 重构。",
    },
    {
        "day": 10,
        "title": "Mock Interview, Trie & Bug-Hunt Review",
        "title_zh": "Day 10 · 终极模考：前缀树、Code Review 找错与综合冲刺",
        "focus": "Prefix Trie search, Product Except Self, debugging subtle Python pitfalls (mutable defaults, shallow copy, off-by-one).",
        "trend_note": "Microsoft/Startups 2026 新增 Code Review & Debugging 环节！检验 10 天全部掌握程度。",
    },
    {
        "day": 11,
        "title": "Classic Interview Warm-Ups",
        "title_zh": "Day 11 · 经典热身题：面试必背 Easy 模板",
        "focus": "One-pass min-price scan, 1D DP Fibonacci, Counter anagram check, Floyd cycle detection, tree recursion (depth & invert).",
        "trend_note": "LeetCode Top 100 必背：Best Time to Buy and Sell Stock、Climbing Stairs、Invert Tree 是面试官最爱用的开场题。",
    },
    {
        "day": 12,
        "title": "Classic Medium Core",
        "title_zh": "Day 12 · 经典中档核心：Medium 必练六题",
        "focus": "Dummy-node linked-list math, expand-around-center palindromes, two-pointer/monotonic-stack water trapping, DP word break, multi-source BFS, greedy reach.",
        "trend_note": "Trapping Rain Water、Word Break、Rotting Oranges 是 Meta/Google/Amazon 2026 高频 Medium，覆盖链表、字符串、DP 与 BFS 四大类。",
    },
]

SPRINT_PROBLEMS: List[Dict[str, Any]] = [
    # ==================== DAY 1 ====================
    {
        "id": "d1-two-sum",
        "track": "sprint",
        "day": 1,
        "order": 1,
        "category": "Arrays & Hashing",
        "title": "Two Sum",
        "title_zh": "两数之和",
        "difficulty": "Easy",
        "source": "LeetCode #1 • 必考基础",
        "tags": ["Hash Map", "Array"],
        "estimated_mins": 10,
        "description": (
            "给定整数数组 `nums` 和目标值 `target`，请你在数组中找出 **和为目标值** 的那两个整数，并返回它们的数组下标（顺序不限，保证唯一解）。\n\n"
            "Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to `target`.\n"
            "要求时间复杂度优于 O(n²)。"
        ),
        "examples": [
            {"input": "nums = [2, 7, 11, 15], target = 9", "output": "[0, 1]", "explanation": "nums[0] + nums[1] == 9"},
            {"input": "nums = [3, 2, 4], target = 6", "output": "[1, 2]", "explanation": "不可重复使用同一元素"},
        ],
        "hints": [
            "遍历数组时，对于当前数字 x，你需要找的互补数是 target - x。",
            "用 dict `seen` 记录 `{数值: 下标}`，先查 `target - x` 是否在 `seen` 中，再把 `x` 存入 `seen`。",
        ],
        "starter_code": (
            "def two_sum(nums: list[int], target: int) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def two_sum(nums: list[int], target: int) -> list[int]:\n"
            "    seen = {}\n"
            "    for i, x in enumerate(nums):\n"
            "        comp = target - x\n"
            "        if comp in seen:\n"
            "            return [seen[comp], i]\n"
            "        seen[x] = i\n"
            "    return []\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "一次遍历哈希表。Follow-up：如果数组已排序，用双指针可将空间降为 O(1)。",
        },
        "test_cases": [
            {"kind": "unordered_list", "fn_name": "two_sum", "args": [[2, 7, 11, 15], 9], "expected": [0, 1]},
            {"kind": "unordered_list", "fn_name": "two_sum", "args": [[3, 2, 4], 6], "expected": [1, 2]},
            {"kind": "unordered_list", "fn_name": "two_sum", "args": [[3, 3], 6], "expected": [0, 1]},
            {"kind": "unordered_list", "fn_name": "two_sum", "args": [[-1, -2, -3, -4, -5], -8], "expected": [2, 4]},
        ],
    },
    {
        "id": "d1-group-anagrams",
        "track": "sprint",
        "day": 1,
        "order": 2,
        "category": "Arrays & Hashing",
        "title": "Group Anagrams",
        "title_zh": "字母异位词分组",
        "difficulty": "Medium",
        "source": "LeetCode #49 • Blind 75",
        "tags": ["Hash Map", "String", "defaultdict"],
        "estimated_mins": 15,
        "description": (
            "给你一个字符串数组 `strs`，请你将 **字母异位词** 组合在一起。可以按任意顺序返回结果列表。\n\n"
            "Given an array of strings `strs`, group the anagrams together. You can return the answer in any order."
        ),
        "examples": [
            {
                "input": 'strs = ["eat", "tea", "tan", "ate", "nat", "bat"]',
                "output": '[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]',
                "explanation": "同一组内单词由相同字母重排而成",
            }
        ],
        "hints": [
            "思考如何为所有异位词构造同一个不可变 key（dict 的 key 必须是 hashable）。",
            "方法1：`tuple(sorted(s))` 或 `''.join(sorted(s))`；方法2（更优）：26个小写字母计数 `tuple(counts)`，避免排序达到 O(n·k)。",
        ],
        "starter_code": (
            "from collections import defaultdict\n\n"
            "def group_anagrams(strs: list[str]) -> list[list[str]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict\n\n"
            "def group_anagrams(strs: list[str]) -> list[list[str]]:\n"
            "    groups = defaultdict(list)\n"
            "    for s in strs:\n"
            "        count = [0] * 26\n"
            "        for ch in s:\n"
            "            count[ord(ch) - ord('a')] += 1\n"
            "        groups[tuple(count)].append(s)\n"
            "    return list(groups.values())\n"
        ),
        "complexity": {
            "time": "O(n · k)",
            "space": "O(n · k)",
            "notes": "面试官常问：为什么用 `tuple(count)` 而不是 `list` 做 dict key？（Reddit 高频概念：dict key 必须不可变/可哈希）",
        },
        "test_cases": [
            {
                "kind": "unordered_list",
                "fn_name": "group_anagrams",
                "args": [["eat", "tea", "tan", "ate", "nat", "bat"]],
                "expected": [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
            },
            {"kind": "unordered_list", "fn_name": "group_anagrams", "args": [[""]], "expected": [[""]]},
            {"kind": "unordered_list", "fn_name": "group_anagrams", "args": [["a"]], "expected": [["a"]]},
        ],
    },
    {
        "id": "d1-top-k-frequent",
        "track": "sprint",
        "day": 1,
        "order": 3,
        "category": "Arrays & Hashing",
        "title": "Top K Frequent Elements",
        "title_zh": "前 K 个高频元素",
        "difficulty": "Medium",
        "source": "LeetCode #347 • Meta/Amazon 高频",
        "tags": ["Counter", "Bucket Sort", "Heap"],
        "estimated_mins": 15,
        "description": (
            "给你一个整数数组 `nums` 和一个整数 `k`，请你返回其中出现频率前 `k` 高的元素。你可以按 **任意顺序** 返回答案。\n\n"
            "Given an integer array `nums` and an integer `k`, return the `k` most frequent elements. Aim for O(n) or O(n log k)."
        ),
        "examples": [
            {"input": "nums = [1, 1, 1, 2, 2, 3], k = 2", "output": "[1, 2]", "explanation": "1出现3次，2出现2次"},
        ],
        "hints": [
            "先用 `Counter(nums)` 统计每个数字的出现次数。",
            "进阶 O(n) 解法：桶排序（Bucket Sort）—— 创建长度为 `len(nums) + 1` 的桶，`buckets[freq]` 存放出现 `freq` 次的元素，从后往前收集 k 个。",
        ],
        "starter_code": (
            "from collections import Counter\n\n"
            "def top_k_frequent(nums: list[int], k: int) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import Counter\n\n"
            "def top_k_frequent(nums: list[int], k: int) -> list[int]:\n"
            "    counts = Counter(nums)\n"
            "    buckets = [[] for _ in range(len(nums) + 1)]\n"
            "    for num, freq in counts.items():\n"
            "        buckets[freq].append(num)\n"
            "    res = []\n"
            "    for freq in range(len(buckets) - 1, 0, -1):\n"
            "        for num in buckets[freq]:\n"
            "            res.append(num)\n"
            "            if len(res) == k:\n"
            "                return res\n"
            "    return res\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "桶排序比 `heapq` O(n log k) 更优；面试中也可以先说 `Counter.most_common(k)` 再展示手写桶排序。",
        },
        "test_cases": [
            {"kind": "unordered_list", "fn_name": "top_k_frequent", "args": [[1, 1, 1, 2, 2, 3], 2], "expected": [1, 2]},
            {"kind": "unordered_list", "fn_name": "top_k_frequent", "args": [[1], 1], "expected": [1]},
            {"kind": "unordered_list", "fn_name": "top_k_frequent", "args": [[4, 1, -1, 2, -1, 2, 3], 2], "expected": [-1, 2]},
        ],
    },
    {
        "id": "d1-longest-consecutive",
        "track": "sprint",
        "day": 1,
        "order": 4,
        "category": "Arrays & Hashing",
        "title": "Longest Consecutive Sequence",
        "title_zh": "最长连续序列",
        "difficulty": "Medium",
        "source": "LeetCode #128 • Google/Blind 75",
        "tags": ["Set", "Array"],
        "estimated_mins": 15,
        "description": (
            "给定一个未排序的整数数组 `nums`，找出数字连续的最长序列（不要求序列元素在原数组中连续）的长度。\n"
            "要求设计并实现时间复杂度为 **O(n)** 的算法。\n\n"
            "Given an unsorted array of integers `nums`, return the length of the longest consecutive elements sequence in O(n) time."
        ),
        "examples": [
            {"input": "nums = [100, 4, 200, 1, 3, 2]", "output": "4", "explanation": "最长连续序列是 [1, 2, 3, 4]"},
            {"input": "nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]", "output": "9", "explanation": "0..8 共 9 个数字"},
        ],
        "hints": [
            "把 `nums` 放进一个 `set` 实现 O(1) 查找。",
            "只从序列起点开始向右扩展：当 `x - 1 not in num_set` 时，才用 while 循环统计 `x, x+1, x+2...` 的长度。",
        ],
        "starter_code": (
            "def longest_consecutive(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def longest_consecutive(nums: list[int]) -> int:\n"
            "    num_set = set(nums)\n"
            "    best = 0\n"
            "    for x in num_set:\n"
            "        if x - 1 not in num_set:\n"
            "            cur = x\n"
            "            while cur + 1 in num_set:\n"
            "                cur += 1\n"
            "            best = max(best, cur - x + 1)\n"
            "    return best\n"
        ),
        "complexity": {
            "time": "O(n)",
            "space": "O(n)",
            "notes": "注意遍历 `num_set` 而不是原数组 `nums`，避免重复元素导致的重复检查。",
        },
        "test_cases": [
            {"kind": "function", "fn_name": "longest_consecutive", "args": [[100, 4, 200, 1, 3, 2]], "expected": 4},
            {"kind": "function", "fn_name": "longest_consecutive", "args": [[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]], "expected": 9},
            {"kind": "function", "fn_name": "longest_consecutive", "args": [[]], "expected": 0},
        ],
    },

    # ==================== DAY 2 ====================
    {
        "id": "d2-container-water",
        "track": "sprint",
        "day": 2,
        "order": 1,
        "category": "Two Pointers & Sliding Window",
        "title": "Container With Most Water",
        "title_zh": "盛最多水的容器",
        "difficulty": "Medium",
        "source": "LeetCode #11 • Top 150",
        "tags": ["Two Pointers", "Greedy"],
        "estimated_mins": 15,
        "description": (
            "给定一个长度为 `n` 的整数数组 `height`。找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水，返回最大水量。\n\n"
            "Find two lines that together with the x-axis form a container, such that the container contains the most water."
        ),
        "examples": [
            {"input": "height = [1,8,6,2,5,4,8,3,7]", "output": "49", "explanation": "下标 1 (高8) 和 8 (高7)，宽 7 -> 7 * 7 = 49"},
        ],
        "hints": [
            "左右双指针 `l = 0, r = len(height) - 1`，面积 = `min(height[l], height[r]) * (r - l)`。",
            "每次移动较短的那一侧指针，因为宽度在变小，只有换掉短板才有可能增大面积。",
        ],
        "starter_code": (
            "def max_area(height: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_area(height: list[int]) -> int:\n"
            "    l, r = 0, len(height) - 1\n"
            "    best = 0\n"
            "    while l < r:\n"
            "        h = min(height[l], height[r])\n"
            "        best = max(best, h * (r - l))\n"
            "        if height[l] < height[r]:\n"
            "            l += 1\n"
            "        else:\n"
            "            r -= 1\n"
            "    return best\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "双指针贪心证明非常高频。"},
        "test_cases": [
            {"kind": "function", "fn_name": "max_area", "args": [[1, 8, 6, 2, 5, 4, 8, 3, 7]], "expected": 49},
            {"kind": "function", "fn_name": "max_area", "args": [[1, 1]], "expected": 1},
            {"kind": "function", "fn_name": "max_area", "args": [[4, 3, 2, 1, 4]], "expected": 16},
        ],
    },
    {
        "id": "d2-three-sum",
        "track": "sprint",
        "day": 2,
        "order": 2,
        "category": "Two Pointers & Sliding Window",
        "title": "3Sum",
        "title_zh": "三数之和",
        "difficulty": "Medium",
        "source": "LeetCode #15 • Meta/Amazon 经典",
        "tags": ["Two Pointers", "Sorting"],
        "estimated_mins": 20,
        "description": (
            "给你一个整数数组 `nums`，判断是否存在三元组 `[nums[i], nums[j], nums[k]]` 满足 `i != j`, `i != k`, `j != k` 且三数之和为 `0`。\n"
            "返回所有和为 0 且 **不重复** 的三元组。\n\n"
            "Return all unique triplets `[nums[i], nums[j], nums[k]]` such that their sum is 0."
        ),
        "examples": [
            {"input": "nums = [-1, 0, 1, 2, -1, -4]", "output": "[[-1, -1, 2], [-1, 0, 1]]", "explanation": "去重是关键"},
        ],
        "hints": [
            "先对 `nums` 排序。固定第一个数 `nums[i]`，在右侧 `[i+1, n-1]` 用双指针找和为 `-nums[i]` 的两个数。",
            "去重三处：1) `i > 0 and nums[i] == nums[i-1]` 跳过；2) 找到答案后跳过重复的 `nums[l]` 和 `nums[r]`。",
        ],
        "starter_code": (
            "def three_sum(nums: list[int]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def three_sum(nums: list[int]) -> list[list[int]]:\n"
            "    nums.sort()\n"
            "    res = []\n"
            "    n = len(nums)\n"
            "    for i in range(n - 2):\n"
            "        if nums[i] > 0:\n"
            "            break\n"
            "        if i > 0 and nums[i] == nums[i - 1]:\n"
            "            continue\n"
            "        l, r = i + 1, n - 1\n"
            "        while l < r:\n"
            "            s = nums[i] + nums[l] + nums[r]\n"
            "            if s < 0:\n"
            "                l += 1\n"
            "            elif s > 0:\n"
            "                r -= 1\n"
            "            else:\n"
            "                res.append([nums[i], nums[l], nums[r]])\n"
            "                l += 1\n"
            "                r -= 1\n"
            "                while l < r and nums[l] == nums[l - 1]:\n"
            "                    l += 1\n"
            "                while l < r and nums[r] == nums[r + 1]:\n"
            "                    r -= 1\n"
            "    return res\n"
        ),
        "complexity": {"time": "O(n²)", "space": "O(1) 忽略排序", "notes": "剪枝 `nums[i] > 0` 可以提前结束。"},
        "test_cases": [
            {
                "kind": "unordered_list",
                "fn_name": "three_sum",
                "args": [[-1, 0, 1, 2, -1, -4]],
                "expected": [[-1, -1, 2], [-1, 0, 1]],
            },
            {"kind": "unordered_list", "fn_name": "three_sum", "args": [[0, 1, 1]], "expected": []},
            {"kind": "unordered_list", "fn_name": "three_sum", "args": [[0, 0, 0, 0]], "expected": [[0, 0, 0]]},
        ],
    },
    {
        "id": "d2-longest-substring",
        "track": "sprint",
        "day": 2,
        "order": 3,
        "category": "Two Pointers & Sliding Window",
        "title": "Longest Substring Without Repeating Characters",
        "title_zh": "无重复字符的最长子串",
        "difficulty": "Medium",
        "source": "LeetCode #3 • 全网最高频之一",
        "tags": ["Sliding Window", "Hash Map"],
        "estimated_mins": 15,
        "description": (
            "给定一个字符串 `s`，请你找出其中不含有重复字符的 **最长子串** 的长度。\n\n"
            "Given a string `s`, find the length of the longest substring without repeating characters."
        ),
        "examples": [
            {"input": 's = "abcabcbb"', "output": "3", "explanation": '"abc" 长度为 3'},
            {"input": 's = "pwwkew"', "output": "3", "explanation": '"wke" 长度为 3'},
        ],
        "hints": [
            "用 dict `last_pos` 记录每个字符最近一次出现的下标。",
            "当字符 `ch` 在当前窗口 `[l, r]` 内重复出现（即 `last_pos[ch] >= l`），直接将左指针跳到 `last_pos[ch] + 1`。",
        ],
        "starter_code": (
            "def length_of_longest_substring(s: str) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def length_of_longest_substring(s: str) -> int:\n"
            "    last_pos = {}\n"
            "    l = 0\n"
            "    best = 0\n"
            "    for r, ch in enumerate(s):\n"
            "        if ch in last_pos and last_pos[ch] >= l:\n"
            "            l = last_pos[ch] + 1\n"
            "        last_pos[ch] = r\n"
            "        best = max(best, r - l + 1)\n"
            "    return best\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(min(n, Σ))", "notes": "注意 `last_pos[ch] >= l` 条件，不能让左指针倒退。"},
        "test_cases": [
            {"kind": "function", "fn_name": "length_of_longest_substring", "args": ["abcabcbb"], "expected": 3},
            {"kind": "function", "fn_name": "length_of_longest_substring", "args": ["bbbbb"], "expected": 1},
            {"kind": "function", "fn_name": "length_of_longest_substring", "args": ["pwwkew"], "expected": 3},
            {"kind": "function", "fn_name": "length_of_longest_substring", "args": ["abba"], "expected": 2},
            {"kind": "function", "fn_name": "length_of_longest_substring", "args": [""], "expected": 0},
        ],
    },
    {
        "id": "d2-min-window-substring",
        "track": "sprint",
        "day": 2,
        "order": 4,
        "category": "Two Pointers & Sliding Window",
        "title": "Minimum Window Substring",
        "title_zh": "最小覆盖子串",
        "difficulty": "Hard",
        "source": "LeetCode #76 • Meta/Airbnb 高频 Hard",
        "tags": ["Sliding Window", "Counter"],
        "estimated_mins": 25,
        "description": (
            "给你一个字符串 `s`、一个字符串 `t`。返回 `s` 中涵盖 `t` 所有字符（包括数量）的最小子串。如果不存在，返回空字符串 `\"\"`。\n\n"
            "Given two strings `s` and `t`, return the minimum window substring of `s` such that every character in `t` (including duplicates) is included in the window."
        ),
        "examples": [
            {"input": 's = "ADOBECODEBANC", t = "ABC"', "output": '"BANC"', "explanation": "最短包含 A, B, C 的子串"},
        ],
        "hints": [
            "统计 `need = Counter(t)`，并用 `formed` 记录窗口中已经满足需求频次的独特字符种类数（目标为 `len(need)`）。",
            "右指针扩张直到 `formed == len(need)`，随后尽量收缩左指针 `l` 并更新最优解 `[best_len, best_l, best_r]`。",
        ],
        "starter_code": (
            "from collections import Counter\n\n"
            "def min_window(s: str, t: str) -> str:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import Counter\n\n"
            "def min_window(s: str, t: str) -> str:\n"
            "    if not t or not s:\n"
            "        return ''\n"
            "    need = Counter(t)\n"
            "    window = {}\n"
            "    have, required = 0, len(need)\n"
            "    best = (float('inf'), 0, 0)\n"
            "    l = 0\n"
            "    for r, ch in enumerate(s):\n"
            "        window[ch] = window.get(ch, 0) + 1\n"
            "        if ch in need and window[ch] == need[ch]:\n"
            "            have += 1\n"
            "        while have == required:\n"
            "            if (r - l + 1) < best[0]:\n"
            "                best = (r - l + 1, l, r)\n"
            "            left_ch = s[l]\n"
            "            window[left_ch] -= 1\n"
            "            if left_ch in need and window[left_ch] < need[left_ch]:\n"
            "                have -= 1\n"
            "            l += 1\n"
            "    return '' if best[0] == float('inf') else s[best[1]:best[2] + 1]\n"
        ),
        "complexity": {"time": "O(|s| + |t|)", "space": "O(|s| + |t|)", "notes": "Sliding Window 终极模板题，掌握这题就掌握了所有子串窗口题。"},
        "test_cases": [
            {"kind": "function", "fn_name": "min_window", "args": ["ADOBECODEBANC", "ABC"], "expected": "BANC"},
            {"kind": "function", "fn_name": "min_window", "args": ["a", "a"], "expected": "a"},
            {"kind": "function", "fn_name": "min_window", "args": ["a", "aa"], "expected": ""},
        ],
    },

    # ==================== DAY 3 ====================
    {
        "id": "d3-valid-parentheses",
        "track": "sprint",
        "day": 3,
        "order": 1,
        "category": "Stacks & Queues",
        "title": "Valid Parentheses",
        "title_zh": "有效的括号",
        "difficulty": "Easy",
        "source": "LeetCode #20 • Apple/Amazon 高频",
        "tags": ["Stack", "String"],
        "estimated_mins": 10,
        "description": (
            "给定一个只包括 `'('`, `')'`, `'{'`, `'}'`, `'['`, `']'` 的字符串 `s`，判断字符串是否有效。\n\n"
            "Determine if the input string has valid, properly nested brackets."
        ),
        "examples": [
            {"input": 's = "()[]{}"', "output": "True"},
            {"input": 's = "(]"', "output": "False"},
        ],
        "hints": [
            "用 dict 建立右括号到左括号的映射 `pairs = {')': '(', ']': '[', '}': '{'}`。",
            "遇到左括号入栈；遇到右括号时检查栈是否非空且栈顶匹配。",
        ],
        "starter_code": (
            "def is_valid(s: str) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_valid(s: str) -> bool:\n"
            "    pairs = {')': '(', ']': '[', '}': '{'}\n"
            "    stack = []\n"
            "    for ch in s:\n"
            "        if ch in pairs:\n"
            "            if not stack or stack[-1] != pairs[ch]:\n"
            "                return False\n"
            "            stack.pop()\n"
            "        else:\n"
            "            stack.append(ch)\n"
            "    return not stack\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "最后一定要返回 `not stack`，防止剩下未闭合的左括号。"},
        "test_cases": [
            {"kind": "function", "fn_name": "is_valid", "args": ["()[]{}"], "expected": True},
            {"kind": "function", "fn_name": "is_valid", "args": ["(]"], "expected": False},
            {"kind": "function", "fn_name": "is_valid", "args": ["([{}])"], "expected": True},
            {"kind": "function", "fn_name": "is_valid", "args": ["("], "expected": False},
        ],
    },
    {
        "id": "d3-daily-temperatures",
        "track": "sprint",
        "day": 3,
        "order": 2,
        "category": "Stacks & Queues",
        "title": "Daily Temperatures",
        "title_zh": "每日温度（单调栈）",
        "difficulty": "Medium",
        "source": "LeetCode #739 • 单调栈模板",
        "tags": ["Monotonic Stack", "Array"],
        "estimated_mins": 15,
        "description": (
            "给定整数数组 `temperatures` 表示每天的温度，返回一个数组 `answer`，其中 `answer[i]` 是指对于第 `i` 天，下一个更高温度出现在几天后；如果之后都不会升高，则对应为 `0`。\n\n"
            "Return an array `answer` such that `answer[i]` is the number of days you have to wait after the `i`-th day to get a warmer temperature."
        ),
        "examples": [
            {"input": "temperatures = [73,74,75,71,69,72,76,73]", "output": "[1,1,4,2,1,1,0,0]"},
        ],
        "hints": [
            "维护一个存储下标的单调递减栈。",
            "当当前温度 `t > temperatures[stack[-1]]` 时不断出栈，出栈索引 `prev` 的答案就是 `i - prev`。",
        ],
        "starter_code": (
            "def daily_temperatures(temperatures: list[int]) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def daily_temperatures(temperatures: list[int]) -> list[int]:\n"
            "    ans = [0] * len(temperatures)\n"
            "    stack = []\n"
            "    for i, t in enumerate(temperatures):\n"
            "        while stack and temperatures[stack[-1]] < t:\n"
            "            prev = stack.pop()\n"
            "            ans[prev] = i - prev\n"
            "        stack.append(i)\n"
            "    return ans\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "每个元素最多入栈出栈一次。"},
        "test_cases": [
            {"kind": "function", "fn_name": "daily_temperatures", "args": [[73, 74, 75, 71, 69, 72, 76, 73]], "expected": [1, 1, 4, 2, 1, 1, 0, 0]},
            {"kind": "function", "fn_name": "daily_temperatures", "args": [[30, 40, 50, 60]], "expected": [1, 1, 1, 0]},
            {"kind": "function", "fn_name": "daily_temperatures", "args": [[30, 20, 10]], "expected": [0, 0, 0]},
        ],
    },
    {
        "id": "d3-basic-calculator-ii",
        "track": "sprint",
        "day": 3,
        "order": 3,
        "category": "Stacks & Queues",
        "title": "Basic Calculator II",
        "title_zh": "基本计算器 II",
        "difficulty": "Medium",
        "source": "LeetCode #227 • Apple Jan 2026 (62.5%) & Meta 高频",
        "tags": ["Stack", "String Parsing"],
        "estimated_mins": 20,
        "description": (
            "给你一个字符串表达式 `s`（包含非负整数、`+`, `-`, `*`, `/` 和空格），请你实现一个基本计算器来计算并返回它的值。整数除法向零截断（例如 `-3 // 2` 在题目中应为 `-1`，可用 `int(a / b)`）。禁止使用 `eval()`。\n\n"
            "Evaluate a mathematical expression string containing `+`, `-`, `*`, `/` and spaces without using `eval()`."
        ),
        "examples": [
            {"input": 's = "3+2*2"', "output": "7"},
            {"input": 's = " 14-3/2 "', "output": "13"},
        ],
        "hints": [
            "用 `op` 记录前一个运算符（初始为 `'+'`），当遇到新运算符或到达字符串末尾时，根据 `op` 决定如何把 `num` 放进栈：",
            "`+` 入栈 `num`，`-` 入栈 `-num`，`*` 弹出栈顶乘以 `num` 再入栈，`/` 弹出栈顶做 `int(stack.pop() / num)`（向零截断！）。",
        ],
        "starter_code": (
            "def calculate(s: str) -> int:\n"
            "    # Do not use eval()\n"
            "    pass\n"
        ),
        "solution_code": (
            "def calculate(s: str) -> int:\n"
            "    stack = []\n"
            "    num = 0\n"
            "    op = '+'\n"
            "    for i, ch in enumerate(s):\n"
            "        if ch.isdigit():\n"
            "            num = num * 10 + int(ch)\n"
            "        if ch in '+-*/' or i == len(s) - 1:\n"
            "            if op == '+':\n"
            "                stack.append(num)\n"
            "            elif op == '-':\n"
            "                stack.append(-num)\n"
            "            elif op == '*':\n"
            "                stack.append(stack.pop() * num)\n"
            "            elif op == '/':\n"
            "                stack.append(int(stack.pop() / num))\n"
            "            op = ch\n"
            "            num = 0\n"
            "    return sum(stack)\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "Python 陷阱：`//` 是向下取整（`-3 // 2 == -2`），向零截断要用 `int(a / b)`！"},
        "test_cases": [
            {"kind": "function", "fn_name": "calculate", "args": ["3+2*2"], "expected": 7},
            {"kind": "function", "fn_name": "calculate", "args": [" 3/2 "], "expected": 1},
            {"kind": "function", "fn_name": "calculate", "args": [" 3+5 / 2 "], "expected": 5},
            {"kind": "function", "fn_name": "calculate", "args": ["14-3/2"], "expected": 13},
        ],
    },
    {
        "id": "d3-min-stack",
        "track": "sprint",
        "day": 3,
        "order": 4,
        "category": "Stacks & Queues",
        "title": "Min Stack",
        "title_zh": "最小栈",
        "difficulty": "Medium",
        "source": "LeetCode #155 • O(1) 空间设计",
        "tags": ["Stack", "Design"],
        "estimated_mins": 15,
        "description": (
            "设计一个支持 `push`, `pop`, `top` 操作，并能在 **常数时间 O(1)** 内检索到最小元素的栈 `MinStack`。\n\n"
            "Design a stack that supports `push`, `pop`, `top`, and retrieving the minimum element in constant time."
        ),
        "examples": [
            {"input": 'ops=["MinStack","push","push","push","getMin","pop","top","getMin"], args=[[],[ -2],[0],[-3],[],[],[],[]]', "output": "[null,null,null,null,-3,null,0,-2]"},
        ],
        "hints": [
            "使用两个同步栈（或在栈中存放 `(val, current_min)` 元组）。",
        ],
        "starter_code": (
            "class MinStack:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def push(self, val: int) -> None:\n"
            "        pass\n\n"
            "    def pop(self) -> None:\n"
            "        pass\n\n"
            "    def top(self) -> int:\n"
            "        pass\n\n"
            "    def getMin(self) -> int:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class MinStack:\n"
            "    def __init__(self):\n"
            "        self.stack = []\n\n"
            "    def push(self, val: int) -> None:\n"
            "        cur_min = val if not self.stack else min(val, self.stack[-1][1])\n"
            "        self.stack.append((val, cur_min))\n\n"
            "    def pop(self) -> None:\n"
            "        self.stack.pop()\n\n"
            "    def top(self) -> int:\n"
            "        return self.stack[-1][0]\n\n"
            "    def getMin(self) -> int:\n"
            "        return self.stack[-1][1]\n"
        ),
        "complexity": {"time": "O(1) 所有操作", "space": "O(n)", "notes": "元组法代码最简洁，不易出错。"},
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "MinStack",
                "ops": ["MinStack", "push", "push", "push", "getMin", "pop", "top", "getMin"],
                "args": [[], [-2], [0], [-3], [], [], [], []],
                "expected": [None, None, None, None, -3, None, 0, -2],
            }
        ],
    },

    # ==================== DAY 4 ====================
    {
        "id": "d4-merge-intervals",
        "track": "sprint",
        "day": 4,
        "order": 1,
        "category": "Intervals & Binary Search",
        "title": "Merge Intervals",
        "title_zh": "合并区间",
        "difficulty": "Medium",
        "source": "LeetCode #56 • Apple Jan 2026 (62.5%) & Meta 必考",
        "tags": ["Intervals", "Sorting"],
        "estimated_mins": 15,
        "description": (
            "以数组 `intervals` 表示若干个区间的集合，其中单个区间为 `intervals[i] = [start_i, end_i]`。请你合并所有重叠的区间，并返回一个不重叠的区间数组。\n\n"
            "Given an array of intervals where `intervals[i] = [start_i, end_i]`, merge all overlapping intervals."
        ),
        "examples": [
            {"input": "intervals = [[1,3],[2,6],[8,10],[15,18]]", "output": "[[1,6],[8,10],[15,18]]"},
        ],
        "hints": [
            "先按区间起点 `key=lambda x: x[0]` 排序。",
            "遍历区间：若结果为空或当前区间起点 > 结果最后一个区间的终点，直接追加；否则更新末尾区间的终点为 `max(merged[-1][1], end)`。",
        ],
        "starter_code": (
            "def merge(intervals: list[list[int]]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def merge(intervals: list[list[int]]) -> list[list[int]]:\n"
            "    intervals.sort(key=lambda x: x[0])\n"
            "    merged = []\n"
            "    for start, end in intervals:\n"
            "        if not merged or start > merged[-1][1]:\n"
            "            merged.append([start, end])\n"
            "        else:\n"
            "            merged[-1][1] = max(merged[-1][1], end)\n"
            "    return merged\n"
        ),
        "complexity": {"time": "O(n log n)", "space": "O(n)", "notes": "注意复制列表 `[start, end]`，不要直接修改原输入引用。"},
        "test_cases": [
            {"kind": "function", "fn_name": "merge", "args": [[[1, 3], [2, 6], [8, 10], [15, 18]]], "expected": [[1, 6], [8, 10], [15, 18]]},
            {"kind": "function", "fn_name": "merge", "args": [[[1, 4], [4, 5]]], "expected": [[1, 5]]},
            {"kind": "function", "fn_name": "merge", "args": [[[1, 4], [0, 4]]], "expected": [[0, 4]]},
        ],
    },
    {
        "id": "d4-meeting-rooms-ii",
        "track": "sprint",
        "day": 4,
        "order": 2,
        "category": "Intervals & Binary Search",
        "title": "Meeting Rooms II",
        "title_zh": "会议室 II（最少会议室数）",
        "difficulty": "Medium",
        "source": "LeetCode #253 • Apple Jan 2026 (75%)",
        "tags": ["Intervals", "Heap", "Sweep Line"],
        "estimated_mins": 20,
        "description": (
            "给你一个会议时间安排的数组 `intervals`，每个会议时间都会包括开始和结束的时间 `intervals[i] = [start_i, end_i]`，返回所需会议室的最小数量。\n\n"
            "Given an array of meeting time intervals, return the minimum number of conference rooms required."
        ),
        "examples": [
            {"input": "intervals = [[0,30],[5,10],[15,20]]", "output": "2"},
            {"input": "intervals = [[7,10],[2,4]]", "output": "1"},
        ],
        "hints": [
            "方法1（最小堆）：按开始时间排序，用最小堆存当前占用会议室的结束时间；若最早结束的会议 `heap[0] <= start`，可复用该会议室（heappop）。",
            "方法2（双指针扫描线）：分别排序所有 `starts` 和 `ends`，双指针统计最大同时在线会议数。",
        ],
        "starter_code": (
            "import heapq\n\n"
            "def min_meeting_rooms(intervals: list[list[int]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import heapq\n\n"
            "def min_meeting_rooms(intervals: list[list[int]]) -> int:\n"
            "    if not intervals:\n"
            "        return 0\n"
            "    intervals.sort(key=lambda x: x[0])\n"
            "    heap = []\n"
            "    for start, end in intervals:\n"
            "        if heap and heap[0] <= start:\n"
            "            heapq.heappop(heap)\n"
            "        heapq.heappush(heap, end)\n"
            "    return len(heap)\n"
        ),
        "complexity": {"time": "O(n log n)", "space": "O(n)", "notes": "堆的大小就是所需的最少房间数。"},
        "test_cases": [
            {"kind": "function", "fn_name": "min_meeting_rooms", "args": [[[0, 30], [5, 10], [15, 20]]], "expected": 2},
            {"kind": "function", "fn_name": "min_meeting_rooms", "args": [[[7, 10], [2, 4]]], "expected": 1},
            {"kind": "function", "fn_name": "min_meeting_rooms", "args": [[[1, 5], [5, 10], [2, 6]]], "expected": 2},
        ],
    },
    {
        "id": "d4-search-rotated",
        "track": "sprint",
        "day": 4,
        "order": 3,
        "category": "Intervals & Binary Search",
        "title": "Search in Rotated Sorted Array",
        "title_zh": "搜索旋转排序数组",
        "difficulty": "Medium",
        "source": "LeetCode #33 • 经典二分",
        "tags": ["Binary Search", "Array"],
        "estimated_mins": 20,
        "description": (
            "整数数组 `nums` 按升序排列（元素互不相同），但在预先未知的某个下标上进行了旋转。给定目标值 `target`，请在 O(log n) 时间内返回其下标，若不存在返回 `-1`。\n\n"
            "Search `target` in a rotated sorted array with distinct values in O(log n) time."
        ),
        "examples": [
            {"input": "nums = [4,5,6,7,0,1,2], target = 0", "output": "4"},
        ],
        "hints": [
            "每次取 `mid = (l + r) // 2`，左右两半必有一半是严格有序的。",
            "先判断 `nums[l] <= nums[mid]`（左半有序）还是右半有序，再判断 `target` 是否落在有序的那一半区间内。",
        ],
        "starter_code": (
            "def search(nums: list[int], target: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def search(nums: list[int], target: int) -> int:\n"
            "    l, r = 0, len(nums) - 1\n"
            "    while l <= r:\n"
            "        mid = (l + r) // 2\n"
            "        if nums[mid] == target:\n"
            "            return mid\n"
            "        if nums[l] <= nums[mid]:\n"
            "            if nums[l] <= target < nums[mid]:\n"
            "                r = mid - 1\n"
            "            else:\n"
            "                l = mid + 1\n"
            "        else:\n"
            "            if nums[mid] < target <= nums[r]:\n"
            "                l = mid + 1\n"
            "            else:\n"
            "                r = mid - 1\n"
            "    return -1\n"
        ),
        "complexity": {"time": "O(log n)", "space": "O(1)", "notes": "注意 `nums[l] <= nums[mid]` 的等号（当 l == mid 时）。"},
        "test_cases": [
            {"kind": "function", "fn_name": "search", "args": [[4, 5, 6, 7, 0, 1, 2], 0], "expected": 4},
            {"kind": "function", "fn_name": "search", "args": [[4, 5, 6, 7, 0, 1, 2], 3], "expected": -1},
            {"kind": "function", "fn_name": "search", "args": [[3, 1], 1], "expected": 1},
        ],
    },
    {
        "id": "d4-koko-bananas",
        "track": "sprint",
        "day": 4,
        "order": 4,
        "category": "Intervals & Binary Search",
        "title": "Koko Eating Bananas",
        "title_zh": "爱吃香蕉的珂珂（二分答案模板）",
        "difficulty": "Medium",
        "source": "LeetCode #875 • 同类于 Apple Minimum Speed (62.5%)",
        "tags": ["Binary Search on Answer"],
        "estimated_mins": 18,
        "description": (
            "有 `n` 堆香蕉 `piles`，必须在 `h` 小时内吃完。每小时选一堆吃掉最多 `k` 根（不足 `k` 则全部吃完，该小时不再吃别的堆）。返回可以在 `h` 小时内吃完所有香蕉的最小速度 `k`。\n\n"
            "Return the minimum integer eating speed `k` such that all bananas can be eaten within `h` hours."
        ),
        "examples": [
            {"input": "piles = [3, 6, 7, 11], h = 8", "output": "4"},
        ],
        "hints": [
            "速度 `k` 越大，总耗时越短（单调性！）。答案范围在 `[1, max(piles)]`。",
            "向上取整公式：`(p + k - 1) // k` 或 `math.ceil(p / k)`。",
        ],
        "starter_code": (
            "def min_eating_speed(piles: list[int], h: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def min_eating_speed(piles: list[int], h: int) -> int:\n"
            "    l, r = 1, max(piles)\n"
            "    while l < r:\n"
            "        mid = (l + r) // 2\n"
            "        hours = sum((p + mid - 1) // mid for p in piles)\n"
            "        if hours <= h:\n"
            "            r = mid\n"
            "        else:\n"
            "            l = mid + 1\n"
            "    return l\n"
        ),
        "complexity": {"time": "O(n log(max(piles)))", "space": "O(1)", "notes": "二分答案万能模板，同样适用于 Minimum Speed to Arrive on Time。"},
        "test_cases": [
            {"kind": "function", "fn_name": "min_eating_speed", "args": [[3, 6, 7, 11], 8], "expected": 4},
            {"kind": "function", "fn_name": "min_eating_speed", "args": [[30, 11, 23, 4, 20], 5], "expected": 30},
            {"kind": "function", "fn_name": "min_eating_speed", "args": [[30, 11, 23, 4, 20], 6], "expected": 23},
        ],
    },

    # ==================== DAY 5 ====================
    {
        "id": "d5-reverse-linked-list",
        "track": "sprint",
        "day": 5,
        "order": 1,
        "category": "Linked Lists & OOP Design",
        "title": "Reverse Linked List",
        "title_zh": "反转链表",
        "difficulty": "Easy",
        "source": "LeetCode #206 • Apple Jan 2026 (87.5%)",
        "tags": ["Linked List"],
        "estimated_mins": 10,
        "description": (
            "给你单链表的头节点 `head`，请你反转链表，并返回反转后的链表。节点类 `ListNode(val=0, next=None)` 已预置。\n\n"
            "Reverse a singly linked list and return the reversed head."
        ),
        "examples": [
            {"input": "head = [1, 2, 3, 4, 5]", "output": "[5, 4, 3, 2, 1]"},
        ],
        "hints": [
            "迭代法使用 `prev = None, cur = head`，保存 `nxt = cur.next`，将 `cur.next = prev`，然后双双前进。",
        ],
        "starter_code": (
            "def reverse_list(head: ListNode | None) -> ListNode | None:\n"
            "    # ListNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "def reverse_list(head: ListNode | None) -> ListNode | None:\n"
            "    prev = None\n"
            "    cur = head\n"
            "    while cur:\n"
            "        nxt = cur.next\n"
            "        cur.next = prev\n"
            "        prev = cur\n"
            "        cur = nxt\n"
            "    return prev\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "迭代解法空间 O(1)，面试首选。"},
        "test_cases": [
            {"kind": "linked_list", "fn_name": "reverse_list", "args": [[1, 2, 3, 4, 5]], "expected": [5, 4, 3, 2, 1]},
            {"kind": "linked_list", "fn_name": "reverse_list", "args": [[1, 2]], "expected": [2, 1]},
            {"kind": "linked_list", "fn_name": "reverse_list", "args": [[]], "expected": []},
        ],
    },
    {
        "id": "d5-merge-two-lists",
        "track": "sprint",
        "day": 5,
        "order": 2,
        "category": "Linked Lists & OOP Design",
        "title": "Merge Two Sorted Lists",
        "title_zh": "合并两个有序链表",
        "difficulty": "Easy",
        "source": "LeetCode #21 • 哨兵节点模板",
        "tags": ["Linked List"],
        "estimated_mins": 12,
        "description": (
            "将两个升序链表 `list1` 和 `list2` 合并为一个新的升序链表并返回。\n\n"
            "Merge two sorted linked lists and return it as a sorted list."
        ),
        "examples": [
            {"input": "list1 = [1,2,4], list2 = [1,3,4]", "output": "[1,1,2,3,4,4]"},
        ],
        "hints": [
            "创建哑节点 `dummy = ListNode(0)` 和游标 `tail = dummy`，每次接上较小的节点，最后接上剩余非空链表。",
        ],
        "starter_code": (
            "def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def merge_two_lists(list1: ListNode | None, list2: ListNode | None) -> ListNode | None:\n"
            "    dummy = ListNode(0)\n"
            "    tail = dummy\n"
            "    while list1 and list2:\n"
            "        if list1.val <= list2.val:\n"
            "            tail.next = list1\n"
            "            list1 = list1.next\n"
            "        else:\n"
            "            tail.next = list2\n"
            "            list2 = list2.next\n"
            "        tail = tail.next\n"
            "    tail.next = list1 or list2\n"
            "    return dummy.next\n"
        ),
        "complexity": {"time": "O(n + m)", "space": "O(1)", "notes": "哨兵节点（Dummy Node）是链表题避免空指针判断的神器。"},
        "test_cases": [
            {"kind": "linked_list", "fn_name": "merge_two_lists", "args": [[1, 2, 4], [1, 3, 4]], "expected": [1, 1, 2, 3, 4, 4]},
            {"kind": "linked_list", "fn_name": "merge_two_lists", "args": [[], [0]], "expected": [0]},
            {"kind": "linked_list", "fn_name": "merge_two_lists", "args": [[], []], "expected": []},
        ],
    },
    {
        "id": "d5-lru-cache",
        "track": "sprint",
        "day": 5,
        "order": 3,
        "category": "Linked Lists & OOP Design",
        "title": "LRU Cache",
        "title_zh": "LRU 缓存机制（2026 最高频设计题）",
        "difficulty": "Medium",
        "source": "LeetCode #146 • Apple Jan 2026 (100%!) & Startups 必考",
        "tags": ["Design", "OrderedDict", "Doubly Linked List"],
        "estimated_mins": 25,
        "description": (
            "请你设计并实现一个满足 **LRU (最近最少使用) 缓存** 约束的数据结构 `LRUCache`：\n"
            "- `LRUCache(capacity)`: 以正整数作为容量初始化\n"
            "- `get(key)`: 如果 key 存在于缓存中，则返回其值（并标记为最近使用），否则返回 `-1`\n"
            "- `put(key, value)`: 更新或插入 key-value；若超出容量，逐出最久未使用的 key。\n"
            "要求 `get` 和 `put` 均为 **O(1)** 平均时间复杂度。\n\n"
            "Implement an `LRUCache` with O(1) `get` and `put`."
        ),
        "examples": [
            {"input": 'capacity=2, put(1,1), put(2,2), get(1)->1, put(3,3) [evicts 2], get(2)->-1', "output": "[null,null,null,1,null,-1]"},
        ],
        "hints": [
            "Python 实用解：用 `collections.OrderedDict` + `move_to_end` + `popitem(last=False)`。",
            "面试进阶追问：如果不允许用 `OrderedDict`，需要自己实现 **Hash Map + 双向链表（带 head/tail 哨兵节点）**，务必两个都会！",
        ],
        "starter_code": (
            "from collections import OrderedDict\n\n"
            "class LRUCache:\n"
            "    def __init__(self, capacity: int):\n"
            "        pass\n\n"
            "    def get(self, key: int) -> int:\n"
            "        pass\n\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class _Node:\n"
            "    def __init__(self, key=0, val=0):\n"
            "        self.key = key\n"
            "        self.val = val\n"
            "        self.prev = None\n"
            "        self.next = None\n\n"
            "class LRUCache:\n"
            "    def __init__(self, capacity: int):\n"
            "        self.cap = capacity\n"
            "        self.cache = {}\n"
            "        self.head = _Node()\n"
            "        self.tail = _Node()\n"
            "        self.head.next = self.tail\n"
            "        self.tail.prev = self.head\n\n"
            "    def _remove(self, node: _Node) -> None:\n"
            "        p, n = node.prev, node.next\n"
            "        p.next, n.prev = n, p\n\n"
            "    def _add_front(self, node: _Node) -> None:\n"
            "        nxt = self.head.next\n"
            "        self.head.next = node\n"
            "        node.prev = self.head\n"
            "        node.next = nxt\n"
            "        nxt.prev = node\n\n"
            "    def get(self, key: int) -> int:\n"
            "        if key not in self.cache:\n"
            "            return -1\n"
            "        node = self.cache[key]\n"
            "        self._remove(node)\n"
            "        self._add_front(node)\n"
            "        return node.val\n\n"
            "    def put(self, key: int, value: int) -> None:\n"
            "        if key in self.cache:\n"
            "            node = self.cache[key]\n"
            "            node.val = value\n"
            "            self._remove(node)\n"
            "            self._add_front(node)\n"
            "            return\n"
            "        if len(self.cache) == self.cap:\n"
            "            lru = self.tail.prev\n"
            "            self._remove(lru)\n"
            "            del self.cache[lru.key]\n"
            "        node = _Node(key, value)\n"
            "        self.cache[key] = node\n"
            "        self._add_front(node)\n"
        ),
        "complexity": {"time": "O(1)", "space": "O(capacity)", "notes": "Reddit 2026 明确指出 Apple 甚至直接考过手写双向链表，因此参考答案给出手写 Doubly Linked List 版。"},
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "LRUCache",
                "ops": ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"],
                "args": [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]],
                "expected": [None, None, None, 1, None, -1, None, -1, 3, 4],
            }
        ],
    },
    {
        "id": "d5-time-based-kv",
        "track": "sprint",
        "day": 5,
        "order": 4,
        "category": "Linked Lists & OOP Design",
        "title": "Time Based Key-Value Store",
        "title_zh": "基于时间的键值存储",
        "difficulty": "Medium",
        "source": "LeetCode #981 • Apple Jan 2026 (75%) & Databricks 高频",
        "tags": ["Design", "Binary Search", "bisect"],
        "estimated_mins": 20,
        "description": (
            "设计一个基于时间的键值数据结构 `TimeMap`：\n"
            "- `set(key, value, timestamp)`: 存储键 `key`、值 `value` 和时间戳 `timestamp`（保证同一个 key 的 `set` 操作时间戳严格递增）。\n"
            "- `get(key, timestamp)`: 返回先前调用 `set` 设置的 `timestamp_prev <= timestamp` 的最大时间戳对应的值；如果没有则返回 `\"\"`。\n\n"
            "Implement `TimeMap` supporting `set(key, value, timestamp)` and `get(key, timestamp)`."
        ),
        "examples": [
            {"input": 'set("foo","bar",1), get("foo",1)->"bar", get("foo",3)->"bar", set("foo","bar2",4), get("foo",4)->"bar2"', "output": '[null,null,"bar","bar",null,"bar2"]'},
        ],
        "hints": [
            "每个 key 对应一个有序列表 `[(timestamp, value), ...]`，因为插入时间戳严格递增，天然有序。",
            "`get` 时在列表中做二分查找（找最后一个 `<= timestamp` 的位置，可用手写二分或 `bisect_right`）。",
        ],
        "starter_code": (
            "from collections import defaultdict\n\n"
            "class TimeMap:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def set(self, key: str, value: str, timestamp: int) -> None:\n"
            "        pass\n\n"
            "    def get(self, key: str, timestamp: int) -> str:\n"
            "        pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict\n\n"
            "class TimeMap:\n"
            "    def __init__(self):\n"
            "        self.store = defaultdict(list)\n\n"
            "    def set(self, key: str, value: str, timestamp: int) -> None:\n"
            "        self.store[key].append((timestamp, value))\n\n"
            "    def get(self, key: str, timestamp: int) -> str:\n"
            "        arr = self.store.get(key)\n"
            "        if not arr:\n"
            "            return ''\n"
            "        l, r = 0, len(arr) - 1\n"
            "        ans = ''\n"
            "        while l <= r:\n"
            "            mid = (l + r) // 2\n"
            "            if arr[mid][0] <= timestamp:\n"
            "                ans = arr[mid][1]\n"
            "                l = mid + 1\n"
            "            else:\n"
            "                r = mid - 1\n"
            "        return ans\n"
        ),
        "complexity": {"time": "set O(1), get O(log n)", "space": "O(n)", "notes": "结构化设计 + 二分的经典结合题，2026 极其高频。"},
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "TimeMap",
                "ops": ["TimeMap", "set", "get", "get", "set", "get", "get"],
                "args": [[], ["foo", "bar", 1], ["foo", 1], ["foo", 3], ["foo", "bar2", 4], ["foo", 4], ["foo", 5]],
                "expected": [None, None, "bar", "bar", None, "bar2", "bar2"],
            }
        ],
    },

    # ==================== DAY 6 ====================
    {
        "id": "d6-level-order",
        "track": "sprint",
        "day": 6,
        "order": 1,
        "category": "Trees & Recursion",
        "title": "Binary Tree Level Order Traversal",
        "title_zh": "二叉树的层序遍历",
        "difficulty": "Medium",
        "source": "LeetCode #102 • BFS 必会模板",
        "tags": ["Tree", "BFS", "deque"],
        "estimated_mins": 12,
        "description": (
            "给你二叉树的根节点 `root`，返回其节点值的 **层序遍历**（逐层、从左到右）。`TreeNode(val=0, left=None, right=None)` 已预置。\n\n"
            "Return the level order traversal of a binary tree's nodes' values."
        ),
        "examples": [
            {"input": "root = [3, 9, 20, null, null, 15, 7]", "output": "[[3], [9, 20], [15, 7]]"},
        ],
        "hints": [
            "用 `collections.deque([root])`，外层循环每次用 `for _ in range(len(q)):` 精确处理当前层的所有节点。",
        ],
        "starter_code": (
            "from collections import deque\n\n"
            "def level_order(root: TreeNode | None) -> list[list[int]]:\n"
            "    # TreeNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def level_order(root: TreeNode | None) -> list[list[int]]:\n"
            "    if not root:\n"
            "        return []\n"
            "    q = deque([root])\n"
            "    res = []\n"
            "    while q:\n"
            "        level = []\n"
            "        for _ in range(len(q)):\n"
            "            node = q.popleft()\n"
            "            level.append(node.val)\n"
            "            if node.left:\n"
            "                q.append(node.left)\n"
            "            if node.right:\n"
            "                q.append(node.right)\n"
            "        res.append(level)\n"
            "    return res\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "BFS 分层万能模板。"},
        "test_cases": [
            {"kind": "tree", "fn_name": "level_order", "args": [[3, 9, 20, None, None, 15, 7]], "expected": [[3], [9, 20], [15, 7]]},
            {"kind": "tree", "fn_name": "level_order", "args": [[1]], "expected": [[1]]},
            {"kind": "tree", "fn_name": "level_order", "args": [[]], "expected": []},
        ],
    },
    {
        "id": "d6-validate-bst",
        "track": "sprint",
        "day": 6,
        "order": 2,
        "category": "Trees & Recursion",
        "title": "Validate Binary Search Tree",
        "title_zh": "验证二叉搜索树",
        "difficulty": "Medium",
        "source": "LeetCode #98 • Blind 75",
        "tags": ["Tree", "DFS", "BST"],
        "estimated_mins": 15,
        "description": (
            "给你一个二叉树的根节点 `root`，判断其是否是一个有效的二叉搜索树（左子树所有节点严格小于当前节点，右子树所有节点严格大于当前节点）。\n\n"
            "Determine if a binary tree is a valid binary search tree (BST)."
        ),
        "examples": [
            {"input": "root = [2, 1, 3]", "output": "True"},
            {"input": "root = [5, 1, 4, null, null, 3, 6]", "output": "False"},
        ],
        "hints": [
            "常见错误：只检查 `node.left.val < node.val < node.right.val` 会忽略跨层约束（例如右子树中某个左子节点小于根）。",
            "递归传递上下界 `(low, high)`：左子树更新上界为 `node.val`，右子树更新下界为 `node.val`。",
        ],
        "starter_code": (
            "def is_valid_bst(root: TreeNode | None) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def is_valid_bst(root: TreeNode | None) -> bool:\n"
            "    def dfs(node, low, high):\n"
            "        if not node:\n"
            "            return True\n"
            "        if not (low < node.val < high):\n"
            "            return False\n"
            "        return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)\n"
            "    return dfs(root, float('-inf'), float('inf'))\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(h)", "notes": "也可以使用中序遍历检验严格递增。"},
        "test_cases": [
            {"kind": "tree", "fn_name": "is_valid_bst", "args": [[2, 1, 3]], "expected": True},
            {"kind": "tree", "fn_name": "is_valid_bst", "args": [[5, 1, 4, None, None, 3, 6]], "expected": False},
            {"kind": "tree", "fn_name": "is_valid_bst", "args": [[5, 4, 6, None, None, 3, 7]], "expected": False},
        ],
    },
    {
        "id": "d6-lca-tree",
        "track": "sprint",
        "day": 6,
        "order": 3,
        "category": "Trees & Recursion",
        "title": "Lowest Common Ancestor of a Binary Tree",
        "title_zh": "二叉树的最近公共祖先",
        "difficulty": "Medium",
        "source": "LeetCode #236 • Meta 高频",
        "tags": ["Tree", "DFS"],
        "estimated_mins": 18,
        "description": (
            "给定一棵二叉树（所有节点值唯一），以及两个节点值 `p_val` 和 `q_val`，请返回它们最近公共祖先（LCA）的节点值。\n\n"
            "Given a binary tree with unique node values and two target values `p_val` and `q_val`, return the value of their lowest common ancestor."
        ),
        "examples": [
            {"input": "root = [3,5,1,6,2,0,8,null,null,7,4], p_val = 5, q_val = 1", "output": "3"},
        ],
        "hints": [
            "递归返回：若当前节点为空或值等于 `p_val`/`q_val`，返回当前节点。",
            "分别在左右子树递归找：`left` 和 `right` 都非空时，说明分别在两侧，当前节点就是 LCA；否则返回非空的那一侧。",
        ],
        "starter_code": (
            "def lowest_common_ancestor(root: TreeNode | None, p_val: int, q_val: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def lowest_common_ancestor(root: TreeNode | None, p_val: int, q_val: int) -> int:\n"
            "    def dfs(node):\n"
            "        if not node or node.val == p_val or node.val == q_val:\n"
            "            return node\n"
            "        left = dfs(node.left)\n"
            "        right = dfs(node.right)\n"
            "        if left and right:\n"
            "            return node\n"
            "        return left or right\n"
            "    ans = dfs(root)\n"
            "    return ans.val if ans else -1\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(h)", "notes": "Meta 经典追问：如果有父指针或节点不一定存在怎么办？"},
        "test_cases": [
            {"kind": "tree", "fn_name": "lowest_common_ancestor", "args": [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1], "expected": 3},
            {"kind": "tree", "fn_name": "lowest_common_ancestor", "args": [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4], "expected": 5},
        ],
    },
    {
        "id": "d6-serialize-tree",
        "track": "sprint",
        "day": 6,
        "order": 4,
        "category": "Trees & Recursion",
        "title": "Serialize and Deserialize Binary Tree",
        "title_zh": "二叉树的序列化与反序列化",
        "difficulty": "Hard",
        "source": "LeetCode #297 • Apple Jan 2026 (62.5%)",
        "tags": ["Tree", "DFS", "Design"],
        "estimated_mins": 25,
        "description": (
            "请实现 `Codec` 类的 `serialize(root) -> str` 和 `deserialize(data) -> TreeNode | None`，使任意二叉树都能无损地转化为字符串并还原。\n\n"
            "Design an algorithm to serialize and deserialize a binary tree."
        ),
        "examples": [
            {"input": "root = [1, 2, 3, null, null, 4, 5]", "output": "[1, 2, 3, null, null, 4, 5]"},
        ],
        "hints": [
            "使用前序遍历（Preorder DFS）：空节点记为 `'#'`，用逗号分隔。",
            "反序列化时用 `iter(data.split(','))` 配合递归，每次 `next(it)` 即可按相同前序重建整棵树。",
        ],
        "starter_code": (
            "class Codec:\n"
            "    def serialize(self, root: TreeNode | None) -> str:\n"
            "        pass\n\n"
            "    def deserialize(self, data: str) -> TreeNode | None:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class Codec:\n"
            "    def serialize(self, root: TreeNode | None) -> str:\n"
            "        vals = []\n"
            "        def dfs(node):\n"
            "            if not node:\n"
            "                vals.append('#')\n"
            "                return\n"
            "            vals.append(str(node.val))\n"
            "            dfs(node.left)\n"
            "            dfs(node.right)\n"
            "        dfs(root)\n"
            "        return ','.join(vals)\n\n"
            "    def deserialize(self, data: str) -> TreeNode | None:\n"
            "        it = iter(data.split(','))\n"
            "        def dfs():\n"
            "            val = next(it)\n"
            "            if val == '#':\n"
            "                return None\n"
            "            node = TreeNode(int(val))\n"
            "            node.left = dfs()\n"
            "            node.right = dfs()\n"
            "            return node\n"
            "        return dfs()\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "使用 `iter()` 避免列表 `pop(0)` 的 O(n²) 开销。"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "root = [1, 2, 3, None, None, 4, 5]",
                "expected_text": "[1, 2, 3, None, None, 4, 5]",
                "test_code": (
                    "codec = Codec()\n"
                    "root = build_tree([1, 2, 3, None, None, 4, 5])\n"
                    "s = codec.serialize(root)\n"
                    "restored = codec.deserialize(s)\n"
                    "actual = tree_to_list(restored)\n"
                    "expected = [1, 2, 3, None, None, 4, 5]\n"
                    "passed = (actual == expected)\n"
                    "actual_str = repr(actual)\n"
                    "expected_str = repr(expected)\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": "root = []",
                "expected_text": "[]",
                "test_code": (
                    "codec = Codec()\n"
                    "root = build_tree([])\n"
                    "restored = codec.deserialize(codec.serialize(root))\n"
                    "actual = tree_to_list(restored)\n"
                    "passed = (actual == [])\n"
                    "actual_str = repr(actual)\n"
                    "expected_str = '[]'\n"
                ),
            },
        ],
    },

    # ==================== DAY 7 ====================
    {
        "id": "d7-number-of-islands",
        "track": "sprint",
        "day": 7,
        "order": 1,
        "category": "Graphs & Heaps",
        "title": "Number of Islands",
        "title_zh": "岛屿数量",
        "difficulty": "Medium",
        "source": "LeetCode #200 • 网格 DFS/BFS 必考",
        "tags": ["Graph", "DFS", "BFS", "Matrix"],
        "estimated_mins": 15,
        "description": (
            "给你一个由 `'1'`（陆地）和 `'0'`（水）组成的二维网格 `grid`，请你计算网格中岛屿的数量（上下左右相连）。\n\n"
            "Given an m x n 2D binary grid representing a map of `'1'`s (land) and `'0'`s (water), return the number of islands."
        ),
        "examples": [
            {"input": 'grid = [["1","1","0"],["1","1","0"],["0","0","1"]]', "output": "2"},
        ],
        "hints": [
            "遍历每个格子，遇到 `'1'` 计数 +1，并用 DFS/BFS 将该岛屿所有相连的 `'1'` 标记为 `'0'`（或存入 `visited` 集合）。",
        ],
        "starter_code": (
            "def num_islands(grid: list[list[str]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def num_islands(grid: list[list[str]]) -> int:\n"
            "    if not grid:\n"
            "        return 0\n"
            "    rows, cols = len(grid), len(grid[0])\n"
            "    count = 0\n"
            "    for r in range(rows):\n"
            "        for c in range(cols):\n"
            "            if grid[r][c] == '1':\n"
            "                count += 1\n"
            "                grid[r][c] = '0'\n"
            "                q = deque([(r, c)])\n"
            "                while q:\n"
            "                    cr, cc = q.popleft()\n"
            "                    for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):\n"
            "                        nr, nc = cr + dr, cc + dc\n"
            "                        if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == '1':\n"
            "                            grid[nr][nc] = '0'\n"
            "                            q.append((nr, nc))\n"
            "    return count\n"
        ),
        "complexity": {"time": "O(R · C)", "space": "O(min(R, C)) BFS", "notes": "使用迭代 BFS 可避免大矩阵下的 Python 递归栈溢出（RecursionError）。"},
        "test_cases": [
            {
                "kind": "function",
                "fn_name": "num_islands",
                "args": [[["1", "1", "1", "1", "0"], ["1", "1", "0", "1", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "0", "0", "0"]]],
                "expected": 1,
            },
            {
                "kind": "function",
                "fn_name": "num_islands",
                "args": [[["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]],
                "expected": 3,
            },
        ],
    },
    {
        "id": "d7-course-schedule-ii",
        "track": "sprint",
        "day": 7,
        "order": 2,
        "category": "Graphs & Heaps",
        "title": "Course Schedule II",
        "title_zh": "课程表 II（拓扑排序）",
        "difficulty": "Medium",
        "source": "LeetCode #210 • Apple Jan 2026 (87.5%) & 数据依赖调度必考",
        "tags": ["Graph", "Topological Sort", "BFS"],
        "estimated_mins": 20,
        "description": (
            "总共有 `num_courses` 门课（0 到 num_courses-1）。`prerequisites[i] = [a, b]` 表示修 `a` 之前必须先修 `b`。返回完成所有课程的合法学习顺序；若有环不可能完成，返回空数组 `[]`。\n\n"
            "Return the ordering of courses you should take to finish all courses, or `[]` if a cycle exists."
        ),
        "examples": [
            {"input": "num_courses = 4, prerequisites = [[1,0],[2,0],[3,1],[3,2]]", "output": "[0, 1, 2, 3] or [0, 2, 1, 3]"},
        ],
        "hints": [
            "Kahn 算法（BFS 拓扑排序）：建邻接表 `b -> a` 和入度数组 `indegree[a] += 1`。",
            "将所有 `indegree == 0` 的课程入队，每次出队并把邻居入度 -1，入度归零时入队。若最终结果长度等于 `num_courses` 则合法，否则有环返回 `[]`。",
        ],
        "starter_code": (
            "from collections import defaultdict, deque\n\n"
            "def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict, deque\n\n"
            "def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:\n"
            "    adj = defaultdict(list)\n"
            "    indegree = [0] * num_courses\n"
            "    for a, b in prerequisites:\n"
            "        adj[b].append(a)\n"
            "        indegree[a] += 1\n"
            "    q = deque([i for i in range(num_courses) if indegree[i] == 0])\n"
            "    order = []\n"
            "    while q:\n"
            "        cur = q.popleft()\n"
            "        order.append(cur)\n"
            "        for nxt in adj[cur]:\n"
            "            indegree[nxt] -= 1\n"
            "            if indegree[nxt] == 0:\n"
            "                q.append(nxt)\n"
            "    return order if len(order) == num_courses else []\n"
        ),
        "complexity": {"time": "O(V + E)", "space": "O(V + E)", "notes": "数据工程 DAG 任务调度（Airflow/dbt）在面试中最爱的算法原型。"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "num_courses=4, prerequisites=[[1,0],[2,0],[3,1],[3,2]]",
                "expected_text": "valid topological order of length 4",
                "test_code": (
                    "prereqs = [[1,0],[2,0],[3,1],[3,2]]\n"
                    "order = find_order(4, prereqs)\n"
                    "pos = {c: i for i, c in enumerate(order)}\n"
                    "passed = (len(order) == 4 and set(order) == {0,1,2,3} and all(pos[b] < pos[a] for a, b in prereqs))\n"
                    "actual_str = repr(order)\n"
                    "expected_str = '[0, 1, 2, 3] or [0, 2, 1, 3]'\n"
                ),
            },
            {"kind": "function", "fn_name": "find_order", "args": [2, [[1, 0], [0, 1]]], "expected": []},
            {"kind": "function", "fn_name": "find_order", "args": [1, []], "expected": [0]},
        ],
    },
    {
        "id": "d7-kth-largest",
        "track": "sprint",
        "day": 7,
        "order": 3,
        "category": "Graphs & Heaps",
        "title": "Kth Largest Element in an Array",
        "title_zh": "数组中的第 K 个最大元素",
        "difficulty": "Medium",
        "source": "LeetCode #215 • Meta/Reddit 2026 高频 Heap",
        "tags": ["Heap", "heapq", "Quickselect"],
        "estimated_mins": 15,
        "description": (
            "给定整数数组 `nums` 和整数 `k`，请返回数组中第 `k` 个最大的元素（不是第 k 个不同的元素）。要求不要直接全排序（使用堆或快速选择）。\n\n"
            "Find the kth largest element in an unsorted array."
        ),
        "examples": [
            {"input": "nums = [3, 2, 1, 5, 6, 4], k = 2", "output": "5"},
        ],
        "hints": [
            "维护一个大小为 `k` 的最小堆（`heapq`）：当堆大小超过 `k` 时弹出堆顶最小值。",
            "遍历完成后，堆顶 `heap[0]` 就是第 k 大的元素。",
        ],
        "starter_code": (
            "import heapq\n\n"
            "def find_kth_largest(nums: list[int], k: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import heapq\n\n"
            "def find_kth_largest(nums: list[int], k: int) -> int:\n"
            "    heap = []\n"
            "    for x in nums:\n"
            "        if len(heap) < k:\n"
            "            heapq.heappush(heap, x)\n"
            "        elif x > heap[0]:\n"
            "            heapq.heapreplace(heap, x)\n"
            "    return heap[0]\n"
        ),
        "complexity": {"time": "O(n log k)", "space": "O(k)", "notes": "流式数据场景下最小堆 O(n log k) 比 Quickselect 更实用稳定。"},
        "test_cases": [
            {"kind": "function", "fn_name": "find_kth_largest", "args": [[3, 2, 1, 5, 6, 4], 2], "expected": 5},
            {"kind": "function", "fn_name": "find_kth_largest", "args": [[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], "expected": 4},
        ],
    },
    {
        "id": "d7-merge-k-lists",
        "track": "sprint",
        "day": 7,
        "order": 4,
        "category": "Graphs & Heaps",
        "title": "Merge k Sorted Lists",
        "title_zh": "合并 K 个升序链表",
        "difficulty": "Hard",
        "source": "LeetCode #23 • Google/Databricks 经典多路归并",
        "tags": ["Heap", "Linked List"],
        "estimated_mins": 20,
        "description": (
            "给你一个链表数组 `lists`（每个元素是升序链表的头节点，或列表简化表示时由测试转换），请将所有链表合并到一个升序链表中并返回。\n\n"
            "Merge all `k` sorted linked lists into one sorted linked list."
        ),
        "examples": [
            {"input": "lists = [[1,4,5],[1,3,4],[2,6]]", "output": "[1,1,2,3,4,4,5,6]"},
        ],
        "hints": [
            "将每个非空链表的头节点放入最小堆 `(node.val, idx, node)`。",
            "为什么元祖中间要放 `idx`？因为 Python 在 `node.val` 相同时会比较下一个元素，而 `ListNode` 默认不支持 `<` 比较！",
        ],
        "starter_code": (
            "import heapq\n\n"
            "def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:\n"
            "    # ListNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "import heapq\n\n"
            "def merge_k_lists(lists: list[ListNode | None]) -> ListNode | None:\n"
            "    heap = []\n"
            "    for idx, node in enumerate(lists):\n"
            "        if node:\n"
            "            heapq.heappush(heap, (node.val, idx, node))\n"
            "    dummy = ListNode(0)\n"
            "    tail = dummy\n"
            "    while heap:\n"
            "        _, idx, node = heapq.heappop(heap)\n"
            "        tail.next = node\n"
            "        tail = tail.next\n"
            "        if node.next:\n"
            "            heapq.heappush(heap, (node.next.val, idx, node.next))\n"
            "    return dummy.next\n"
        ),
        "complexity": {"time": "O(N log k)", "space": "O(k)", "notes": "Python heapq 面试高频坑点：用 `(val, tie_breaker, obj)` 防止 TypeError!"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "lists = [[1,4,5],[1,3,4],[2,6]]",
                "expected_text": "[1, 1, 2, 3, 4, 4, 5, 6]",
                "test_code": (
                    "nodes = [build_linked_list(x) for x in [[1,4,5],[1,3,4],[2,6]]]\n"
                    "actual = linked_list_to_list(merge_k_lists(nodes))\n"
                    "expected = [1,1,2,3,4,4,5,6]\n"
                    "passed = (actual == expected)\n"
                    "actual_str = repr(actual)\n"
                    "expected_str = repr(expected)\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": "lists = [[], []]",
                "expected_text": "[]",
                "test_code": (
                    "nodes = [build_linked_list(x) for x in [[], []]]\n"
                    "actual = linked_list_to_list(merge_k_lists(nodes))\n"
                    "passed = (actual == [])\n"
                    "actual_str = repr(actual)\n"
                    "expected_str = '[]'\n"
                ),
            },
        ],
    },

    # ==================== DAY 8 ====================
    {
        "id": "d8-max-subarray",
        "track": "sprint",
        "day": 8,
        "order": 1,
        "category": "Dynamic Programming & Backtracking",
        "title": "Maximum Subarray",
        "title_zh": "最大子数组和（Kadane 算法）",
        "difficulty": "Medium",
        "source": "LeetCode #53 • Apple Jan 2026 (87.5%)",
        "tags": ["DP", "Kadane", "Array"],
        "estimated_mins": 10,
        "description": (
            "给你一个整数数组 `nums`，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。\n\n"
            "Find the contiguous subarray with the largest sum and return its sum."
        ),
        "examples": [
            {"input": "nums = [-2,1,-3,4,-1,2,1,-5,4]", "output": "6", "explanation": "[4,-1,2,1] 的和为 6"},
        ],
        "hints": [
            "Kadane 状态转移：`cur = max(x, cur + x)`，意思是如果前面的累积和是负贡献，就从当前元素 `x` 重新开始。",
        ],
        "starter_code": (
            "def max_subarray(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_subarray(nums: list[int]) -> int:\n"
            "    cur = best = nums[0]\n"
            "    for x in nums[1:]:\n"
            "        cur = max(x, cur + x)\n"
            "        best = max(best, cur)\n"
            "    return best\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "全负数时 `nums[0]` 初始化能正确返回最大负数。"},
        "test_cases": [
            {"kind": "function", "fn_name": "max_subarray", "args": [[-2, 1, -3, 4, -1, 2, 1, -5, 4]], "expected": 6},
            {"kind": "function", "fn_name": "max_subarray", "args": [[1]], "expected": 1},
            {"kind": "function", "fn_name": "max_subarray", "args": [[-3, -2, -5]], "expected": -2},
        ],
    },
    {
        "id": "d8-house-robber",
        "track": "sprint",
        "day": 8,
        "order": 2,
        "category": "Dynamic Programming & Backtracking",
        "title": "House Robber",
        "title_zh": "打家劫舍（1D DP 入门标准题）",
        "difficulty": "Medium",
        "source": "LeetCode #198 • Blind 75",
        "tags": ["DP"],
        "estimated_mins": 12,
        "description": (
            "给定非负整数数组 `nums` 表示每间房的现金金额。相邻的房屋不能在同一晚被盗。返回你能偷窃到的最高金额。\n\n"
            "Return the maximum amount of money you can rob without alerting the police (no two adjacent houses)."
        ),
        "examples": [
            {"input": "nums = [2, 7, 9, 3, 1]", "output": "12", "explanation": "2 + 9 + 1 = 12"},
        ],
        "hints": [
            "`dp[i] = max(dp[i-1], dp[i-2] + nums[i])`，可以用两个滚动变量 `rob1, rob2` 将空间优化到 O(1)。",
        ],
        "starter_code": (
            "def rob(nums: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def rob(nums: list[int]) -> int:\n"
            "    rob1, rob2 = 0, 0\n"
            "    for x in nums:\n"
            "        rob1, rob2 = rob2, max(rob2, rob1 + x)\n"
            "    return rob2\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "1D DP 空间压缩标准写法。"},
        "test_cases": [
            {"kind": "function", "fn_name": "rob", "args": [[1, 2, 3, 1]], "expected": 4},
            {"kind": "function", "fn_name": "rob", "args": [[2, 7, 9, 3, 1]], "expected": 12},
            {"kind": "function", "fn_name": "rob", "args": [[5]], "expected": 5},
        ],
    },
    {
        "id": "d8-coin-change",
        "track": "sprint",
        "day": 8,
        "order": 3,
        "category": "Dynamic Programming & Backtracking",
        "title": "Coin Change",
        "title_zh": "零钱兑换",
        "difficulty": "Medium",
        "source": "LeetCode #322 • 完全背包经典",
        "tags": ["DP", "Knapsack"],
        "estimated_mins": 18,
        "description": (
            "给你一个整数数组 `coins` 表示不同面额的硬币，以及一个整数 `amount` 表示总金额。计算凑成总金额所需的 **最少硬币个数**；如果无法凑成，返回 `-1`。\n\n"
            "Return the fewest number of coins needed to make up `amount`, or `-1` if impossible."
        ),
        "examples": [
            {"input": "coins = [1, 2, 5], amount = 11", "output": "3", "explanation": "5 + 5 + 1 = 11"},
        ],
        "hints": [
            "定义 `dp[a]` 为凑出金额 `a` 的最少硬币数，初始化为 `amount + 1`（代表无穷大），`dp[0] = 0`。",
            "对 `a` 从 `1` 到 `amount`，枚举每枚硬币 `c <= a`：`dp[a] = min(dp[a], dp[a - c] + 1)`。",
        ],
        "starter_code": (
            "def coin_change(coins: list[int], amount: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def coin_change(coins: list[int], amount: int) -> int:\n"
            "    INF = amount + 1\n"
            "    dp = [INF] * (amount + 1)\n"
            "    dp[0] = 0\n"
            "    for a in range(1, amount + 1):\n"
            "        for c in coins:\n"
            "            if c <= a:\n"
            "                dp[a] = min(dp[a], dp[a - c] + 1)\n"
            "    return dp[amount] if dp[amount] != INF else -1\n"
        ),
        "complexity": {"time": "O(amount · len(coins))", "space": "O(amount)", "notes": "面试必考 DP 之一，贪心（每次拿最大硬币）对 [1,3,4] 凑 6 会失效！"},
        "test_cases": [
            {"kind": "function", "fn_name": "coin_change", "args": [[1, 2, 5], 11], "expected": 3},
            {"kind": "function", "fn_name": "coin_change", "args": [[2], 3], "expected": -1},
            {"kind": "function", "fn_name": "coin_change", "args": [[1], 0], "expected": 0},
            {"kind": "function", "fn_name": "coin_change", "args": [[1, 3, 4], 6], "expected": 2},
        ],
    },
    {
        "id": "d8-subsets",
        "track": "sprint",
        "day": 8,
        "order": 4,
        "category": "Dynamic Programming & Backtracking",
        "title": "Subsets",
        "title_zh": "子集（回溯模板）",
        "difficulty": "Medium",
        "source": "LeetCode #78 • 回溯经典模板",
        "tags": ["Backtracking", "Recursion"],
        "estimated_mins": 15,
        "description": (
            "给你一个整数数组 `nums`（元素互不相同），返回该数组所有可能的子集（幂集），解集不能包含重复的子集。\n\n"
            "Given an integer array `nums` of unique elements, return all possible subsets (the power set)."
        ),
        "examples": [
            {"input": "nums = [1, 2, 3]", "output": "[[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]"},
        ],
        "hints": [
            "回溯函数 `backtrack(start, path)`：每次进入函数先把 `path[:]` 加入结果，然后从 `start` 开始循环选择元素并递归 `i + 1`，最后 `path.pop()`。",
        ],
        "starter_code": (
            "def subsets(nums: list[int]) -> list[list[int]]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def subsets(nums: list[int]) -> list[list[int]]:\n"
            "    res = []\n"
            "    path = []\n"
            "    def backtrack(start: int):\n"
            "        res.append(path[:])\n"
            "        for i in range(start, len(nums)):\n"
            "            path.append(nums[i])\n"
            "            backtrack(i + 1)\n"
            "            path.pop()\n"
            "    backtrack(0)\n"
            "    return res\n"
        ),
        "complexity": {"time": "O(n · 2ⁿ)", "space": "O(n) 递归栈", "notes": "一定要写 `path[:]` 或 `path.copy()`，否则结果里全是指向同一个可变 list 的引用！"},
        "test_cases": [
            {
                "kind": "unordered_list",
                "fn_name": "subsets",
                "args": [[1, 2, 3]],
                "expected": [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]],
            },
            {"kind": "unordered_list", "fn_name": "subsets", "args": [[0]], "expected": [[], [0]]},
        ],
    },

    # ==================== DAY 9 ====================
    {
        "id": "d9-de-log-aggregation",
        "track": "sprint",
        "day": 9,
        "order": 1,
        "category": "Pythonic Practical & DE/DS",
        "title": "Pure-Python Event Log Aggregation (No Pandas)",
        "title_zh": "纯 Python 日志聚合（Meta DE 高频无 Pandas 题）",
        "difficulty": "Medium",
        "source": "Reddit r/dataengineering 2025–2026 • Meta DE Style",
        "tags": ["Pure Python", "defaultdict", "Data Engineering"],
        "estimated_mins": 18,
        "description": (
            "Reddit 数据工程面试高频提醒：很多公司禁止用 Pandas/NumPy，专门考察原生 Python 字典与集合操作。\n\n"
            "给定一组事件记录 `events`，每条为字典 `{'user_id': str, 'page': str, 'duration': int}`。\n"
            "请返回一个字典，键为 `user_id`，值为 `{'total_duration': int, 'unique_pages': int}`；忽略 `duration` 为 `None` 或 `< 0` 的脏数据，若某用户所有记录都无效则不出现在结果中。\n\n"
            "Aggregate valid events (`duration is not None and duration >= 0`) per user without pandas."
        ),
        "examples": [
            {
                "input": "[{'user_id':'u1','page':'home','duration':10}, {'user_id':'u1','page':'home','duration':5}, {'user_id':'u1','page':'cart','duration':-1}]",
                "output": "{'u1': {'total_duration': 15, 'unique_pages': 2}}",
                "explanation": "page='cart' 的 duration=-1 无效被忽略，但若有效需去重统计 unique_pages",
            }
        ],
        "hints": [
            "使用 `defaultdict(lambda: {'duration': 0, 'pages': set()})`。",
            "最后用字典推导式把 `pages` 集合转为 `len(pages)`。",
        ],
        "starter_code": (
            "from collections import defaultdict\n\n"
            "def aggregate_events(events: list[dict]) -> dict[str, dict[str, int]]:\n"
            "    # Do not use pandas\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict\n\n"
            "def aggregate_events(events: list[dict]) -> dict[str, dict[str, int]]:\n"
            "    acc = defaultdict(lambda: {'total_duration': 0, 'pages': set()})\n"
            "    for ev in events:\n"
            "        dur = ev.get('duration')\n"
            "        if dur is None or dur < 0:\n"
            "            continue\n"
            "        uid = ev['user_id']\n"
            "        acc[uid]['total_duration'] += dur\n"
            "        acc[uid]['pages'].add(ev['page'])\n"
            "    return {\n"
            "        uid: {'total_duration': v['total_duration'], 'unique_pages': len(v['pages'])}\n"
            "        for uid, v in acc.items()\n"
            "    }\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "考察边界判断（`None` vs `0`）、嵌套字典和集合去重。"},
        "test_cases": [
            {
                "kind": "function",
                "fn_name": "aggregate_events",
                "args": [[
                    {"user_id": "u1", "page": "home", "duration": 10},
                    {"user_id": "u1", "page": "home", "duration": 5},
                    {"user_id": "u1", "page": "cart", "duration": -1},
                    {"user_id": "u2", "page": "checkout", "duration": None},
                    {"user_id": "u3", "page": "home", "duration": 0},
                ]],
                "expected": {
                    "u1": {"total_duration": 15, "unique_pages": 1},
                    "u3": {"total_duration": 0, "unique_pages": 1},
                },
            }
        ],
    },
    {
        "id": "d9-rate-limiter",
        "track": "sprint",
        "day": 9,
        "order": 2,
        "category": "Pythonic Practical & DE/DS",
        "title": "Sliding Window Rate Limiter",
        "title_zh": "滑动窗口限流器（2026 实用设计题）",
        "difficulty": "Medium",
        "source": "Reddit r/leetcode 2026 • Practical Design",
        "tags": ["Design", "deque", "Sliding Window"],
        "estimated_mins": 20,
        "description": (
            "实现一个按用户限流的 `RateLimiter(max_requests, window_seconds)`：\n"
            "- `allow(user_id: str, timestamp: float) -> bool`：在滑动时间窗口 `(timestamp - window_seconds, timestamp]`（左开右闭，即刚好相距 `window_seconds` 秒的旧请求已过期）内，如果该用户的请求数严格小于 `max_requests`，则记录本次请求并返回 `True`；否则不记录并返回 `False`。\n\n"
            "Implement a per-user sliding window `RateLimiter`."
        ),
        "examples": [
            {"input": "max_requests=2, window=10: allow('u1', 1)->True, allow('u1', 5)->True, allow('u1', 8)->False, allow('u1', 11)->True", "output": "[null, true, true, false, true]"},
        ],
        "hints": [
            "为每个 `user_id` 维护一个 `deque` 存储被放行的请求时间戳。",
            "每次调用 `allow` 时，先 `while q and q[0] <= timestamp - self.window: q.popleft()` 淘汰过期请求，再判断 `len(q) < self.max_requests`。",
        ],
        "starter_code": (
            "from collections import defaultdict, deque\n\n"
            "class RateLimiter:\n"
            "    def __init__(self, max_requests: int, window_seconds: float):\n"
            "        pass\n\n"
            "    def allow(self, user_id: str, timestamp: float) -> bool:\n"
            "        pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict, deque\n\n"
            "class RateLimiter:\n"
            "    def __init__(self, max_requests: int, window_seconds: float):\n"
            "        self.max_requests = max_requests\n"
            "        self.window = window_seconds\n"
            "        self.hits = defaultdict(deque)\n\n"
            "    def allow(self, user_id: str, timestamp: float) -> bool:\n"
            "        q = self.hits[user_id]\n"
            "        cutoff = timestamp - self.window\n"
            "        while q and q[0] <= cutoff:\n"
            "            q.popleft()\n"
            "        if len(q) < self.max_requests:\n"
            "            q.append(timestamp)\n"
            "            return True\n"
            "        return False\n"
        ),
        "complexity": {"time": "均摊 O(1)", "space": "O(U · max_requests)", "notes": "被拒绝的请求不应入队，这是面试常见陷阱。"},
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "RateLimiter",
                "ops": ["RateLimiter", "allow", "allow", "allow", "allow", "allow"],
                "args": [[2, 10], ["u1", 1], ["u1", 5], ["u1", 8], ["u1", 11], ["u2", 11]],
                "expected": [None, True, True, False, True, True],
            }
        ],
    },
    {
        "id": "d9-python-idioms-sort",
        "track": "sprint",
        "day": 9,
        "order": 3,
        "category": "Pythonic Practical & DE/DS",
        "title": "Multi-Key Sorting & Generator Pipeline",
        "title_zh": "多条件自定义排序与生成器数据流",
        "difficulty": "Easy",
        "source": "Reddit r/dataengineering 2025–2026 高频 Python 语法",
        "tags": ["sorted", "Dict Comprehension", "Generator"],
        "estimated_mins": 12,
        "description": (
            "Reddit 面试官吐槽高频挂点：很多人会写列表推导，却写不利索多条件 `sorted(..., key=...)` 和字典推导。\n\n"
            "给定商品列表 `items = [{'name': str, 'category': str, 'price': float, 'rating': float}, ...]`：\n"
            "1. 过滤掉 `price <= 0` 的商品；\n"
            "2. 按 `category` 升序、同类别按 `rating` 降序、同评分按 `price` 升序、再按 `name` 升序排序；\n"
            "3. 返回排序后的商品名列表 `list[str]`。\n\n"
            "Filter valid items (`price > 0`) and sort by `(category asc, rating desc, price asc, name asc)` returning item names."
        ),
        "examples": [
            {"input": "[{'name':'b','category':'A','price':10,'rating':4.5}, {'name':'a','category':'A','price':8,'rating':4.5}]", "output": "['a', 'b']"},
        ],
        "hints": [
            "数值降序可以在 `key` 元组里取负号：`(x['category'], -x['rating'], x['price'], x['name'])`。",
        ],
        "starter_code": (
            "def rank_products(items: list[dict]) -> list[str]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def rank_products(items: list[dict]) -> list[str]:\n"
            "    valid = (it for it in items if it['price'] > 0)\n"
            "    ordered = sorted(\n"
            "        valid,\n"
            "        key=lambda x: (x['category'], -x['rating'], x['price'], x['name']),\n"
            "    )\n"
            "    return [it['name'] for it in ordered]\n"
        ),
        "complexity": {"time": "O(n log n)", "space": "O(n)", "notes": "使用生成器表达式 `(it for it in ...)` 传入 `sorted` 节省中间列表内存。"},
        "test_cases": [
            {
                "kind": "function",
                "fn_name": "rank_products",
                "args": [[
                    {"name": "b", "category": "A", "price": 10, "rating": 4.5},
                    {"name": "a", "category": "A", "price": 8, "rating": 4.5},
                    {"name": "c", "category": "A", "price": 0, "rating": 5.0},
                    {"name": "d", "category": "B", "price": 5, "rating": 3.0},
                ]],
                "expected": ["a", "b", "d"],
            }
        ],
    },
    {
        "id": "d9-stats-streaming",
        "track": "sprint",
        "day": 9,
        "order": 4,
        "category": "Pythonic Practical & DE/DS",
        "title": "Streaming Moving Average & Bootstrap CI",
        "title_zh": "统计函数手写：滑动均值与 Bootstrap 置信区间",
        "difficulty": "Medium",
        "source": "Reddit r/datascience Oct 2026 (30% 面试考统计函数手写!)",
        "tags": ["Statistics", "Design", "NumPy/Random"],
        "estimated_mins": 18,
        "description": (
            "2026 年 10 月 Reddit r/datascience 总结：Big Tech DS 编程轮中 30% 考“把统计概念写成函数”。\n\n"
            "请实现函数 `bootstrap_mean_ci(data: list[float], n_boot: int = 1000, alpha: float = 0.05, seed: int = 42) -> tuple[float, float]`：\n"
            "使用 `np.random.default_rng(seed)`（可复现）有放回重采样 `n_boot` 次，每次采样长度等于 `len(data)`，计算每次样本均值，返回置信区间 `(lower, upper)`（即分位数 `alpha/2` 和 `1 - alpha/2`）。\n\n"
            "Compute the `(1 - alpha)` bootstrap confidence interval for the sample mean."
        ),
        "examples": [
            {"input": "data = [10, 12, 14, 16, 18], n_boot = 1000, alpha = 0.05, seed = 42", "output": "(~11.6, ~16.4)"},
        ],
        "hints": [
            "用 `rng = np.random.default_rng(seed)` 和 `arr = np.asarray(data, dtype=float)`。",
            "向量化技巧：`samples = rng.choice(arr, size=(n_boot, len(arr)), replace=True)`，然后 `means = samples.mean(axis=1)`，再用 `np.percentile(means, [100 * alpha / 2, 100 * (1 - alpha / 2)])`！",
        ],
        "starter_code": (
            "import numpy as np\n\n"
            "def bootstrap_mean_ci(\n"
            "    data: list[float],\n"
            "    n_boot: int = 1000,\n"
            "    alpha: float = 0.05,\n"
            "    seed: int = 42,\n"
            ") -> tuple[float, float]:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import numpy as np\n\n"
            "def bootstrap_mean_ci(\n"
            "    data: list[float],\n"
            "    n_boot: int = 1000,\n"
            "    alpha: float = 0.05,\n"
            "    seed: int = 42,\n"
            ") -> tuple[float, float]:\n"
            "    arr = np.asarray(data, dtype=float)\n"
            "    rng = np.random.default_rng(seed)\n"
            "    samples = rng.choice(arr, size=(n_boot, len(arr)), replace=True)\n"
            "    boot_means = samples.mean(axis=1)\n"
            "    lo, hi = np.percentile(boot_means, [100 * (alpha / 2), 100 * (1 - alpha / 2)])\n"
            "    return (float(lo), float(hi))\n"
        ),
        "complexity": {"time": "O(n_boot · n)", "space": "O(n_boot · n)", "notes": "向量化 2D `rng.choice` 比写 Python `for _ in range(n_boot)` 快 20 倍，面试极加分！"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "data=[10, 12, 14, 16, 18], n_boot=2000, alpha=0.05, seed=42",
                "expected_text": "tuple (lo, hi) around 11.6..16.4 with lo < 14.0 < hi",
                "test_code": (
                    "lo, hi = bootstrap_mean_ci([10, 12, 14, 16, 18], 2000, 0.05, 42)\n"
                    "passed = isinstance(lo, float) and isinstance(hi, float) and (10.5 <= lo <= 12.8) and (15.2 <= hi <= 17.5)\n"
                    "actual_str = repr((round(lo, 3), round(hi, 3)))\n"
                    "expected_str = 'lo in [10.5, 12.8], hi in [15.2, 17.5]'\n"
                ),
            }
        ],
    },

    # ==================== DAY 10 ====================
    {
        "id": "d10-product-except-self",
        "track": "sprint",
        "day": 10,
        "order": 1,
        "category": "Mock & Bug-Hunt Sprint",
        "title": "Product of Array Except Self",
        "title_zh": "除自身以外数组的乘积",
        "difficulty": "Medium",
        "source": "LeetCode #238 • Apple Jan 2026 (62.5%) & Blind 75",
        "tags": ["Array", "Prefix/Suffix"],
        "estimated_mins": 15,
        "description": (
            "给你一个整数数组 `nums`，返回数组 `answer`，其中 `answer[i]` 等于 `nums` 中除 `nums[i]` 之外其余各元素的乘积。要求 **不要使用除法**，且时间复杂度为 O(n)。\n\n"
            "Return an array where `answer[i]` equals the product of all elements except `nums[i]`, without using division, in O(n) time."
        ),
        "examples": [
            {"input": "nums = [1, 2, 3, 4]", "output": "[24, 12, 8, 6]"},
        ],
        "hints": [
            "每个位置的结果 = 左侧所有元素乘积 * 右侧所有元素乘积。",
            "先从左到右把前缀积写入 `res[i]`，再用一个滚动变量 `suffix = 1` 从右到左乘进 `res[i]`，额外空间 O(1)。",
        ],
        "starter_code": (
            "def product_except_self(nums: list[int]) -> list[int]:\n"
            "    # Do not use division\n"
            "    pass\n"
        ),
        "solution_code": (
            "def product_except_self(nums: list[int]) -> list[int]:\n"
            "    n = len(nums)\n"
            "    res = [1] * n\n"
            "    prefix = 1\n"
            "    for i in range(n):\n"
            "        res[i] = prefix\n"
            "        prefix *= nums[i]\n"
            "    suffix = 1\n"
            "    for i in range(n - 1, -1, -1):\n"
            "        res[i] *= suffix\n"
            "        suffix *= nums[i]\n"
            "    return res\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1) 额外空间", "notes": "优雅处理了数组中包含 0 的情况。"},
        "test_cases": [
            {"kind": "function", "fn_name": "product_except_self", "args": [[1, 2, 3, 4]], "expected": [24, 12, 8, 6]},
            {"kind": "function", "fn_name": "product_except_self", "args": [[-1, 1, 0, -3, 3]], "expected": [0, 0, 9, 0, 0]},
        ],
    },
    {
        "id": "d10-trie",
        "track": "sprint",
        "day": 10,
        "order": 2,
        "category": "Mock & Bug-Hunt Sprint",
        "title": "Implement Trie (Prefix Tree)",
        "title_zh": "实现 Trie（前缀树）",
        "difficulty": "Medium",
        "source": "LeetCode #208 • Apple Add&Search / Amazon 自动补全",
        "tags": ["Trie", "Design"],
        "estimated_mins": 18,
        "description": (
            "实现前缀树 `Trie`：\n"
            "- `insert(word: str) -> None` 插入字符串\n"
            "- `search(word: str) -> bool` 判断完整单词是否存在\n"
            "- `startsWith(prefix: str) -> bool` 判断是否存在以 `prefix` 为前缀的单词\n\n"
            "Implement a Trie with `insert`, `search`, and `startsWith`."
        ),
        "examples": [
            {"input": 'insert("apple"), search("apple")->True, search("app")->False, startsWith("app")->True', "output": "[null, null, true, false, true]"},
        ],
        "hints": [
            "节点可用轻量类（`children = {}`, `is_end = False`）或直接嵌套字典。",
        ],
        "starter_code": (
            "class Trie:\n"
            "    def __init__(self):\n"
            "        pass\n\n"
            "    def insert(self, word: str) -> None:\n"
            "        pass\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        pass\n\n"
            "    def startsWith(self, prefix: str) -> bool:\n"
            "        pass\n"
        ),
        "solution_code": (
            "class Trie:\n"
            "    def __init__(self):\n"
            "        self.root = {}\n\n"
            "    def insert(self, word: str) -> None:\n"
            "        node = self.root\n"
            "        for ch in word:\n"
            "            node = node.setdefault(ch, {})\n"
            "        node['$'] = True\n\n"
            "    def search(self, word: str) -> bool:\n"
            "        node = self.root\n"
            "        for ch in word:\n"
            "            if ch not in node:\n"
            "                return False\n"
            "            node = node[ch]\n"
            "        return '$' in node\n\n"
            "    def startsWith(self, prefix: str) -> bool:\n"
            "        node = self.root\n"
            "        for ch in prefix:\n"
            "            if ch not in node:\n"
            "                return False\n"
            "            node = node[ch]\n"
            "        return True\n"
        ),
        "complexity": {"time": "O(L) 每次操作", "space": "O(总字符数)", "notes": "嵌套字典 + 哨兵键 `'$'` 在面试中只需 20 行就能写完。"},
        "test_cases": [
            {
                "kind": "class_ops",
                "class_name": "Trie",
                "ops": ["Trie", "insert", "search", "search", "startsWith", "insert", "search"],
                "args": [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]],
                "expected": [None, None, True, False, True, None, True],
            }
        ],
    },
    {
        "id": "d10-bug-hunt",
        "track": "sprint",
        "day": 10,
        "order": 3,
        "category": "Mock & Bug-Hunt Sprint",
        "title": "Code Review & Debug: Fix Broken Python Batch Processor",
        "title_zh": "2026 新题型：Python 代码排错与重构 (Code Review)",
        "difficulty": "Medium",
        "source": "Reddit r/leetcode & Microsoft 2026 Debugging Round",
        "tags": ["Debugging", "Python Gotchas", "Code Review"],
        "estimated_mins": 15,
        "description": (
            "2026 微软、Amazon OA 及初创公司高频新增“Debugging / Code Review”环节！\n"
            "下面的 `add_to_batch` 和 `normalize_scores` 存在 **3 个经典 Python Bug**：\n"
            "1. **可变默认参数陷阱**（Mutable Default Argument）：每次不传 `batch` 调用会污染后续调用；\n"
            "2. **遍历列表时原地删除元素**（Mutating list while iterating）：导致跳过元素或边界错误；\n"
            "3. **全相等分数时除以 0**（ZeroDivisionError）：当 `max == min`（或空列表）时崩溃（全相等非空应返回 `[0.0, ...]`）。\n\n"
            "请修复 starter code 中的全部 Bug！"
        ),
        "examples": [
            {"input": "add_to_batch('a'); add_to_batch('b') -> ['b']; normalize_scores([5, 5, None]) -> [0.0, 0.0]", "output": "Fixed without side effects or ZeroDivisionError"},
        ],
        "hints": [
            "把默认参数改为 `batch: list | None = None`，内部写 `if batch is None: batch = []`。",
            "过滤 `None` 请用列表推导式 `[x for x in scores if x is not None]`；再判断 `span = hi - lo`，若 `span == 0` 返回 `[0.0] * len(clean)`。",
        ],
        "starter_code": (
            "def add_to_batch(item: str, batch: list[str] = []) -> list[str]:\n"
            "    batch.append(item)\n"
            "    return batch\n\n"
            "def normalize_scores(scores: list[float | None]) -> list[float]:\n"
            "    # Remove None values and min-max scale to [0.0, 1.0]\n"
            "    for s in scores:\n"
            "        if s is None:\n"
            "            scores.remove(s)\n"
            "    lo, hi = min(scores), max(scores)\n"
            "    return [(x - lo) / (hi - lo) for x in scores]\n"
        ),
        "solution_code": (
            "def add_to_batch(item: str, batch: list[str] | None = None) -> list[str]:\n"
            "    if batch is None:\n"
            "        batch = []\n"
            "    batch.append(item)\n"
            "    return batch\n\n"
            "def normalize_scores(scores: list[float | None]) -> list[float]:\n"
            "    clean = [float(x) for x in scores if x is not None]\n"
            "    if not clean:\n"
            "        return []\n"
            "    lo, hi = min(clean), max(clean)\n"
            "    span = hi - lo\n"
            "    if span == 0:\n"
            "        return [0.0] * len(clean)\n"
            "    return [(x - lo) / span for x in clean]\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "不修改调用方传入的列表、不用可变默认参数、防御除零和空输入，是 Senior/DE Code Review 必看项。"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "add_to_batch('a'), add_to_batch('b'), normalize_scores([None, None, 5, 5]), normalize_scores([])",
                "expected_text": "isolated batches, [0.0, 0.0], []",
                "test_code": (
                    "b1 = add_to_batch('a')\n"
                    "b2 = add_to_batch('b')\n"
                    "raw = [None, None, 10, 20]\n"
                    "norm1 = normalize_scores(raw)\n"
                    "norm2 = normalize_scores([5, 5, None])\n"
                    "norm3 = normalize_scores([])\n"
                    "passed = (b1 == ['a'] and b2 == ['b'] and raw == [None, None, 10, 20] and norm1 == [0.0, 1.0] and norm2 == [0.0, 0.0] and norm3 == [])\n"
                    "actual_str = repr({'b1': b1, 'b2': b2, 'raw': raw, 'norm1': norm1, 'norm2': norm2, 'norm3': norm3})\n"
                    "expected_str = \"b1=['a'], b2=['b'], raw unchanged, norm1=[0.0, 1.0], norm2=[0.0, 0.0], norm3=[]\"\n"
                ),
            }
        ],
    },
    {
        "id": "d10-subarray-sum-k",
        "track": "sprint",
        "day": 10,
        "order": 4,
        "category": "Mock & Bug-Hunt Sprint",
        "title": "Subarray Sum Equals K",
        "title_zh": "和为 K 的子数组（前缀和 + 哈希）",
        "difficulty": "Medium",
        "source": "LeetCode #560 • Meta 最高频之一",
        "tags": ["Prefix Sum", "Hash Map"],
        "estimated_mins": 18,
        "description": (
            "给你一个整数数组 `nums`（可能包含负数和 0）和一个整数 `k`，请你统计并返回该数组中和为 `k` 的连续子数组的个数。\n\n"
            "Return the total number of continuous subarrays whose sum equals `k`."
        ),
        "examples": [
            {"input": "nums = [1, 1, 1], k = 2", "output": "2"},
            {"input": "nums = [1, -1, 0], k = 0", "output": "3"},
        ],
        "hints": [
            "因为有负数，滑动窗口不能用！必须用 **前缀和 + 哈希表**。",
            "初始化 `prefix_counts = {0: 1}`，累加 `cur_sum += x`，若 `cur_sum - k` 之前出现过，累加其次数。",
        ],
        "starter_code": (
            "from collections import defaultdict\n\n"
            "def subarray_sum(nums: list[int], k: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import defaultdict\n\n"
            "def subarray_sum(nums: list[int], k: int) -> int:\n"
            "    counts = defaultdict(int)\n"
            "    counts[0] = 1\n"
            "    cur_sum = 0\n"
            "    ans = 0\n"
            "    for x in nums:\n"
            "        cur_sum += x\n"
            "        ans += counts[cur_sum - k]\n"
            "        counts[cur_sum] += 1\n"
            "    return ans\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(n)", "notes": "为什么不能用滑动窗口？因为负数会让窗口和失去单调性。面试必解释这一点。"},
        "test_cases": [
            {"kind": "function", "fn_name": "subarray_sum", "args": [[1, 1, 1], 2], "expected": 2},
            {"kind": "function", "fn_name": "subarray_sum", "args": [[1, 2, 3], 3], "expected": 2},
            {"kind": "function", "fn_name": "subarray_sum", "args": [[1, -1, 0], 0], "expected": 3},
        ],
    },
    # ==================== DAY 11 ====================
    {
        "id": "d11-max-profit",
        "track": "sprint",
        "day": 11,
        "order": 1,
        "category": "Arrays & Greedy",
        "title": "Best Time to Buy and Sell Stock",
        "title_zh": "买卖股票的最佳时机",
        "difficulty": "Easy",
        "source": "LeetCode #121 • Top 100 必背",
        "tags": ["Array", "Greedy", "One Pass"],
        "estimated_mins": 10,
        "description": (
            "给定一个数组 `prices`，它的第 `i` 个元素 `prices[i]` 表示一支给定股票第 `i` 天的价格。你只能选择某一天买入，并在未来的某一天卖出，设计一个算法来计算你所能获取的最大利润。返回你可以从这笔交易中获取的最大利润。如果你不能获取任何利润，返回 `0`。\n\n"
            "You are given an array `prices` where `prices[i]` is the price of a given stock on the `i`th day. You want to maximize your profit by choosing a single day to buy one stock and a different day in the future to sell it. Return the maximum profit you can achieve. If no profit is possible, return 0."
        ),
        "examples": [
            {"input": "prices = [7, 1, 5, 3, 6, 4]", "output": "5", "explanation": "第 2 天买入（价格 1），第 5 天卖出（价格 6），利润 6 - 1 = 5"},
            {"input": "prices = [7, 6, 4, 3, 1]", "output": "0", "explanation": "价格一路下跌，不交易利润为 0"},
        ],
        "hints": [
            "维护到目前为止的最低买入价 `min_price`，每天用 `price - min_price` 更新最大利润。",
            "一次遍历即可：先算今天卖出的利润，再更新最低价——顺序不能反。",
        ],
        "starter_code": (
            "def max_profit(prices: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_profit(prices: list[int]) -> int:\n"
            "    min_price = float('inf')\n"
            "    best = 0\n"
            "    for price in prices:\n"
            "        best = max(best, price - min_price)\n"
            "        min_price = min(min_price, price)\n"
            "    return best\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "经典一遍扫描：最低价 + 最大利润两个变量。Follow-up（多次交易）见 LeetCode #122。"},
        "test_cases": [
            {"kind": "function", "fn_name": "max_profit", "args": [[7, 1, 5, 3, 6, 4]], "expected": 5},
            {"kind": "function", "fn_name": "max_profit", "args": [[7, 6, 4, 3, 1]], "expected": 0},
            {"kind": "function", "fn_name": "max_profit", "args": [[2, 4, 1]], "expected": 2},
            {"kind": "function", "fn_name": "max_profit", "args": [[1]], "expected": 0},
        ],
    },
    {
        "id": "d11-climb-stairs",
        "track": "sprint",
        "day": 11,
        "order": 2,
        "category": "Dynamic Programming",
        "title": "Climbing Stairs",
        "title_zh": "爬楼梯",
        "difficulty": "Easy",
        "source": "LeetCode #70 • DP 入门必会",
        "tags": ["DP", "Fibonacci"],
        "estimated_mins": 8,
        "description": (
            "假设你正在爬楼梯。需要 `n` 阶你才能到达楼顶。每次你可以爬 `1` 或 `2` 个台阶。你有多少种不同的方法可以爬到楼顶？\n\n"
            "You are climbing a staircase. It takes `n` steps to reach the top. Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?"
        ),
        "examples": [
            {"input": "n = 2", "output": "2", "explanation": "1 + 1 或 2"},
            {"input": "n = 3", "output": "3", "explanation": "1 + 1 + 1、1 + 2、2 + 1"},
        ],
        "hints": [
            "到达第 n 阶的方法数 = 到达第 n-1 阶的方法数 + 到达第 n-2 阶的方法数——这就是斐波那契数列。",
            "只需两个变量滚动更新，不需要数组：`a, b = b, a + b`。",
        ],
        "starter_code": (
            "def climb_stairs(n: int) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def climb_stairs(n: int) -> int:\n"
            "    a, b = 1, 1\n"
            "    for _ in range(n - 1):\n"
            "        a, b = b, a + b\n"
            "    return b\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "递归 + 记忆化也可以，但滚动变量是面试最简洁写法；n=30 时答案 1346269。"},
        "test_cases": [
            {"kind": "function", "fn_name": "climb_stairs", "args": [2], "expected": 2},
            {"kind": "function", "fn_name": "climb_stairs", "args": [3], "expected": 3},
            {"kind": "function", "fn_name": "climb_stairs", "args": [5], "expected": 8},
            {"kind": "function", "fn_name": "climb_stairs", "args": [1], "expected": 1},
            {"kind": "function", "fn_name": "climb_stairs", "args": [30], "expected": 1346269},
        ],
    },
    {
        "id": "d11-valid-anagram",
        "track": "sprint",
        "day": 11,
        "order": 3,
        "category": "Arrays & Hashing",
        "title": "Valid Anagram",
        "title_zh": "有效的字母异位词",
        "difficulty": "Easy",
        "source": "LeetCode #242 • Hash 入门",
        "tags": ["Hash Map", "String", "Counter"],
        "estimated_mins": 8,
        "description": (
            "给定两个字符串 `s` 和 `t`，编写一个函数来判断 `t` 是否是 `s` 的字母异位词：两个字符串包含相同的字母、且每个字母出现次数相同。\n\n"
            "Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`, and `False` otherwise."
        ),
        "examples": [
            {"input": 's = "anagram", t = "nagaram"', "output": "true"},
            {"input": 's = "rat", t = "car"', "output": "false"},
        ],
        "hints": [
            "先比较长度：长度不同直接返回 False。",
            "`collections.Counter(s) == Counter(t)` 一行搞定；进阶：只用一个 Counter，遍历 t 做减法，出现负数即返回 False。",
        ],
        "starter_code": (
            "from collections import Counter\n\n"
            "def is_anagram(s: str, t: str) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import Counter\n\n"
            "def is_anagram(s: str, t: str) -> bool:\n"
            "    if len(s) != len(t):\n"
            "        return False\n"
            "    return Counter(s) == Counter(t)\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "字母表只有 26 个小写字母时空间可视为 O(1)；follow-up：进阶要求只用 O(1) 额外空间可用 26 位计数数组。"},
        "test_cases": [
            {"kind": "function", "fn_name": "is_anagram", "args": ["anagram", "nagaram"], "expected": True},
            {"kind": "function", "fn_name": "is_anagram", "args": ["rat", "car"], "expected": False},
            {"kind": "function", "fn_name": "is_anagram", "args": ["a", "ab"], "expected": False},
            {"kind": "function", "fn_name": "is_anagram", "args": ["", ""], "expected": True},
        ],
    },
    {
        "id": "d11-linked-list-cycle",
        "track": "sprint",
        "day": 11,
        "order": 4,
        "category": "Linked Lists & OOP Design",
        "title": "Linked List Cycle",
        "title_zh": "环形链表",
        "difficulty": "Easy",
        "source": "LeetCode #141 • 快慢指针经典",
        "tags": ["Linked List", "Two Pointers", "Floyd"],
        "estimated_mins": 10,
        "description": (
            "给你一个链表的头节点 `head`，判断链表中是否有环。如果链表中有某个节点，可以通过连续跟踪 `next` 指针再次到达，则链表中存在环。节点类 `ListNode(val=0, next=None)` 已预置。\n\n"
            "Given `head`, the head of a linked list, determine if the linked list has a cycle in it."
        ),
        "examples": [
            {"input": "head = [3, 2, 0, -4], pos = 1", "output": "true", "explanation": "尾节点 -4 连回下标 1 的节点 2，形成环"},
            {"input": "head = [1], pos = -1", "output": "false", "explanation": "没有环"},
        ],
        "hints": [
            "用快慢指针（Floyd 判圈）：slow 每次走 1 步，fast 每次走 2 步；如果有环，两者终会相遇。",
            "注意边界：空链表或只有一个节点且无自环时返回 False；快指针每步都要检查 `fast and fast.next`。",
        ],
        "starter_code": (
            "def has_cycle(head: ListNode | None) -> bool:\n"
            "    # ListNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "def has_cycle(head: ListNode | None) -> bool:\n"
            "    slow = fast = head\n"
            "    while fast and fast.next:\n"
            "        slow = slow.next\n"
            "        fast = fast.next.next\n"
            "        if slow is fast:\n"
            "            return True\n"
            "    return False\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "Follow-up：用 `id()` 集合判环需要 O(n) 空间；Floyd 只需 O(1)。进阶 #142 可进一步求环的入口。"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "head = [3, 2, 0, -4], pos = 1 (tail links back to node 2)",
                "expected_text": "True",
                "test_code": (
                    "head = build_linked_list([3, 2, 0, -4])\n"
                    "tail = head\n"
                    "while tail.next:\n"
                    "    tail = tail.next\n"
                    "tail.next = head.next\n"
                    "res = has_cycle(head)\n"
                    "passed = res is True\n"
                    "actual_str = repr(res)\n"
                    "expected_str = 'True'\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": "head = [1, 2], pos = 0 (tail links back to head)",
                "expected_text": "True",
                "test_code": (
                    "head = build_linked_list([1, 2])\n"
                    "tail = head\n"
                    "while tail.next:\n"
                    "    tail = tail.next\n"
                    "tail.next = head\n"
                    "res = has_cycle(head)\n"
                    "passed = res is True\n"
                    "actual_str = repr(res)\n"
                    "expected_str = 'True'\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": "head = [1], pos = -1 (no cycle)",
                "expected_text": "False",
                "test_code": (
                    "head = build_linked_list([1])\n"
                    "res = has_cycle(head)\n"
                    "passed = res is False\n"
                    "actual_str = repr(res)\n"
                    "expected_str = 'False'\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": "head = [] (empty list)",
                "expected_text": "False",
                "test_code": (
                    "head = build_linked_list([])\n"
                    "res = has_cycle(head)\n"
                    "passed = res is False\n"
                    "actual_str = repr(res)\n"
                    "expected_str = 'False'\n"
                ),
            },
        ],
    },
    {
        "id": "d11-max-depth",
        "track": "sprint",
        "day": 11,
        "order": 5,
        "category": "Trees & Recursion",
        "title": "Maximum Depth of Binary Tree",
        "title_zh": "二叉树的最大深度",
        "difficulty": "Easy",
        "source": "LeetCode #104 • 递归入门",
        "tags": ["Tree", "DFS", "Recursion"],
        "estimated_mins": 8,
        "description": (
            "给定一个二叉树 `root`，返回其最大深度。二叉树的最大深度是指从根节点到最远叶子节点的最长路径上的节点数。`TreeNode(val=0, left=None, right=None)` 已预置。\n\n"
            "Given the `root` of a binary tree, return its maximum depth — the number of nodes along the longest path from the root node down to the farthest leaf node."
        ),
        "examples": [
            {"input": "root = [3, 9, 20, null, null, 15, 7]", "output": "3"},
            {"input": "root = [1, null, 2]", "output": "2"},
        ],
        "hints": [
            "递归定义：空树深度 0，否则深度 = 1 + max(左子树深度, 右子树深度)。",
            "也可以用 BFS 按层计数，每处理完一层深度 +1。",
        ],
        "starter_code": (
            "def max_depth(root: TreeNode | None) -> int:\n"
            "    # TreeNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "def max_depth(root: TreeNode | None) -> int:\n"
            "    if not root:\n"
            "        return 0\n"
            "    return 1 + max(max_depth(root.left), max_depth(root.right))\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(h)", "notes": "h 为树高；退化成链表时递归栈 O(n)。面试常追问：最小深度（#111）为什么不能直接套用这个写法。"},
        "test_cases": [
            {"kind": "tree", "fn_name": "max_depth", "args": [[3, 9, 20, None, None, 15, 7]], "expected": 3},
            {"kind": "tree", "fn_name": "max_depth", "args": [[1, None, 2]], "expected": 2},
            {"kind": "tree", "fn_name": "max_depth", "args": [[1]], "expected": 1},
            {"kind": "tree", "fn_name": "max_depth", "args": [[]], "expected": 0},
        ],
    },
    {
        "id": "d11-invert-tree",
        "track": "sprint",
        "day": 11,
        "order": 6,
        "category": "Trees & Recursion",
        "title": "Invert Binary Tree",
        "title_zh": "翻转二叉树",
        "difficulty": "Easy",
        "source": "LeetCode #226 • Google 经典梗题",
        "tags": ["Tree", "DFS", "Recursion"],
        "estimated_mins": 8,
        "description": (
            "给你一棵二叉树的根节点 `root`，翻转这棵二叉树，并返回其根节点：即交换每一个节点的左右子树。`TreeNode(val=0, left=None, right=None)` 已预置。\n\n"
            "Given the `root` of a binary tree, invert the tree, and return its root — swap every node's left and right subtrees."
        ),
        "examples": [
            {"input": "root = [4, 2, 7, 1, 3, 6, 9]", "output": "[4, 7, 2, 9, 6, 3, 1]"},
            {"input": "root = [2, 1, 3]", "output": "[2, 3, 1]"},
        ],
        "hints": [
            "递归：先翻转左右子树，再交换 `root.left` 和 `root.right`（一行：`root.left, root.right = invert_tree(root.right), invert_tree(root.left)`）。",
            "也可以用栈/队列做迭代翻转，逐个节点交换左右孩子。",
        ],
        "starter_code": (
            "def invert_tree(root: TreeNode | None) -> TreeNode | None:\n"
            "    # TreeNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "def invert_tree(root: TreeNode | None) -> TreeNode | None:\n"
            "    if not root:\n"
            "        return None\n"
            "    root.left, root.right = invert_tree(root.right), invert_tree(root.left)\n"
            "    return root\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(h)", "notes": "注意 Python 多重赋值的求值顺序：右边先整体求值再赋值，所以一行写法是安全的。"},
        "test_cases": [
            {"kind": "tree", "fn_name": "invert_tree", "args": [[4, 2, 7, 1, 3, 6, 9]], "expected": [4, 7, 2, 9, 6, 3, 1]},
            {"kind": "tree", "fn_name": "invert_tree", "args": [[2, 1, 3]], "expected": [2, 3, 1]},
            {"kind": "tree", "fn_name": "invert_tree", "args": [[]], "expected": [], "expected_is_tree": True},
        ],
    },
    # ==================== DAY 12 ====================
    {
        "id": "d12-add-two-numbers",
        "track": "sprint",
        "day": 12,
        "order": 1,
        "category": "Linked Lists & OOP Design",
        "title": "Add Two Numbers",
        "title_zh": "两数相加",
        "difficulty": "Medium",
        "source": "LeetCode #2 • 链表数学必会",
        "tags": ["Linked List", "Math", "Dummy Node"],
        "estimated_mins": 15,
        "description": (
            "给你两个 **非空** 的链表，表示两个非负的整数。它们每位数字都是按照 **逆序** 的方式存储的，并且每个节点只能存储 **一位** 数字。请你将两个数相加，并以相同形式返回一个表示和的链表。节点类 `ListNode(val=0, next=None)` 已预置。\n\n"
            "You are given two non-empty linked lists representing two non-negative integers. The digits are stored in reverse order, and each of their nodes contains a single digit. Add the two numbers and return the sum as a linked list."
        ),
        "examples": [
            {"input": "l1 = [2, 4, 3], l2 = [5, 6, 4]", "output": "[7, 0, 8]", "explanation": "342 + 465 = 807"},
            {"input": "l1 = [9, 9, 9, 9, 9, 9, 9], l2 = [9, 9, 9, 9]", "output": "[8, 9, 9, 9, 0, 0, 0, 1]"},
        ],
        "hints": [
            "用哑节点 `dummy` + 进位 `carry`：每步 `total = (l1.val or 0) + (l2.val or 0) + carry`，新节点值为 `total % 10`，进位 `total // 10`。",
            "循环条件是 `l1 or l2 or carry`——最后一位进位别漏掉。",
        ],
        "starter_code": (
            "def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:\n"
            "    # ListNode is already available\n"
            "    pass\n"
        ),
        "solution_code": (
            "def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode | None:\n"
            "    dummy = ListNode(0)\n"
            "    cur = dummy\n"
            "    carry = 0\n"
            "    while l1 or l2 or carry:\n"
            "        v1 = l1.val if l1 else 0\n"
            "        v2 = l2.val if l2 else 0\n"
            "        total = v1 + v2 + carry\n"
            "        carry = total // 10\n"
            "        cur.next = ListNode(total % 10)\n"
            "        cur = cur.next\n"
            "        if l1:\n"
            "            l1 = l1.next\n"
            "        if l2:\n"
            "            l2 = l2.next\n"
            "    return dummy.next\n"
        ),
        "complexity": {"time": "O(max(n, m))", "space": "O(max(n, m))", "notes": "结果链表长度最多比长的输入多 1 位（最后的进位）。"},
        "test_cases": [
            {"kind": "linked_list", "fn_name": "add_two_numbers", "args": [[2, 4, 3], [5, 6, 4]], "expected": [7, 0, 8]},
            {"kind": "linked_list", "fn_name": "add_two_numbers", "args": [[0], [0]], "expected": [0]},
            {"kind": "linked_list", "fn_name": "add_two_numbers", "args": [[9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]], "expected": [8, 9, 9, 9, 0, 0, 0, 1]},
        ],
    },
    {
        "id": "d12-longest-palindrome",
        "track": "sprint",
        "day": 12,
        "order": 2,
        "category": "Strings & DP",
        "title": "Longest Palindromic Substring",
        "title_zh": "最长回文子串",
        "difficulty": "Medium",
        "source": "LeetCode #5 • 中心扩展必会",
        "tags": ["String", "Two Pointers", "DP"],
        "estimated_mins": 18,
        "description": (
            "给你一个字符串 `s`，找到 `s` 中最长的回文子串。如果有多个答案，返回任意一个。\n\n"
            "Given a string `s`, return the longest palindromic substring in `s`. Any one longest answer is accepted."
        ),
        "examples": [
            {"input": 's = "babad"', "output": '"bab" 或 "aba"', "explanation": "两个答案都对，任选其一"},
            {"input": 's = "cbbd"', "output": '"bb"'},
        ],
        "hints": [
            "中心扩展：每个位置 i 都当作回文中心，向两边扩展——奇数长度以 i 为中心，偶数长度以 i、i+1 为中心。",
            "记录最长回文的起止下标即可，不需要真的切片比较；总共 2n-1 个中心。",
        ],
        "starter_code": (
            "def longest_palindrome(s: str) -> str:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def longest_palindrome(s: str) -> str:\n"
            "    n = len(s)\n"
            "    if n < 2:\n"
            "        return s\n"
            "    start = end = 0\n"
            "    def expand(left: int, right: int) -> tuple[int, int]:\n"
            "        while left >= 0 and right < n and s[left] == s[right]:\n"
            "            left -= 1\n"
            "            right += 1\n"
            "        return left + 1, right - 1\n"
            "    for i in range(n):\n"
            "        for l, r in (expand(i, i), expand(i, i + 1)):\n"
            "            if r - l > end - start:\n"
            "                start, end = l, r\n"
            "    return s[start:end + 1]\n"
        ),
        "complexity": {"time": "O(n²)", "space": "O(1)", "notes": "Manacher 算法可做到 O(n)，面试一般不要求；能讲清中心扩展已足够。"},
        "test_cases": [
            {
                "kind": "custom",
                "input_text": 's = "babad"',
                "expected_text": "a palindrome of length 3, e.g. 'bab' or 'aba'",
                "test_code": (
                    "s = \"babad\"\n"
                    "res = longest_palindrome(s)\n"
                    "passed = isinstance(res, str) and res == res[::-1] and res in s and len(res) == 3\n"
                    "actual_str = repr(res)\n"
                    "expected_str = \"palindrome of length 3 ('bab' or 'aba')\"\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": 's = "cbbd"',
                "expected_text": '"bb"',
                "test_code": (
                    "s = \"cbbd\"\n"
                    "res = longest_palindrome(s)\n"
                    "passed = isinstance(res, str) and res == res[::-1] and res in s and len(res) == 2\n"
                    "actual_str = repr(res)\n"
                    "expected_str = \"palindrome of length 2 ('bb')\"\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": 's = "a"',
                "expected_text": '"a"',
                "test_code": (
                    "s = \"a\"\n"
                    "res = longest_palindrome(s)\n"
                    "passed = res == \"a\"\n"
                    "actual_str = repr(res)\n"
                    "expected_str = \"'a'\"\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": 's = "racecar"',
                "expected_text": '"racecar"',
                "test_code": (
                    "s = \"racecar\"\n"
                    "res = longest_palindrome(s)\n"
                    "passed = res == \"racecar\"\n"
                    "actual_str = repr(res)\n"
                    "expected_str = \"'racecar'\"\n"
                ),
            },
            {
                "kind": "custom",
                "input_text": 's = "abacdfgdcaba"',
                "expected_text": "a palindrome of length 3, e.g. 'aba'",
                "test_code": (
                    "s = \"abacdfgdcaba\"\n"
                    "res = longest_palindrome(s)\n"
                    "passed = isinstance(res, str) and res == res[::-1] and res in s and len(res) == 3\n"
                    "actual_str = repr(res)\n"
                    "expected_str = \"palindrome of length 3 ('aba')\"\n"
                ),
            },
        ],
    },
    {
        "id": "d12-trap-rain-water",
        "track": "sprint",
        "day": 12,
        "order": 3,
        "category": "Two Pointers & Stack",
        "title": "Trapping Rain Water",
        "title_zh": "接雨水",
        "difficulty": "Hard",
        "source": "LeetCode #42 • 双指针必会 Hard",
        "tags": ["Two Pointers", "Stack", "Array"],
        "estimated_mins": 20,
        "description": (
            "给定 `n` 个非负整数表示每个宽度为 `1` 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。\n\n"
            "Given `n` non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining."
        ),
        "examples": [
            {"input": "height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]", "output": "6"},
            {"input": "height = [4, 2, 0, 3, 2, 5]", "output": "9"},
        ],
        "hints": [
            "每个位置能接的水 = min(左边最高, 右边最高) - 当前高度（负数按 0 算）。",
            "双指针 O(1) 空间：left_max 与 right_max 哪边小就处理哪边，因为水位由较矮的一边决定。",
        ],
        "starter_code": (
            "def trap(height: list[int]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def trap(height: list[int]) -> int:\n"
            "    left, right = 0, len(height) - 1\n"
            "    left_max = right_max = 0\n"
            "    ans = 0\n"
            "    while left <= right:\n"
            "        if height[left] <= height[right]:\n"
            "            if height[left] >= left_max:\n"
            "                left_max = height[left]\n"
            "            else:\n"
            "                ans += left_max - height[left]\n"
            "            left += 1\n"
            "        else:\n"
            "            if height[right] >= right_max:\n"
            "                right_max = height[right]\n"
            "            else:\n"
            "                ans += right_max - height[right]\n"
            "            right -= 1\n"
            "    return ans\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "先讲清左右最高数组的 O(n) 空间解法，再优化到双指针 O(1)——这是面试官最爱听的递进。"},
        "test_cases": [
            {"kind": "function", "fn_name": "trap", "args": [[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], "expected": 6},
            {"kind": "function", "fn_name": "trap", "args": [[4, 2, 0, 3, 2, 5]], "expected": 9},
            {"kind": "function", "fn_name": "trap", "args": [[]], "expected": 0},
            {"kind": "function", "fn_name": "trap", "args": [[1, 2, 3]], "expected": 0},
        ],
    },
    {
        "id": "d12-word-break",
        "track": "sprint",
        "day": 12,
        "order": 4,
        "category": "Dynamic Programming",
        "title": "Word Break",
        "title_zh": "单词拆分",
        "difficulty": "Medium",
        "source": "LeetCode #139 • DP 字典拆分",
        "tags": ["DP", "String", "Hash Set"],
        "estimated_mins": 15,
        "description": (
            "给你一个字符串 `s` 和一个字符串列表 `wordDict` 作为字典。请你判断是否可以利用字典中出现的单词拼接出 `s`。注意不要求字典中出现的单词全部都使用，并且字典中的单词可以重复使用。\n\n"
            "Given a string `s` and a dictionary of strings `wordDict`, return `True` if `s` can be segmented into a space-separated sequence of one or more dictionary words. The same word may be reused multiple times."
        ),
        "examples": [
            {"input": 's = "leetcode", wordDict = ["leet", "code"]', "output": "true", "explanation": "leet + code"},
            {"input": 's = "catsandog", wordDict = ["cats", "dog", "sand", "and", "cat"]', "output": "false"},
        ],
        "hints": [
            "dp[i] 表示 s[:i] 能否拆分；dp[0] = True，转移：若 dp[j] 为真且 s[j:i] 在字典中，则 dp[i] = True。",
            "把 wordDict 转成 set 查 O(1)；按单词最大长度剪枝可进一步加速。",
        ],
        "starter_code": (
            "def word_break(s: str, word_dict: list[str]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def word_break(s: str, word_dict: list[str]) -> bool:\n"
            "    words = set(word_dict)\n"
            "    n = len(s)\n"
            "    dp = [False] * (n + 1)\n"
            "    dp[0] = True\n"
            "    for i in range(1, n + 1):\n"
            "        for j in range(i):\n"
            "            if dp[j] and s[j:i] in words:\n"
            "                dp[i] = True\n"
            "                break\n"
            "    return dp[n]\n"
        ),
        "complexity": {"time": "O(n²)", "space": "O(n)", "notes": "BFS + visited 剪枝是另一种常见写法；follow-up #140 要求返回所有拆分方案。"},
        "test_cases": [
            {"kind": "function", "fn_name": "word_break", "args": ["leetcode", ["leet", "code"]], "expected": True},
            {"kind": "function", "fn_name": "word_break", "args": ["applepenapple", ["apple", "pen"]], "expected": True},
            {"kind": "function", "fn_name": "word_break", "args": ["catsandog", ["cats", "dog", "sand", "and", "cat"]], "expected": False},
            {"kind": "function", "fn_name": "word_break", "args": ["a", ["b"]], "expected": False},
        ],
    },
    {
        "id": "d12-rotting-oranges",
        "track": "sprint",
        "day": 12,
        "order": 5,
        "category": "Graphs & BFS",
        "title": "Rotting Oranges",
        "title_zh": "腐烂的橘子",
        "difficulty": "Medium",
        "source": "LeetCode #994 • 多源 BFS 模板",
        "tags": ["BFS", "Grid", "deque"],
        "estimated_mins": 15,
        "description": (
            "在给定的 `m x n` 网格 `grid` 中，每个单元格可以有以下三个值之一：值 `0` 代表空单元格；值 `1` 代表新鲜橘子；值 `2` 代表腐烂的橘子。每分钟，腐烂的橘子 **周围 4 个方向上相邻** 的新鲜橘子都会腐烂。返回直到单元格中没有新鲜橘子为止所必须经过的最小分钟数。如果不可能，返回 `-1`。\n\n"
            "In an `m x n` grid, `0` = empty cell, `1` = fresh orange, `2` = rotten orange. Every minute, any fresh orange 4-directionally adjacent to a rotten orange becomes rotten. Return the minimum minutes until no cell has a fresh orange, or `-1` if impossible."
        ),
        "examples": [
            {"input": "grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]", "output": "4"},
            {"input": "grid = [[2, 1, 1], [0, 1, 1], [1, 0, 1]]", "output": "-1", "explanation": "右下角的橘子永远够不着"},
        ],
        "hints": [
            "多源 BFS：把所有腐烂橘子同时入队，按层扩散，层数就是分钟数。",
            "先数新鲜橘子个数 `fresh`；每腐烂一个就减 1，最后 fresh > 0 返回 -1。",
        ],
        "starter_code": (
            "from collections import deque\n\n"
            "def oranges_rotting(grid: list[list[int]]) -> int:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "from collections import deque\n\n"
            "def oranges_rotting(grid: list[list[int]]) -> int:\n"
            "    grid = [row[:] for row in grid]\n"
            "    m = len(grid)\n"
            "    n = len(grid[0]) if m else 0\n"
            "    q = deque()\n"
            "    fresh = 0\n"
            "    for r in range(m):\n"
            "        for c in range(n):\n"
            "            if grid[r][c] == 2:\n"
            "                q.append((r, c, 0))\n"
            "            elif grid[r][c] == 1:\n"
            "                fresh += 1\n"
            "    if fresh == 0:\n"
            "        return 0\n"
            "    minutes = 0\n"
            "    while q:\n"
            "        r, c, t = q.popleft()\n"
            "        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n"
            "            nr, nc = r + dr, c + dc\n"
            "            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] == 1:\n"
            "                grid[nr][nc] = 2\n"
            "                fresh -= 1\n"
            "                minutes = t + 1\n"
            "                q.append((nr, nc, t + 1))\n"
            "    return minutes if fresh == 0 else -1\n"
        ),
        "complexity": {"time": "O(m × n)", "space": "O(m × n)", "notes": "多源 BFS 的标准模板：初始化队列时把所有源点一起入队。"},
        "test_cases": [
            {"kind": "function", "fn_name": "oranges_rotting", "args": [[[2, 1, 1], [1, 1, 0], [0, 1, 1]]], "expected": 4},
            {"kind": "function", "fn_name": "oranges_rotting", "args": [[[2, 1, 1], [0, 1, 1], [1, 0, 1]]], "expected": -1},
            {"kind": "function", "fn_name": "oranges_rotting", "args": [[[0, 2]]], "expected": 0},
            {"kind": "function", "fn_name": "oranges_rotting", "args": [[[1]]], "expected": -1},
        ],
    },
    {
        "id": "d12-jump-game",
        "track": "sprint",
        "day": 12,
        "order": 6,
        "category": "Arrays & Greedy",
        "title": "Jump Game",
        "title_zh": "跳跃游戏",
        "difficulty": "Medium",
        "source": "LeetCode #55 • 贪心可达区间",
        "tags": ["Greedy", "Array"],
        "estimated_mins": 12,
        "description": (
            "给你一个非负整数数组 `nums`，你最初位于数组的 **第一个下标**。数组中的每个元素代表你在该位置可以跳跃的最大长度。判断你是否能够到达最后一个下标。\n\n"
            "You are given an integer array `nums`. You are initially positioned at the array's first index, and each element represents your maximum jump length at that position. Return `True` if you can reach the last index."
        ),
        "examples": [
            {"input": "nums = [2, 3, 1, 1, 4]", "output": "true", "explanation": "下标 0 跳 1 步到 1，再跳 3 步到末尾"},
            {"input": "nums = [3, 2, 1, 0, 4]", "output": "false", "explanation": "走到下标 3 后被 0 卡住"},
        ],
        "hints": [
            "维护最远可达下标 `reach`：遍历时若当前位置 i > reach，说明到不了，返回 False。",
            "每到一个位置就更新 `reach = max(reach, i + nums[i])`；一旦 reach >= n - 1 即可提前返回 True。",
        ],
        "starter_code": (
            "def can_jump(nums: list[int]) -> bool:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "def can_jump(nums: list[int]) -> bool:\n"
            "    reach = 0\n"
            "    for i, x in enumerate(nums):\n"
            "        if i > reach:\n"
            "            return False\n"
            "        reach = max(reach, i + x)\n"
            "        if reach >= len(nums) - 1:\n"
            "            return True\n"
            "    return True\n"
        ),
        "complexity": {"time": "O(n)", "space": "O(1)", "notes": "贪心维护可达区间；follow-up #45（Jump Game II）求最少跳跃次数，用分层贪心。"},
        "test_cases": [
            {"kind": "function", "fn_name": "can_jump", "args": [[2, 3, 1, 1, 4]], "expected": True},
            {"kind": "function", "fn_name": "can_jump", "args": [[3, 2, 1, 0, 4]], "expected": False},
            {"kind": "function", "fn_name": "can_jump", "args": [[0]], "expected": True},
            {"kind": "function", "fn_name": "can_jump", "args": [[2, 0, 0]], "expected": True},
        ],
    },
]
