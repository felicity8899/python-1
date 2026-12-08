import copy
from typing import Any, Dict, List, Optional

from app.problems_sprint import SPRINT_PROBLEMS
from app.problems_studyplan_w1_w8 import STUDYPLAN_NEW_W1_W8
from app.problems_studyplan_w9_w15 import STUDYPLAN_NEW_W9_W15

STUDYPLAN_META: Dict[str, Any] = {
    "title": "LeetCode 15-Week Study Plan",
    "subtitle": "By Steven Jarmell · Blind 75 核心 + Weeks 13–15 进阶专题",
    "daily_goal": "Everyday aim for 1-2 problems. 每天保持 1–2 题节奏，先独立思考再看提示与视频讲解。",
    "notion_url": "https://erratic-aletopelta-d86.notion.site/Template-Leetcode-Checklist-8246bb89ac0b4016ae61daeebe2cf1ab",
    "discord_url": "https://discord.gg/wzPeq2GCRT",
    "prereqs": [
        "CS0445 Data Structures（数据结构基础，强烈推荐）",
        "CS1501 Algorithms（算法进阶，按需了解）",
        "Understanding Runtime（掌握时间/空间复杂度 Big O）",
        "Know how to use Hash Tables（熟练使用 Python dict / set）",
    ],
    "prereq_resources": [
        {"title": "Learn Python (Learn X in Y Minutes)", "url": "https://learnxinyminutes.com/docs/python/"},
        {"title": "Big O in 5 minutes", "url": "https://youtu.be/__vX2sjlpXU"},
        {"title": "Tom Scott on Big O", "url": "https://youtu.be/RGuJga2Gl_k"},
        {"title": "Finding Big O of Code Snippets", "url": "https://youtu.be/CB8JPjg_3cM"},
        {"title": "Hash Tables", "url": "https://youtu.be/shs0KM3wKv8"},
    ],
}

WEEKS_META: List[Dict[str, Any]] = [
    {
        "week": 1,
        "is_bonus": False,
        "title": "Week 1 - Arrays",
        "title_zh": "Week 1 · 数组与哈希基础 (Arrays)",
        "focus": "用 Set/Dict 将查找降为 O(1)，掌握前缀积、Kadane 最大子数组与乘积 DP 状态机。",
        "resources": [
            {"title": "Sets in Python", "url": "https://youtu.be/sBvaPopWOmQ"},
            {"title": "Dictionaries in Python", "url": "https://youtu.be/XCcpzWs-CI4"},
            {"title": "Traversing 2D Lists in Python", "url": "https://youtu.be/B5GhlXhDfoE"},
        ],
    },
    {
        "week": 2,
        "is_bonus": False,
        "title": "Week 2 - Arrays + Intervals",
        "title_zh": "Week 2 · 数组、双指针与区间 (Arrays + Intervals)",
        "focus": "旋转排序数组二分查找、排序双指针 (3Sum / Container)、区间插入与合并。",
        "resources": [
            {"title": "How Binary Search Makes Computers Much Faster", "url": "https://youtu.be/KXJSjte_OAI"},
            {"title": "Introduction to Binary Search", "url": "https://www.youtube.com/watch?v=6ysjqCUv3K4"},
            {"title": "Algorithms: Binary Search", "url": "https://www.youtube.com/watch?v=P3YID7liBug"},
        ],
    },
    {
        "week": 3,
        "is_bonus": False,
        "title": "Week 3 - Intervals + Matrix",
        "title_zh": "Week 3 · 区间贪心与二维矩阵 (Intervals + Matrix)",
        "focus": "区间右端点贪心、矩阵原地变换（置零/螺旋/旋转）、网格 DFS 与单调队列滑窗。",
        "resources": [
            {"title": "2D Lists & Nested Loops - Python", "url": "https://youtu.be/LiSdD3ljCIE"},
        ],
    },
    {
        "week": 4,
        "is_bonus": False,
        "title": "Week 4 - Linked Lists",
        "title_zh": "Week 4 · 链表与多路归并 (Linked Lists)",
        "focus": "哨兵节点 dummy、指针反转、快慢指针判环与找中点、heapq 合并 k 个有序链表。",
        "resources": [
            {"title": "Data Structures: Linked Lists", "url": "https://youtu.be/njTh_OwMljA"},
            {"title": "Introduction to Linked Lists", "url": "https://youtu.be/WwfhLC16bis"},
            {"title": "Data Structures: Heaps", "url": "https://youtu.be/t0Cq6tVNRBA"},
            {"title": "HeapQ for Algorithms in Python", "url": "https://youtu.be/X4RWHH69Gi8"},
        ],
    },
    {
        "week": 5,
        "is_bonus": False,
        "title": "Week 5 - String",
        "title_zh": "Week 5 · 字符串、栈与回文 (String)",
        "focus": "双指针判回文、栈匹配括号、Anagram 分组与中心扩展法求回文子串。",
        "resources": [
            {"title": "Python Stacks", "url": "https://youtu.be/NKmasqr_Xkw"},
        ],
    },
    {
        "week": 6,
        "is_bonus": False,
        "title": "Week 6 - String + Trees",
        "title_zh": "Week 6 · 滑动窗口与树遍历入门 (String + Trees)",
        "focus": "滑动窗口子串模板、二叉树前中后序（Bonus：全部用迭代栈写一遍）、长度前缀序列化。",
        "resources": [
            {"title": "Data Structures: Trees", "url": "https://www.youtube.com/watch?v=oSWTXtMglKE"},
        ],
    },
    {
        "week": 7,
        "is_bonus": False,
        "title": "Week 7 - Trees",
        "title_zh": "Week 7 · 二叉树递归、BFS 与设计 (Trees)",
        "focus": "树结构对比、树形 DP 最大路径和、BFS 层序、序列化反序列化与 LRU Cache。",
        "resources": [],
    },
    {
        "week": 8,
        "is_bonus": False,
        "title": "Week 8 - Trees",
        "title_zh": "Week 8 · BST 性质与字典树 Trie (Trees)",
        "focus": "前中序构造二叉树、BST 验证/第 K 小/LCA、Trie 前缀树与通配符搜索。",
        "resources": [],
    },
    {
        "week": 9,
        "is_bonus": False,
        "title": "Week 9 - Graphs",
        "title_zh": "Week 9 · 图论 DFS/BFS 与拓扑排序 (Graphs)",
        "focus": "网格岛屿 DFS、DAG 路径、Trie+DFS 单词搜索、深拷贝图、逆向水流与拓扑排序。",
        "resources": [
            {"title": "Introduction to Graphs", "url": "https://youtu.be/gXgEDyodOJU"},
            {"title": "Multi-part Graph Lecture Series", "url": "https://youtu.be/c8P9kB1eun4"},
            {"title": "WilliamFiset's Graph Theory Videos", "url": "https://www.youtube.com/watch?v=DgXR2OWQnLc&list=PLDV1Zeh2NRsDGO4--qE8yH72HFL1Km93P"},
        ],
    },
    {
        "week": 10,
        "is_bonus": False,
        "title": "Week 10 - Graphs",
        "title_zh": "Week 10 · 并查集、进阶图论与堆 (Graphs)",
        "focus": "Union-Find 连通分量与判树、火星词典拓扑建图、对顶双堆实时中位数。",
        "resources": [],
    },
    {
        "week": 11,
        "is_bonus": False,
        "title": "Week 11 - Dynamic Programming",
        "title_zh": "Week 11 · 动态规划入门与经典模型 (DP)",
        "focus": "1D DP（爬楼梯/打家劫舍 I&II）、完全背包（零钱兑换）与二维 LCS。",
        "resources": [
            {"title": "What is Dynamic Programming? (CS Dojo)", "url": "https://youtu.be/vYquumk4nWw"},
            {"title": "5 Simple Steps for DP (Reducible)", "url": "https://youtu.be/aPQY__2H3tE"},
            {"title": "MIT DP Lecture 19", "url": "https://youtu.be/OQ5jsbhAv_M"},
            {"title": "MIT DP Lecture 20", "url": "https://youtu.be/ENyox7kNKeY"},
            {"title": "MIT DP Lecture 21", "url": "https://youtu.be/ocZMDMZwhCY"},
            {"title": "MIT Lectures on Advanced DP", "url": "https://youtu.be/Tw1k46ywN6E"},
        ],
    },
    {
        "week": 12,
        "is_bonus": False,
        "title": "Week 12 - Dynamic Programming",
        "title_zh": "Week 12 · 进阶动态规划专题 (DP)",
        "focus": "网格路径、状态机解码、LIS O(n log n)、词拆分与排列型完全背包。",
        "resources": [],
    },
    {
        "week": 13,
        "is_bonus": True,
        "title": "Week 13 (Bonus) - Binary",
        "title_zh": "Week 13 (Bonus) · 位运算专题 (Binary)",
        "focus": "无加号求和 (32位掩码)、Brian Kernighan 消 1、XOR 找缺失值与比特位 DP。",
        "resources": [],
    },
    {
        "week": 14,
        "is_bonus": True,
        "title": "Week 14 (Bonus) - Recursion and Backtracking",
        "title_zh": "Week 14 (Bonus) · 递归与回溯全家桶 (Backtracking)",
        "focus": "全排列、子集、电话号码组合、生成括号、回文分割与数独求解。",
        "resources": [],
    },
    {
        "week": 15,
        "is_bonus": True,
        "title": "Week 15 (Bonus) - Binary Search",
        "title_zh": "Week 15 (Bonus) · 二分搜索万能模板与前缀和 (Binary Search)",
        "focus": "掌握一套通用 Binary Search 模板，秒杀常规二分与单调答案空间二分题。",
        "resources": [
            {
                "title": "Discussion: Python's Powerful Ultimate Binary Search Template",
                "url": "https://leetcode.com/discuss/general-discussion/786126/Python-Powerful-Ultimate-Binary-Search-Template.-Solved-many-problems",
            },
        ],
    },
]

_SPRINT_BY_ID: Dict[str, Dict[str, Any]] = {p["id"]: p for p in SPRINT_PROBLEMS}
_W9_W15_BY_ID: Dict[str, Dict[str, Any]] = {p["id"]: p for p in STUDYPLAN_NEW_W9_W15}


def _clone_problem(
    src_map: Dict[str, Dict[str, Any]],
    src_id: str,
    new_id: str,
    week: int,
    order: int,
    category: str,
    leetcode_url: str,
    is_bonus: bool = False,
    video_url: Optional[str] = None,
    title: Optional[str] = None,
) -> Dict[str, Any]:
    p = copy.deepcopy(src_map[src_id])
    p["id"] = new_id
    p["track"] = "studyplan"
    p["week"] = week
    p["order"] = order
    p["is_bonus"] = is_bonus
    p["category"] = category
    p["leetcode_url"] = leetcode_url
    if video_url:
        p["video_url"] = video_url
    if title:
        p["title"] = title
    tags = list(p.get("tags", []))
    if is_bonus and "Bonus" not in tags:
        tags.append("Bonus")
    p["tags"] = tags
    return p


_CLONED_STUDYPLAN_PROBLEMS: List[Dict[str, Any]] = [
    # Week 1
    _clone_problem(_SPRINT_BY_ID, "d1-two-sum", "w1-two-sum", 1, 2, "Arrays", "https://leetcode.com/problems/two-sum/", video_url="https://youtu.be/Ivyh3V4QolA"),
    _clone_problem(_SPRINT_BY_ID, "d11-max-profit", "w1-buy-sell-stock", 1, 3, "Arrays", "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/", video_url="https://youtu.be/mj7N8pLCJ6w"),
    _clone_problem(_SPRINT_BY_ID, "d10-product-except-self", "w1-product-except-self", 1, 4, "Arrays", "https://leetcode.com/problems/product-of-array-except-self/", video_url="https://youtu.be/khTiTSZ5QZY"),
    _clone_problem(_SPRINT_BY_ID, "d8-max-subarray", "w1-max-subarray", 1, 5, "Arrays", "https://leetcode.com/problems/maximum-subarray/", video_url="https://youtu.be/jnoVtCKECmQ"),
    # Week 2
    _clone_problem(_SPRINT_BY_ID, "d4-search-rotated", "w2-search-rotated", 2, 2, "Arrays + Intervals", "https://leetcode.com/problems/search-in-rotated-sorted-array/", video_url="https://youtu.be/QdVrY3stDD4"),
    _clone_problem(_SPRINT_BY_ID, "d2-three-sum", "w2-three-sum", 2, 3, "Arrays + Intervals", "https://leetcode.com/problems/3sum/", video_url="https://youtu.be/qJSPYnS35SE"),
    _clone_problem(_SPRINT_BY_ID, "d2-container-water", "w2-container-water", 2, 4, "Arrays + Intervals", "https://leetcode.com/problems/container-with-most-water/", video_url="https://youtu.be/TI3e-17YAlc"),
    _clone_problem(_SPRINT_BY_ID, "d4-merge-intervals", "w2-merge-intervals", 2, 6, "Arrays + Intervals", "https://leetcode.com/problems/merge-intervals/", video_url="https://youtu.be/eeTToT5JUUY"),
    # Week 4
    _clone_problem(_SPRINT_BY_ID, "d5-reverse-linked-list", "w4-reverse-linked-list", 4, 1, "Linked Lists", "https://leetcode.com/problems/reverse-linked-list/"),
    _clone_problem(_SPRINT_BY_ID, "d11-linked-list-cycle", "w4-linked-list-cycle", 4, 2, "Linked Lists", "https://leetcode.com/problems/linked-list-cycle/"),
    _clone_problem(_SPRINT_BY_ID, "d5-merge-two-lists", "w4-merge-two-lists", 4, 3, "Linked Lists", "https://leetcode.com/problems/merge-two-sorted-lists/"),
    _clone_problem(_SPRINT_BY_ID, "d7-merge-k-lists", "w4-merge-k-lists", 4, 4, "Linked Lists", "https://leetcode.com/problems/merge-k-sorted-lists/"),
    # Week 5
    _clone_problem(_SPRINT_BY_ID, "d11-valid-anagram", "w5-valid-anagram", 5, 2, "String", "https://leetcode.com/problems/valid-anagram/"),
    _clone_problem(_SPRINT_BY_ID, "d3-valid-parentheses", "w5-valid-parentheses", 5, 3, "String", "https://leetcode.com/problems/valid-parentheses/"),
    _clone_problem(_SPRINT_BY_ID, "d1-group-anagrams", "w5-group-anagrams", 5, 5, "String", "https://leetcode.com/problems/group-anagrams/"),
    _clone_problem(_SPRINT_BY_ID, "d12-longest-palindrome", "w5-longest-palindrome", 5, 6, "String", "https://leetcode.com/problems/longest-palindromic-substring/"),
    # Week 6
    _clone_problem(_SPRINT_BY_ID, "d2-min-window-substring", "w6-min-window-substring", 6, 1, "String + Trees", "https://leetcode.com/problems/minimum-window-substring/"),
    _clone_problem(_SPRINT_BY_ID, "d2-longest-substring", "w6-longest-substring", 6, 3, "String + Trees", "https://leetcode.com/problems/longest-substring-without-repeating-characters/"),
    _clone_problem(_SPRINT_BY_ID, "d11-max-depth", "w6-max-depth", 6, 8, "String + Trees", "https://leetcode.com/problems/maximum-depth-of-binary-tree/"),
    # Week 7
    _clone_problem(_SPRINT_BY_ID, "d11-invert-tree", "w7-invert-tree", 7, 2, "Trees", "https://leetcode.com/problems/invert-binary-tree/"),
    _clone_problem(_SPRINT_BY_ID, "d6-level-order", "w7-level-order", 7, 4, "Trees", "https://leetcode.com/problems/binary-tree-level-order-traversal/"),
    _clone_problem(_SPRINT_BY_ID, "d6-serialize-tree", "w7-serialize-tree", 7, 5, "Trees", "https://leetcode.com/problems/serialize-and-deserialize-binary-tree/"),
    _clone_problem(_SPRINT_BY_ID, "d5-lru-cache", "w7-lru-cache", 7, 7, "Trees", "https://leetcode.com/problems/lru-cache/", is_bonus=True),
    # Week 8
    _clone_problem(_SPRINT_BY_ID, "d6-validate-bst", "w8-validate-bst", 8, 2, "Trees", "https://leetcode.com/problems/validate-binary-search-tree/"),
    _clone_problem(_SPRINT_BY_ID, "d10-trie", "w8-implement-trie", 8, 5, "Trees", "https://leetcode.com/problems/implement-trie-prefix-tree/"),
    # Week 9
    _clone_problem(_SPRINT_BY_ID, "d7-number-of-islands", "w9-number-of-islands", 9, 1, "Graphs", "https://leetcode.com/problems/number-of-islands/"),
    _clone_problem(_SPRINT_BY_ID, "d1-longest-consecutive", "w9-longest-consecutive", 9, 7, "Graphs", "https://leetcode.com/problems/longest-consecutive-sequence/"),
    # Week 10
    _clone_problem(_W9_W15_BY_ID, "w9-word-search-ii", "w10-word-search-ii", 10, 2, "Graphs", "https://leetcode.com/problems/word-search-ii/", title="Word Search II (Review)"),
    _clone_problem(_SPRINT_BY_ID, "d1-top-k-frequent", "w10-top-k-frequent", 10, 5, "Graphs", "https://leetcode.com/problems/top-k-frequent-elements/"),
    _clone_problem(_SPRINT_BY_ID, "d3-daily-temperatures", "w10-daily-temperatures", 10, 7, "Graphs", "https://leetcode.com/problems/daily-temperatures/", is_bonus=True),
    # Week 11
    _clone_problem(_SPRINT_BY_ID, "d11-climb-stairs", "w11-climb-stairs", 11, 1, "Dynamic Programming", "https://leetcode.com/problems/climbing-stairs/"),
    _clone_problem(_SPRINT_BY_ID, "d8-house-robber", "w11-house-robber", 11, 2, "Dynamic Programming", "https://leetcode.com/problems/house-robber/"),
    _clone_problem(_SPRINT_BY_ID, "d8-coin-change", "w11-coin-change", 11, 4, "Dynamic Programming", "https://leetcode.com/problems/coin-change/"),
    # Week 12
    _clone_problem(_SPRINT_BY_ID, "d12-jump-game", "w12-jump-game", 12, 2, "Dynamic Programming", "https://leetcode.com/problems/jump-game/"),
    _clone_problem(_SPRINT_BY_ID, "d12-word-break", "w12-word-break", 12, 5, "Dynamic Programming", "https://leetcode.com/problems/word-break/"),
    # Week 14
    _clone_problem(_SPRINT_BY_ID, "d8-subsets", "w14-subsets", 14, 4, "Recursion & Backtracking", "https://leetcode.com/problems/subsets/"),
    # Week 15
    _clone_problem(_SPRINT_BY_ID, "d4-koko-bananas", "w15-koko-bananas", 15, 6, "Binary Search", "https://leetcode.com/problems/koko-eating-bananas/"),
]

STUDYPLAN_PROBLEMS: List[Dict[str, Any]] = sorted(
    _CLONED_STUDYPLAN_PROBLEMS + STUDYPLAN_NEW_W1_W8 + STUDYPLAN_NEW_W9_W15,
    key=lambda p: (p["week"], p["order"]),
)
