# PySprint — 15-Week LeetCode Study Plan, Python Sprint & DataFrame Mastery Platform

An interactive local coding practice platform built with FastAPI + Python 3.12 + Pandas 3.1 + NumPy.

## Features

1. **15-Week LeetCode Study Plan (108 Problems: Blind 75 Core + Bonus Weeks 13–15)**
   - Integrated from Steven Jarmell's 15-Week Study Plan with Pre-reqs checklist, weekly curated video/article resources, LeetCode/LintCode problem links, Bonus tags, and an interactive 15-Week Roadmap modal:
   - **Week 1–3**: Arrays, Two Pointers, Sliding Window, Intervals & Matrix (`Contains Duplicate`, `Two Sum`, `3Sum`, `Spiral Matrix`, `Sliding Window Max`, etc.)
   - **Week 4–5**: Linked Lists & Strings (`Merge k Lists`, `Reorder List`, `Sort Colors`, `Palindromic Substrings`, etc.)
   - **Week 6–8**: Sliding Window, Binary Trees, BST & Trie (`Min Window Substring`, iterative tree traversals, `Encode/Decode Strings`, `Max Path Sum`, `WordDictionary`, `LRU Cache`)
   - **Week 9–10**: Graphs, Topological Sort, Union-Find & Heaps (`Word Search II`, `Clone Graph`, `Pacific Atlantic`, `Alien Dictionary`, `MedianFinder`)
   - **Week 11–12**: Dynamic Programming (`House Robber I/II`, `Coin Change`, `LCS`, `Decode Ways`, `LIS O(n log n)`, `Combination Sum IV`)
   - **Week 13 (Bonus)**: Binary & Bit Manipulation (`Sum of Two Integers`, `Counting Bits`, `Reverse Bits`, `Snowflake Developer-Tester Integration`)
   - **Week 14 (Bonus)**: Recursion & Backtracking (`Permutations`, `Sudoku Solver`, `Generate Parentheses`, `Flatten Nested List Iterator`)
   - **Week 15 (Bonus)**: Binary Search Template & Prefix Sums (`First Bad Version`, `Ship Packages`, `Split Array Largest Sum`, `NumArray`, `NumMatrix`)

2. **Python Interview Sprint (Days 1–12, 52 High-Frequency Problems)**
   - Includes pure-Python Data Engineering & Statistical Coding (Day 9), Bug-Hunt Code Review (Day 10), and Classic Warm-Up & Medium Core (Days 11–12).

3. **DataFrame (Pandas) Mastery Lab (22 Hands-On Challenges + 7 Live Cookbook Recipes)**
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