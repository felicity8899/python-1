# PySprint — 10-Day Python Interview & DataFrame Mastery Platform

An interactive local coding practice platform built with FastAPI + Python 3.12 + Pandas 3.1 + NumPy, synthesized from 2025–2026 Reddit (`r/leetcode`, `r/datascience`, `r/dataengineering`) and LeetCode interview trends.

## Features

1. **10-Day Python Interview Sprint (40 High-Frequency Problems)**
   - **Day 1**: Arrays, Hashing & Dict/Set (`Two Sum`, `Group Anagrams`, `Top K Frequent`, `Longest Consecutive Sequence`)
   - **Day 2**: Two Pointers & Sliding Window (`Container With Most Water`, `3Sum`, `Longest Substring`, `Minimum Window Substring`)
   - **Day 3**: Stacks & Expression Parsing (`Valid Parentheses`, `Daily Temperatures`, `Basic Calculator II`, `Min Stack`)
   - **Day 4**: Intervals & Binary Search (`Merge Intervals`, `Meeting Rooms II`, `Search in Rotated Array`, `Koko Eating Bananas`)
   - **Day 5**: Linked Lists & Stateful OOP Design (`Reverse Linked List`, `Merge Two Sorted Lists`, `LRU Cache`, `Time Based Key-Value Store`)
   - **Day 6**: Binary Trees & Recursion (`Level Order`, `Validate BST`, `LCA`, `Serialize & Deserialize Binary Tree`)
   - **Day 7**: Graphs, Topological Sort & Heaps (`Number of Islands`, `Course Schedule II`, `Kth Largest Element`, `Merge k Sorted Lists`)
   - **Day 8**: Dynamic Programming & Backtracking (`Maximum Subarray`, `House Robber`, `Coin Change`, `Subsets`)
   - **Day 9**: Pure-Python Data Engineering & Statistical Coding (`Log Aggregation without Pandas`, `Sliding Window Rate Limiter`, `Multi-Key Sort & Generators`, `Vectorized Bootstrap CI`)
   - **Day 10**: Mock & Bug-Hunt Review (`Product Except Self`, `Implement Trie`, `Code Review & Debug Mutable Defaults`, `Subarray Sum Equals K`)

2. **DataFrame (Pandas) Mastery Lab (22 Hands-On Challenges + 7 Live Cookbook Recipes)**
   - Boolean masking, `.loc`/`.iloc`, `.query()`, Anti-join (`~isin`), vectorized `np.where` / `np.select`
   - Group-wise median imputation, CDC deduplication (`keep='last'`), modern method chaining (no `inplace=True`), memory downcasting & `category` dtype
   - Vectorized `.str` regex extraction/matching & `.dt` temporal features
   - `groupby().agg()`, `groupby().transform()`, `groupby().filter()`, `rank(method='dense')`, Nth highest salary (`None` fallback)
   - Join cardinality safety (`validate='one_to_one'`), `merge(how='cross')`, `pivot_table` & `melt`, `explode`
   - `rolling()`, `expanding()`, `shift()` + `cumsum()` sessionization, `pd.cut` / `pd.qcut`

## Running Locally or in GitHub Codespaces

1. In GitHub Codespaces, dependencies (`requirements.txt`) install automatically via `.devcontainer/devcontainer.json`, and port `8000` is auto-forwarded.
2. Start the server in the terminal:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

(If running locally outside Codespaces, run `pip install -r requirements.txt` first.)