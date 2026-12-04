from typing import Any, Dict, List

DF_CATEGORIES: List[Dict[str, str]] = [
    {"id": "filtering", "name": "Selection, Filtering & Anti-Join", "name_zh": "条件筛选、切片与反连接"},
    {"id": "cleaning", "name": "Cleaning, Imputation & Memory", "name_zh": "缺失值填充、去重、链式清洗与内存优化"},
    {"id": "str_dt", "name": "Strings (.str) & Datetime (.dt)", "name_zh": "字符串正则提取与时间序列解析"},
    {"id": "groupby", "name": "GroupBy, Transform & Ranking", "name_zh": "分组聚合、组内广播与排名"},
    {"id": "merge_reshape", "name": "Merge, Pivot, Melt & Explode", "name_zh": "多表关联、长宽表转换与防膨胀陷阱"},
    {"id": "window_vec", "name": "Window, Shift, Cut & Vectorization", "name_zh": "滑动窗口、滞后差分、分箱与向量化"},
]

DATAFRAME_PROBLEMS: List[Dict[str, Any]] = [
    # ==================== 1. FILTERING & VECTORIZATION ====================
    {
        "id": "df-multi-filter",
        "track": "dataframe",
        "category": "filtering",
        "order": 1,
        "title": "Boolean Masking & .loc Column Selection",
        "title_zh": "多条件布尔过滤与 .loc 精准选列",
        "difficulty": "Easy",
        "source": "LeetCode 30 Days of Pandas • Big Countries (#595)",
        "tags": ["boolean mask", ".loc", "filtering"],
        "estimated_mins": 8,
        "description": (
            "给定国家信息表 `world`（列：`name`, `continent`, `area`, `population`, `gdp`）。\n"
            "请找出满足以下任一条件的大国：面积 `area >= 3_000_000` **或** 人口 `population >= 25_000_000`。\n"
            "返回仅包含 `['name', 'population', 'area']` 三列的 DataFrame。\n\n"
            "注意：Pandas 多条件必须用 `&` / `|` / `~`，且每个子条件都要加括号 `(...)`；推荐用 `.loc[mask, cols]` 一步到位避免链式索引警告。"
        ),
        "hints": [
            "构造条件 `(world['area'] >= 3_000_000) | (world['population'] >= 25_000_000)`。",
            "使用 `world.loc[mask, ['name', 'population', 'area']]` 返回结果。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def big_countries(world: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def big_countries(world: pd.DataFrame) -> pd.DataFrame:\n"
            "    mask = (world['area'] >= 3_000_000) | (world['population'] >= 25_000_000)\n"
            "    return world.loc[mask, ['name', 'population', 'area']].reset_index(drop=True)\n"
        ),
        "complexity": {
            "pattern": "world.loc[cond1 | cond2, ['c1', 'c2']]",
            "pitfall": "绝对不要写成 `world[cond][cols]`（链式索引容易引发 SettingWithCopyWarning），也不要用 Python 的 `or` / `and`。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Standard big countries filter",
                "fn_name": "big_countries",
                "input_names": ["world"],
                "ignore_row_order": True,
                "setup_code": (
                    "world = pd.DataFrame({\n"
                    "    'name': ['Afghanistan', 'Albania', 'Algeria', 'Andorra', 'Angola'],\n"
                    "    'continent': ['Asia', 'Europe', 'Africa', 'Europe', 'Africa'],\n"
                    "    'area': [652230, 28748, 2381741, 468, 1246700],\n"
                    "    'population': [25500100, 2831741, 37100000, 78115, 20609294],\n"
                    "    'gdp': [20343000000, 12960000000, 188681000000, 3712000000, 100990000000],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'name': ['Afghanistan', 'Algeria'],\n"
                    "    'population': [25500100, 37100000],\n"
                    "    'area': [652230, 2381741],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-anti-join",
        "track": "dataframe",
        "category": "filtering",
        "order": 2,
        "title": "Anti-Join: Customers Who Never Order",
        "title_zh": "反连接：从未下单的客户 (~isin / merge indicator)",
        "difficulty": "Easy",
        "source": "LeetCode #183 • 30 Days of Pandas",
        "tags": ["anti-join", "isin", "merge"],
        "estimated_mins": 8,
        "description": (
            "给定 `customers`（列：`id`, `name`）和 `orders`（列：`id`, `customerId`）。\n"
            "找出所有从不订购任何东西的客户，返回一列名为 `Customers` 的 DataFrame（保留原顺序即可）。\n\n"
            "Return a DataFrame with column `'Customers'` containing names of customers who never placed an order."
        ),
        "hints": [
            "最简洁写法：`~customers['id'].isin(orders['customerId'])`。",
            "然后 `.loc[mask, ['name']].rename(columns={'name': 'Customers'})`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def find_customers(customers: pd.DataFrame, orders: pd.DataFrame) -> pd.DataFrame:\n"
            "    mask = ~customers['id'].isin(orders['customerId'])\n"
            "    return customers.loc[mask, ['name']].rename(columns={'name': 'Customers'}).reset_index(drop=True)\n"
        ),
        "complexity": {
            "pattern": "~df['id'].isin(other['fk_id']) 或 merge(..., indicator=True)",
            "pitfall": "若 `orders['customerId']` 可能含 `NaN`，`isin` 依然安全；但如果是多列联合反连接，要用 `merge(how='left', indicator=True)` 过滤 `_merge == 'left_only'`。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Customers with & without orders",
                "fn_name": "find_customers",
                "input_names": ["customers", "orders"],
                "ignore_row_order": True,
                "setup_code": (
                    "customers = pd.DataFrame({'id': [1, 2, 3, 4], 'name': ['Joe', 'Henry', 'Sam', 'Max']})\n"
                    "orders = pd.DataFrame({'id': [1, 2], 'customerId': [3, 1]})"
                ),
                "expected_code": "expected = pd.DataFrame({'Customers': ['Henry', 'Max']})",
            }
        ],
    },
    {
        "id": "df-vectorized-where",
        "track": "dataframe",
        "category": "filtering",
        "order": 3,
        "title": "Vectorized Conditional Logic (np.where & np.select)",
        "title_zh": "向量化条件分支：替代慢速 .apply(axis=1)",
        "difficulty": "Easy",
        "source": "Topfolio 2026 #7 • Performance Anti-Pattern",
        "tags": ["np.where", "np.select", "vectorization"],
        "estimated_mins": 10,
        "description": (
            "面试必考性能问题：为什么 `df.apply(..., axis=1)` 慢？因为它是 Python 逐行循环，无法利用 NumPy/SIMD 向量化。\n\n"
            "给定订单表 `orders`（列：`order_id`, `tier`, `amount`），请新增列 `discount_rate` 和 `final_amount`：\n"
            "- `tier == 'VIP'` 且 `amount >= 100` -> 折扣 `0.20`\n"
            "- `tier == 'VIP'` 且 `amount < 100` -> 折扣 `0.10`\n"
            "- `tier == 'Member'` -> 折扣 `0.05`\n"
            "- 其他 -> 折扣 `0.0`\n"
            "`final_amount = round(amount * (1 - discount_rate), 2)`，返回包含原列及新增两列的 DataFrame。"
        ),
        "hints": [
            "使用 `np.select(conditions, choices, default=0.0)` 一次处理多分支条件！",
        ],
        "starter_code": (
            "import pandas as pd\n"
            "import numpy as np\n\n"
            "def apply_discounts(orders: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Use vectorized np.select / np.where instead of .apply(axis=1)\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n"
            "import numpy as np\n\n"
            "def apply_discounts(orders: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = orders.copy()\n"
            "    conds = [\n"
            "        (df['tier'] == 'VIP') & (df['amount'] >= 100),\n"
            "        (df['tier'] == 'VIP') & (df['amount'] < 100),\n"
            "        df['tier'] == 'Member',\n"
            "    ]\n"
            "    choices = [0.20, 0.10, 0.05]\n"
            "    df['discount_rate'] = np.select(conds, choices, default=0.0)\n"
            "    df['final_amount'] = (df['amount'] * (1.0 - df['discount_rate'])).round(2)\n"
            "    return df\n"
        ),
        "complexity": {
            "pattern": "np.select(condlist, choicelist, default=...)",
            "pitfall": "二分支用 `np.where(cond, a, b)`，三分支以上用 `np.select`，速度比 `apply(axis=1)` 快 50~100 倍。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Multi-branch vectorized discounts",
                "fn_name": "apply_discounts",
                "input_names": ["orders"],
                "setup_code": (
                    "orders = pd.DataFrame({\n"
                    "    'order_id': [1, 2, 3, 4],\n"
                    "    'tier': ['VIP', 'VIP', 'Member', 'Guest'],\n"
                    "    'amount': [200.0, 50.0, 100.0, 80.0],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'order_id': [1, 2, 3, 4],\n"
                    "    'tier': ['VIP', 'VIP', 'Member', 'Guest'],\n"
                    "    'amount': [200.0, 50.0, 100.0, 80.0],\n"
                    "    'discount_rate': [0.20, 0.10, 0.05, 0.0],\n"
                    "    'final_amount': [160.0, 45.0, 95.0, 80.0],\n"
                    "})"
                ),
            }
        ],
    },

    # ==================== 2. CLEANING, IMPUTATION & MEMORY ====================
    {
        "id": "df-group-imputation",
        "track": "dataframe",
        "category": "cleaning",
        "order": 1,
        "title": "Group-Wise Median Imputation (No Leakage / No Merge)",
        "title_zh": "按组中位数填充缺失值（transform）",
        "difficulty": "Medium",
        "source": "Topfolio 2026 #13 • Feature Engineering 必备",
        "tags": ["fillna", "groupby", "transform"],
        "estimated_mins": 10,
        "description": (
            "数据清洗高频需求：直接用全局中位数填充薪资会造成偏差，应该按部门分组填充中位数！\n\n"
            "给定员工表 `employees`（列：`emp_id`, `dept`, `salary`），其中部分 `salary` 为 `NaN`。\n"
            "请用每个 `dept` 各自 `salary` 的中位数填充该部门缺失的 `salary`（保留原行顺序与列）。"
        ),
        "hints": [
            "`df['salary'] = df['salary'].fillna(df.groupby('dept')['salary'].transform('median'))`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def impute_salary_by_dept(employees: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def impute_salary_by_dept(employees: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = employees.copy()\n"
            "    group_medians = df.groupby('dept')['salary'].transform('median')\n"
            "    df['salary'] = df['salary'].fillna(group_medians)\n"
            "    return df\n"
        ),
        "complexity": {
            "pattern": "df[col].fillna(df.groupby(key)[col].transform('median'))",
            "pitfall": "若某个分组全为 NaN，`.transform('median')` 仍返回 NaN，生产中可链式 `.fillna(df[col].median())` 兜底。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Impute missing salaries per department",
                "fn_name": "impute_salary_by_dept",
                "input_names": ["employees"],
                "setup_code": (
                    "employees = pd.DataFrame({\n"
                    "    'emp_id': [1, 2, 3, 4, 5, 6],\n"
                    "    'dept': ['Eng', 'Eng', 'Eng', 'Sales', 'Sales', 'Sales'],\n"
                    "    'salary': [100.0, None, 140.0, 60.0, 80.0, None],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'emp_id': [1, 2, 3, 4, 5, 6],\n"
                    "    'dept': ['Eng', 'Eng', 'Eng', 'Sales', 'Sales', 'Sales'],\n"
                    "    'salary': [100.0, 120.0, 140.0, 60.0, 80.0, 70.0],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-dedup-latest",
        "track": "dataframe",
        "category": "cleaning",
        "order": 2,
        "title": "Deduplicate Keeping Latest Record per Key",
        "title_zh": "流水表去重：保留每个用户最新一条状态",
        "difficulty": "Easy",
        "source": "LeetCode #196 升级版 • DE CDC 去重必备",
        "tags": ["sort_values", "drop_duplicates"],
        "estimated_mins": 10,
        "description": (
            "在数据管道（CDC / 事件表）中，经常需要从历史日志里只保留每个 `user_id` 最新的一条记录。\n\n"
            "给定表 `events`（列：`user_id`, `status`, `updated_at` 字符串日期）。\n"
            "请按 `updated_at` 转为时间后排序，对 `user_id` 去重仅保留最新（时间最大）的记录，最后按 `user_id` 升序返回。"
        ),
        "hints": [
            "先将 `updated_at` 转为 datetime（或保证 ISO 格式可比较），`sort_values('updated_at')` 后使用 `drop_duplicates(subset=['user_id'], keep='last')`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def latest_user_status(events: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def latest_user_status(events: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = events.copy()\n"
            "    df['_ts'] = pd.to_datetime(df['updated_at'])\n"
            "    return (\n"
            "        df.sort_values('_ts')\n"
            "          .drop_duplicates(subset=['user_id'], keep='last')\n"
            "          .drop(columns=['_ts'])\n"
            "          .sort_values('user_id')\n"
            "          .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": "sort_values(ts).drop_duplicates(subset=[key], keep='last')",
            "pitfall": "比 `groupby().apply(...)` 快得多；若同一时间戳有 tie，可在 `sort_values` 里加第二排序键保证确定性。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Keep latest status per user",
                "fn_name": "latest_user_status",
                "input_names": ["events"],
                "setup_code": (
                    "events = pd.DataFrame({\n"
                    "    'user_id': [2, 1, 1, 2],\n"
                    "    'status': ['trial', 'free', 'pro', 'churned'],\n"
                    "    'updated_at': ['2026-01-01', '2026-01-05', '2026-02-01', '2026-01-20'],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'user_id': [1, 2],\n"
                    "    'status': ['pro', 'churned'],\n"
                    "    'updated_at': ['2026-02-01', '2026-01-20'],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-method-chaining",
        "track": "dataframe",
        "category": "cleaning",
        "order": 3,
        "title": "Modern Method Chaining Pipeline (No inplace=True)",
        "title_zh": "现代 Pandas 链式清洗管道 (.dropna / .assign / .sort_values)",
        "difficulty": "Easy",
        "source": "Topfolio 2026 #16 • Clean Code 最佳实践",
        "tags": ["method chaining", "assign", "dropna"],
        "estimated_mins": 10,
        "description": (
            "现代 Pandas（2.0+/3.0）强烈不鼓励 `inplace=True`，推崇函数式方法链（Method Chaining）。\n\n"
            "给定原始订单表 `raw`（列：`order_id`, `email`, `units`, `unit_price`），请用一条干净的链式管道完成：\n"
            "1. 丢弃 `email` 为空的行；\n"
            "2. 过滤 `units > 0`；\n"
            "3. 新增计算列 `revenue = units * unit_price`；\n"
            "4. 按 `revenue` 降序排列并重置索引；\n"
            "5. 仅保留列 `['order_id', 'email', 'revenue']`。"
        ),
        "hints": [
            "利用 `(raw.dropna(subset=['email']).query('units > 0').assign(revenue=lambda d: d['units'] * d['unit_price'])...)`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def clean_orders_pipeline(raw: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write a clean method-chaining pipeline\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def clean_orders_pipeline(raw: pd.DataFrame) -> pd.DataFrame:\n"
            "    return (\n"
            "        raw.dropna(subset=['email'])\n"
            "           .loc[lambda d: d['units'] > 0]\n"
            "           .assign(revenue=lambda d: d['units'] * d['unit_price'])\n"
            "           .sort_values('revenue', ascending=False)\n"
            "           .loc[:, ['order_id', 'email', 'revenue']]\n"
            "           .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": ".dropna().loc[lambda d: ...].assign(new_col=lambda d: ...)",
            "pitfall": "在链式调用中，用 `lambda d: ...` 可以拿到上一步产生的新 DataFrame 状态，而不是旧的 `raw`！",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Clean method chaining pipeline",
                "fn_name": "clean_orders_pipeline",
                "input_names": ["raw"],
                "setup_code": (
                    "raw = pd.DataFrame({\n"
                    "    'order_id': [101, 102, 103, 104],\n"
                    "    'email': ['a@x.com', None, 'c@x.com', 'd@x.com'],\n"
                    "    'units': [2, 5, 0, 4],\n"
                    "    'unit_price': [15.0, 10.0, 99.0, 20.0],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'order_id': [104, 101],\n"
                    "    'email': ['d@x.com', 'a@x.com'],\n"
                    "    'revenue': [80.0, 30.0],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-memory-optimize",
        "track": "dataframe",
        "category": "cleaning",
        "order": 4,
        "title": "Shrink DataFrame Memory (Downcast & Category)",
        "title_zh": "大规模 DataFrame 内存压缩 70%+",
        "difficulty": "Medium",
        "source": "Topfolio 2026 #8 • 大厂 DE 性能考察",
        "tags": ["memory", "downcast", "category"],
        "estimated_mins": 12,
        "description": (
            "面试常问：如何把一个占用 4GB 内存的 DataFrame 压缩到 1GB 以下？\n\n"
            "请实现 `optimize_memory(df)`：\n"
            "1. 对整型列（`is_integer_dtype` 且非 bool）：用 `pd.to_numeric(..., downcast='integer')` 降精度；\n"
            "2. 对浮点列（`is_float_dtype`）：用 `pd.to_numeric(..., downcast='float')` 降精度；\n"
            "3. 对字符串/object 列（`is_object_dtype` 或 `is_string_dtype`）：若 `nunique / len(df) < 0.5`，转换为 `'category'` 类型。\n"
            "返回优化后的新 DataFrame（数值不变，内存明显下降）。"
        ),
        "hints": [
            "注意 Pandas 3.x 中字符串列可能是 `StringDtype` 而非 `object`，用 `pd.api.types.is_string_dtype(s) or s.dtype == object` 兼容。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def optimize_memory(df: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def optimize_memory(df: pd.DataFrame) -> pd.DataFrame:\n"
            "    out = df.copy()\n"
            "    n = len(out)\n"
            "    for col in out.columns:\n"
            "        s = out[col]\n"
            "        if pd.api.types.is_bool_dtype(s):\n"
            "            continue\n"
            "        if pd.api.types.is_integer_dtype(s):\n"
            "            out[col] = pd.to_numeric(s, downcast='integer')\n"
            "        elif pd.api.types.is_float_dtype(s):\n"
            "            out[col] = pd.to_numeric(s, downcast='float')\n"
            "        elif (s.dtype == object or pd.api.types.is_string_dtype(s)) and n > 0:\n"
            "            if s.nunique() / n < 0.5:\n"
            "                out[col] = s.astype('category')\n"
            "    return out\n"
        ),
        "complexity": {
            "pattern": "pd.to_numeric(downcast=...) + astype('category')",
            "pitfall": "若高基数字符串（如 UUID）强转 `category` 反而会增加字典表开销，所以必须加 `nunique / len < 0.5` 阈值判断。",
        },
        "test_cases": [
            {
                "kind": "custom",
                "input_text": "1000-row DataFrame with int64, float64, low-cardinality country string",
                "expected_text": "dtypes downcasted & memory reduced by >50%",
                "test_code": (
                    "raw = pd.DataFrame({\n"
                    "    'id': list(range(1000)),\n"
                    "    'score': [1.5] * 1000,\n"
                    "    'country': ['US', 'CA', 'UK', 'JP'] * 250,\n"
                    "})\n"
                    "before = raw.memory_usage(deep=True).sum()\n"
                    "opt = optimize_memory(raw)\n"
                    "after = opt.memory_usage(deep=True).sum()\n"
                    "passed = (after < before * 0.5) and (str(opt['country'].dtype) == 'category') and (opt['id'].tolist() == raw['id'].tolist())\n"
                    "actual_str = f'before={before}B, after={after}B, dtypes={dict(opt.dtypes)}'\n"
                    "expected_str = 'after < 50% of before & country is category'\n"
                ),
            }
        ],
    },

    # ==================== 3. STRINGS & DATETIME ====================
    {
        "id": "df-str-extract",
        "track": "dataframe",
        "category": "str_dt",
        "order": 1,
        "title": "Vectorized .str Cleaning & Regex Capture Groups",
        "title_zh": "向量化字符串清洗与正则提取 (.str.extract)",
        "difficulty": "Medium",
        "source": "Topfolio 2026 #18 & LeetCode #1667",
        "tags": [".str", "regex", "extract"],
        "estimated_mins": 12,
        "description": (
            "给定用户信息表 `users`（列：`user_id`, `raw_name`, `location`），其中 `raw_name` 含有前后空格和大小写混乱（如 `'  aLiCe  '`），`location` 格式为 `'City, ST'`（如 `'San Jose, CA'`）。\n\n"
            "请返回包含 `['user_id', 'clean_name', 'city', 'state']` 的 DataFrame：\n"
            "- `clean_name`：去除首尾空格并转为首字母大写（Title Case / Capitalize，如 `'  aLiCe smith '` -> `'Alice Smith'` 使用 `.str.title()`）；\n"
            "- `city`, `state`：用 `.str.extract()` 从 `location` 中正则捕获城市名和两位大写州代码（无匹配时为 `NaN`）。"
        ),
        "hints": [
            "`df['raw_name'].str.strip().str.title()`",
            "`df['location'].str.extract(r'^\\s*([A-Za-z\\s]+?),\\s*([A-Z]{2})\\s*$')`",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def parse_users(users: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def parse_users(users: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = users.copy()\n"
            "    df['clean_name'] = df['raw_name'].str.strip().str.title()\n"
            "    extracted = df['location'].str.extract(r'^\\s*([A-Za-z\\s]+?),\\s*([A-Z]{2})\\s*$')\n"
            "    df['city'] = extracted[0].str.strip()\n"
            "    df['state'] = extracted[1]\n"
            "    return df[['user_id', 'clean_name', 'city', 'state']]\n"
        ),
        "complexity": {
            "pattern": "df['col'].str.strip().str.title() + df['col'].str.extract(regex)",
            "pitfall": "`.str.extract()` 必须包含至少一个捕获组 `(...)`，返回 DataFrame，正好可直接赋值给多个新列。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Parse raw_name and City, ST",
                "fn_name": "parse_users",
                "input_names": ["users"],
                "setup_code": (
                    "users = pd.DataFrame({\n"
                    "    'user_id': [1, 2],\n"
                    "    'raw_name': ['  aLiCe smith ', 'BOB'],\n"
                    "    'location': ['San Jose, CA', 'Seattle, WA'],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'user_id': [1, 2],\n"
                    "    'clean_name': ['Alice Smith', 'Bob'],\n"
                    "    'city': ['San Jose', 'Seattle'],\n"
                    "    'state': ['CA', 'WA'],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-valid-emails",
        "track": "dataframe",
        "category": "str_dt",
        "order": 2,
        "title": "Find Users With Valid E-Mails",
        "title_zh": "正则校验有效邮箱 (.str.match)",
        "difficulty": "Easy",
        "source": "LeetCode #1517 • 30 Days of Pandas",
        "tags": [".str.match", "regex"],
        "estimated_mins": 10,
        "description": (
            "给定表 `users`（列：`user_id`, `name`, `mail`），找出所有有效邮箱的用户。\n"
            "有效邮箱必须满足：\n"
            "- 前缀名以 **英文字母** 开头，后可跟字母、数字、下划线 `_`、句点 `.` 或短横线 `-`；\n"
            "- 域名必须严格为 `@leetcode.com`。"
        ),
        "hints": [
            "正则锚定开头和结尾：`r'^[A-Za-z][A-Za-z0-9_.-]*@leetcode\\.com$'`。",
            "记得转义点号 `\\.`，并在 `.str.match(..., na=False)` 中处理空值！",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def valid_emails(users: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def valid_emails(users: pd.DataFrame) -> pd.DataFrame:\n"
            "    pattern = r'^[A-Za-z][A-Za-z0-9_.-]*@leetcode\\.com$'\n"
            "    mask = users['mail'].str.match(pattern, na=False)\n"
            "    return users.loc[mask].reset_index(drop=True)\n"
        ),
        "complexity": {
            "pattern": "df['col'].str.match(r'^...$', na=False)",
            "pitfall": "`.str.contains` 若忘记加 `^` 和 `$`，会把 `@leetcode.com.cn` 误判为匹配；`.` 不转义会匹配任意字符！",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Filter valid leetcode emails",
                "fn_name": "valid_emails",
                "input_names": ["users"],
                "setup_code": (
                    "users = pd.DataFrame({\n"
                    "    'user_id': [1, 2, 3, 4, 5],\n"
                    "    'name': ['Winston', 'Jonathan', 'Annabelle', 'Sally', 'Shapiro'],\n"
                    "    'mail': ['winston@leetcode.com', 'jonathanisgreat', 'bella-@leetcode.com', 'sally.come@leetcode.com', '.shapiro@leetcode.com'],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'user_id': [1, 3, 4],\n"
                    "    'name': ['Winston', 'Annabelle', 'Sally'],\n"
                    "    'mail': ['winston@leetcode.com', 'bella-@leetcode.com', 'sally.come@leetcode.com'],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-datetime-features",
        "track": "dataframe",
        "category": "str_dt",
        "order": 3,
        "title": "Datetime Parsing & Temporal Features (.dt)",
        "title_zh": "高效日期解析与时间特征提取 (.dt)",
        "difficulty": "Easy",
        "source": "Topfolio 2026 #17 • 时间序列基础",
        "tags": ["pd.to_datetime", ".dt", "cohort"],
        "estimated_mins": 10,
        "description": (
            "给定日志表 `logs`（列：`event_id`, `ts_str` 形如 `'2026-10-17 14:30:00'`）。\n"
            "请解析 `ts_str`（传入明确 `format='%Y-%m-%d %H:%M:%S'` 以加速 50 倍！），返回包含 `['event_id', 'year', 'month_str', 'is_weekend']` 的 DataFrame：\n"
            "- `year`: 整数年份\n"
            "- `month_str`: 形如 `'2026-10'` 的字符串\n"
            "- `is_weekend`: 布尔值，周六(5)或周日(6)为 `True`"
        ),
        "hints": [
            "`dt = pd.to_datetime(logs['ts_str'], format='%Y-%m-%d %H:%M:%S')`",
            "`dt.dt.strftime('%Y-%m')` 或 `dt.dt.to_period('M').astype(str)`，`dt.dt.dayofweek >= 5`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def extract_time_features(logs: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def extract_time_features(logs: pd.DataFrame) -> pd.DataFrame:\n"
            "    dt = pd.to_datetime(logs['ts_str'], format='%Y-%m-%d %H:%M:%S')\n"
            "    return pd.DataFrame({\n"
            "        'event_id': logs['event_id'],\n"
            "        'year': dt.dt.year,\n"
            "        'month_str': dt.dt.strftime('%Y-%m'),\n"
            "        'is_weekend': dt.dt.dayofweek >= 5,\n"
            "    })\n"
        ),
        "complexity": {
            "pattern": "pd.to_datetime(col, format=...) + .dt accessor",
            "pitfall": "不指定 `format` 时 Pandas 会逐行尝试几十种正则，百万行数据耗时暴增数十倍。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Extract year, month_str, is_weekend",
                "fn_name": "extract_time_features",
                "input_names": ["logs"],
                "setup_code": (
                    "logs = pd.DataFrame({\n"
                    "    'event_id': [1, 2],\n"
                    "    'ts_str': ['2026-10-16 09:00:00', '2026-10-17 18:45:00'],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'event_id': [1, 2],\n"
                    "    'year': [2026, 2026],\n"
                    "    'month_str': ['2026-10', '2026-10'],\n"
                    "    'is_weekend': [False, True],\n"
                    "})"
                ),
            }
        ],
    },

    # ==================== 4. GROUPBY, TRANSFORM & RANKING ====================
    {
        "id": "df-groupby-named-agg",
        "track": "dataframe",
        "category": "groupby",
        "order": 1,
        "title": "GroupBy Named Aggregations & Unique Counts",
        "title_zh": "多指标命名聚合 (groupby().agg)",
        "difficulty": "Easy",
        "source": "LeetCode 30 Days of Pandas (#1693 / #1484)",
        "tags": ["groupby", "agg", "nunique"],
        "estimated_mins": 10,
        "description": (
            "给定每日销售表 `sales`（列：`date_id`, `make_name`, `lead_id`, `partner_id`）。\n"
            "请统计每个 `(date_id, make_name)` 下的：\n"
            "- `unique_leads`: 不同 `lead_id` 数量\n"
            "- `unique_partners`: 不同 `partner_id` 数量\n"
            "- `total_rows`: 总记录数\n"
            "返回按 `(date_id, make_name)` 升序排序的结果。"
        ),
        "hints": [
            "使用 Named Aggregation：`df.groupby(['date_id', 'make_name'], as_index=False).agg(unique_leads=('lead_id', 'nunique'), ...)`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def daily_leads_and_partners(sales: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def daily_leads_and_partners(sales: pd.DataFrame) -> pd.DataFrame:\n"
            "    return (\n"
            "        sales.groupby(['date_id', 'make_name'], as_index=False)\n"
            "             .agg(\n"
            "                 unique_leads=('lead_id', 'nunique'),\n"
            "                 unique_partners=('partner_id', 'nunique'),\n"
            "                 total_rows=('lead_id', 'count'),\n"
            "             )\n"
            "             .sort_values(['date_id', 'make_name'])\n"
            "             .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": "df.groupby(keys, as_index=False).agg(out_col=('in_col', 'func'))",
            "pitfall": "Named aggregation 一步直接产出扁平列名，完全避免 MultiIndex 列名麻烦！",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Daily leads & partners summary",
                "fn_name": "daily_leads_and_partners",
                "input_names": ["sales"],
                "setup_code": (
                    "sales = pd.DataFrame({\n"
                    "    'date_id': ['2026-12-08', '2026-12-08', '2026-12-08', '2026-12-07'],\n"
                    "    'make_name': ['toyota', 'toyota', 'honda', 'toyota'],\n"
                    "    'lead_id': [0, 1, 1, 0],\n"
                    "    'partner_id': [1, 1, 2, 2],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'date_id': ['2026-12-07', '2026-12-08', '2026-12-08'],\n"
                    "    'make_name': ['toyota', 'honda', 'toyota'],\n"
                    "    'unique_leads': [1, 1, 2],\n"
                    "    'unique_partners': [1, 1, 1],\n"
                    "    'total_rows': [1, 1, 2],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-groupby-having",
        "track": "dataframe",
        "category": "groupby",
        "order": 2,
        "title": "GroupBy + HAVING Filter (Classes >= 5 Students)",
        "title_zh": "分组过滤：等价于 SQL GROUP BY ... HAVING",
        "difficulty": "Easy",
        "source": "LeetCode #596 • 30 Days of Pandas",
        "tags": ["groupby", "HAVING", "filter"],
        "estimated_mins": 8,
        "description": (
            "给定选课表 `courses`（列：`student`, `class`），找出至少有 **3 名不同学生** 的所有课程（注：本题测试阈值设为 >= 3，便于精简数据）。\n"
            "返回仅包含 `'class'` 列的 DataFrame，按 `'class'` 升序排列。"
        ),
        "hints": [
            "先 `groupby('class', as_index=False)['student'].nunique()`，再用条件筛选 `cnt >= 3`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def find_large_classes(courses: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def find_large_classes(courses: pd.DataFrame) -> pd.DataFrame:\n"
            "    counts = courses.groupby('class', as_index=False)['student'].nunique()\n"
            "    return (\n"
            "        counts.loc[counts['student'] >= 3, ['class']]\n"
            "              .sort_values('class')\n"
            "              .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": "agg -> boolean filter (比 groupby().filter() 快 10 倍)",
            "pitfall": "若需要保留原表细粒度行再用 `groupby().filter()`；只需要分组名时直接聚合后过滤更快。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Classes with >= 3 distinct students",
                "fn_name": "find_large_classes",
                "input_names": ["courses"],
                "setup_code": (
                    "courses = pd.DataFrame({\n"
                    "    'student': ['A', 'B', 'C', 'A', 'D', 'E', 'F'],\n"
                    "    'class': ['Math', 'English', 'Math', 'Math', 'Math', 'Bio', 'Bio'],\n"
                    "})"
                ),
                "expected_code": "expected = pd.DataFrame({'class': ['Math']})",
            }
        ],
    },
    {
        "id": "df-groupby-transform",
        "track": "dataframe",
        "category": "groupby",
        "order": 3,
        "title": "GroupBy Transform: % of Regional Sales",
        "title_zh": "GroupBy Transform：组内占比（无需 Merge！）",
        "difficulty": "Medium",
        "source": "Topfolio 2026 #10 • Pandas 面试核心考点",
        "tags": ["groupby", "transform", "broadcast"],
        "estimated_mins": 10,
        "description": (
            "面试官最爱问 `groupby().agg()` 和 `groupby().transform()` 的区别：\n"
            "`agg()` 把每组折叠成一行；`transform()` 返回与原表 **完全相同行数和索引** 的结果！\n\n"
            "给定销售记录 `df`（列：`tx_id`, `region`, `sales`），请新增两列：\n"
            "- `regional_total`: 该记录所属 `region` 的总销售额\n"
            "- `pct_of_region`: `round(sales / regional_total, 4)`"
        ),
        "hints": [
            "`df['regional_total'] = df.groupby('region')['sales'].transform('sum')`",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def add_regional_share(df: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Use groupby().transform() without merge\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def add_regional_share(df: pd.DataFrame) -> pd.DataFrame:\n"
            "    out = df.copy()\n"
            "    out['regional_total'] = out.groupby('region')['sales'].transform('sum')\n"
            "    out['pct_of_region'] = (out['sales'] / out['regional_total']).round(4)\n"
            "    return out\n"
        ),
        "complexity": {
            "pattern": "df.groupby(key)[col].transform('sum' / 'max' / 'mean')",
            "pitfall": "在需要保留明细行的特征工程与比率计算中，`transform` 比先 `agg` 再 `merge` 更简洁、内存更省。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Compute regional_total & pct_of_region",
                "fn_name": "add_regional_share",
                "input_names": ["df"],
                "setup_code": (
                    "df = pd.DataFrame({\n"
                    "    'tx_id': [1, 2, 3, 4],\n"
                    "    'region': ['East', 'East', 'West', 'West'],\n"
                    "    'sales': [25.0, 75.0, 40.0, 60.0],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'tx_id': [1, 2, 3, 4],\n"
                    "    'region': ['East', 'East', 'West', 'West'],\n"
                    "    'sales': [25.0, 75.0, 40.0, 60.0],\n"
                    "    'regional_total': [100.0, 100.0, 100.0, 100.0],\n"
                    "    'pct_of_region': [0.25, 0.75, 0.4, 0.6],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-dept-highest-salary",
        "track": "dataframe",
        "category": "groupby",
        "order": 4,
        "title": "Department Highest Salary & Dense Rank",
        "title_zh": "部门最高薪资与组内 Dense Rank（并列保留）",
        "difficulty": "Medium",
        "source": "LeetCode #184 & #178 • 30 Days of Pandas",
        "tags": ["merge", "transform", "rank"],
        "estimated_mins": 12,
        "description": (
            "给定 `employee`（列：`id`, `name`, `salary`, `departmentId`）和 `department`（列：`id`, `name`）。\n"
            "找出每个部门中 **薪资最高** 的所有员工（如有并列全部保留）。\n"
            "返回列：`['Department', 'Employee', 'Salary']`，按 `Department`, `Employee` 升序排列。"
        ),
        "hints": [
            "先 `merge` 连接部门名（注意重命名避免 `name_x`/`name_y` 混淆）。",
            "再用 `groupby('Department')['salary'].transform('max')` 筛选 `salary == max_salary`（或使用 `rank(method='dense', ascending=False) == 1`）。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def department_highest_salary(employee: pd.DataFrame, department: pd.DataFrame) -> pd.DataFrame:\n"
            "    merged = employee.merge(\n"
            "        department.rename(columns={'id': 'departmentId', 'name': 'Department'}),\n"
            "        on='departmentId',\n"
            "        how='inner',\n"
            "    )\n"
            "    max_sal = merged.groupby('Department')['salary'].transform('max')\n"
            "    res = merged.loc[merged['salary'] == max_sal, ['Department', 'name', 'salary']]\n"
            "    return (\n"
            "        res.rename(columns={'name': 'Employee', 'salary': 'Salary'})\n"
            "           .sort_values(['Department', 'Employee'])\n"
            "           .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": "merge + groupby().transform('max') 或 groupby().rank(method='dense', ascending=False)",
            "pitfall": "若改考 Top-3，只需把 `transform('max')` 换成 `groupby('Department')['salary'].rank(method='dense', ascending=False) <= 3`！",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Handles ties in department max salary",
                "fn_name": "department_highest_salary",
                "input_names": ["employee", "department"],
                "setup_code": (
                    "employee = pd.DataFrame({\n"
                    "    'id': [1, 2, 3, 4, 5],\n"
                    "    'name': ['Joe', 'Jim', 'Henry', 'Sam', 'Max'],\n"
                    "    'salary': [70000, 90000, 80000, 60000, 90000],\n"
                    "    'departmentId': [1, 1, 2, 2, 1],\n"
                    "})\n"
                    "department = pd.DataFrame({'id': [1, 2], 'name': ['IT', 'Sales']})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'Department': ['IT', 'IT', 'Sales'],\n"
                    "    'Employee': ['Jim', 'Max', 'Henry'],\n"
                    "    'Salary': [90000, 90000, 80000],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-nth-highest-salary",
        "track": "dataframe",
        "category": "groupby",
        "order": 5,
        "title": "Nth Highest Distinct Salary (Null Edge Case)",
        "title_zh": "第 N 高的不重复薪资（不足 N 项返回 None）",
        "difficulty": "Medium",
        "source": "LeetCode #177 • 30 Days of Pandas 经典陷阱题",
        "tags": ["drop_duplicates", "sort_values", "edge case"],
        "estimated_mins": 10,
        "description": (
            "给定表 `employee`（列：`id`, `salary`）和正整数 `n`。\n"
            "返回第 `n` 高的 **不同** 薪资，列名为 `f'getNthHighestSalary({n})'`。\n"
            "关键陷阱：如果不同薪资数不足 `n` 个（或 `n <= 0`），不要返回空表，必须返回含一行 `None` 的 DataFrame！"
        ),
        "hints": [
            "先 `distinct = employee['salary'].drop_duplicates().sort_values(ascending=False)`。",
            "如果 `n <= 0 or len(distinct) < n`，返回 `pd.DataFrame({col_name: [None]})`，否则取 `distinct.iloc[n - 1]`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def nth_highest_salary(employee: pd.DataFrame, n: int) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def nth_highest_salary(employee: pd.DataFrame, n: int) -> pd.DataFrame:\n"
            "    col_name = f'getNthHighestSalary({n})'\n"
            "    distinct = employee['salary'].dropna().drop_duplicates().sort_values(ascending=False)\n"
            "    if n <= 0 or len(distinct) < n:\n"
            "        return pd.DataFrame({col_name: [None]})\n"
            "    return pd.DataFrame({col_name: [distinct.iloc[n - 1]]})\n"
        ),
        "complexity": {
            "pattern": "drop_duplicates -> sort_values -> iloc[n-1] with null fallback",
            "pitfall": "LeetCode Pandas 最常见 WA 原因：返回了 0 行空 DataFrame 而不是 1 行 `[None]`。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "N=2 with duplicate max",
                "fn_name": "nth_highest_salary",
                "input_names": ["employee"],
                "extra_args": [2],
                "setup_code": "employee = pd.DataFrame({'id': [1, 2, 3], 'salary': [300, 300, 100]})",
                "expected_code": "expected = pd.DataFrame({'getNthHighestSalary(2)': [100]})",
            },
            {
                "kind": "dataframe",
                "name": "N exceeds distinct count -> None row",
                "fn_name": "nth_highest_salary",
                "input_names": ["employee"],
                "extra_args": [3],
                "setup_code": "employee = pd.DataFrame({'id': [1, 2], 'salary': [100, 100]})",
                "expected_code": "expected = pd.DataFrame({'getNthHighestSalary(3)': [None]})",
            },
        ],
    },

    # ==================== 5. MERGE, RESHAPE & CARDINALITY ====================
    {
        "id": "df-cardinality-trap",
        "track": "dataframe",
        "category": "merge_reshape",
        "order": 1,
        "title": "Safe Join: Avoid Row Multiplication (Cardinality Trap)",
        "title_zh": "防表膨胀陷阱：先聚合再 Merge (Reddit 2026 实测考点)",
        "difficulty": "Medium",
        "source": "Reddit r/datascience Oct 2026 • Join Grain & Cardinality",
        "tags": ["merge", "validate", "grain"],
        "estimated_mins": 12,
        "description": (
            "2026 年 10 月 Reddit r/datascience 面试官特别指出：考察候选人是否懂 **数据粒度（Grain）和关联基数（Join Cardinality）**，防止多对多 join 导致行翻倍、回归指标失真！\n\n"
            "给定客户主表 `customers`（列：`cust_id`, `tier`，主表已去重但请用 `validate` 或逻辑保障）和订单表 `orders`（列：`order_id`, `cust_id`, `amount`，一个客户有多笔订单）以及客服工单表 `tickets`（列：`ticket_id`, `cust_id`）。\n"
            "请以 **1 个客户 1 行** 的粒度返回 `['cust_id', 'tier', 'total_spend', 'ticket_count']`，缺失消费或工单补 `0`，按 `cust_id` 升序排列。"
        ),
        "hints": [
            "绝对不要把 `customers`, `orders`, `tickets` 直接全部 `merge` 再聚合，那样会导致 `orders × tickets` 笛卡尔积膨胀！",
            "正确做法：先分别将 `orders` 按 `cust_id` 聚合成 1:1 表、`tickets` 按 `cust_id` 聚合成 1:1 表，再与 `customers` 做 `left merge(..., validate='one_to_one')`！",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def build_customer_summary(\n"
            "    customers: pd.DataFrame,\n"
            "    orders: pd.DataFrame,\n"
            "    tickets: pd.DataFrame,\n"
            ") -> pd.DataFrame:\n"
            "    # Aggregate each child table before merging!\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def build_customer_summary(\n"
            "    customers: pd.DataFrame,\n"
            "    orders: pd.DataFrame,\n"
            "    tickets: pd.DataFrame,\n"
            ") -> pd.DataFrame:\n"
            "    ord_agg = orders.groupby('cust_id', as_index=False).agg(total_spend=('amount', 'sum'))\n"
            "    tkt_agg = tickets.groupby('cust_id', as_index=False).agg(ticket_count=('ticket_id', 'count'))\n"
            "    out = (\n"
            "        customers[['cust_id', 'tier']]\n"
            "        .merge(ord_agg, on='cust_id', how='left', validate='one_to_one')\n"
            "        .merge(tkt_agg, on='cust_id', how='left', validate='one_to_one')\n"
            "        .fillna({'total_spend': 0.0, 'ticket_count': 0})\n"
            "        .sort_values('cust_id')\n"
            "        .reset_index(drop=True)\n"
            "    )\n"
            "    out['ticket_count'] = out['ticket_count'].astype(int)\n"
            "    return out\n"
        ),
        "complexity": {
            "pattern": "Pre-aggregate child tables -> merge(..., validate='one_to_one')",
            "pitfall": "在 `pd.merge` 中加上 `validate='one_to_one'` 或 `'many_to_one'` 是生产级防御编程，能在面试中展示极强工程素养。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "No Cartesian product across orders & tickets",
                "fn_name": "build_customer_summary",
                "input_names": ["customers", "orders", "tickets"],
                "setup_code": (
                    "customers = pd.DataFrame({'cust_id': [1, 2, 3], 'tier': ['Gold', 'Silver', 'Bronze']})\n"
                    "orders = pd.DataFrame({'order_id': [10, 11, 12], 'cust_id': [1, 1, 2], 'amount': [50.0, 70.0, 30.0]})\n"
                    "tickets = pd.DataFrame({'ticket_id': [100, 101, 102], 'cust_id': [1, 1, 1]})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'cust_id': [1, 2, 3],\n"
                    "    'tier': ['Gold', 'Silver', 'Bronze'],\n"
                    "    'total_spend': [120.0, 30.0, 0.0],\n"
                    "    'ticket_count': [3, 0, 0],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-cross-join",
        "track": "dataframe",
        "category": "merge_reshape",
        "order": 2,
        "title": "Cross Join & Zero-Count Preservation",
        "title_zh": "交叉连接：保留 0 次出现组合 (Students & Exams)",
        "difficulty": "Easy",
        "source": "LeetCode #1280 • 30 Days of Pandas",
        "tags": ["cross join", "merge", "fillna"],
        "estimated_mins": 12,
        "description": (
            "给定 `students`（`student_id`, `student_name`）、`subjects`（`subject_name`）和 `examinations`（`student_id`, `subject_name`）。\n"
            "计算每个学生参加每门科目的考试次数（即使 0 次也要保留！）。\n"
            "返回 `['student_id', 'student_name', 'subject_name', 'attended_exams']`，按 `student_id`, `subject_name` 升序排列。"
        ),
        "hints": [
            "先用 `students.merge(subjects, how='cross')` 构造完整笛卡尔积骨架。",
            "再将 `examinations` 分组计数后 `left merge` 回骨架表并 `fillna(0)`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def students_and_examinations(\n"
            "    students: pd.DataFrame,\n"
            "    subjects: pd.DataFrame,\n"
            "    examinations: pd.DataFrame,\n"
            ") -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def students_and_examinations(\n"
            "    students: pd.DataFrame,\n"
            "    subjects: pd.DataFrame,\n"
            "    examinations: pd.DataFrame,\n"
            ") -> pd.DataFrame:\n"
            "    grid = students.merge(subjects, how='cross')\n"
            "    counts = (\n"
            "        examinations.groupby(['student_id', 'subject_name'], as_index=False)\n"
            "                    .size()\n"
            "                    .rename(columns={'size': 'attended_exams'})\n"
            "    )\n"
            "    out = grid.merge(counts, on=['student_id', 'subject_name'], how='left')\n"
            "    out['attended_exams'] = out['attended_exams'].fillna(0).astype(int)\n"
            "    return out.sort_values(['student_id', 'subject_name']).reset_index(drop=True)\n"
        ),
        "complexity": {
            "pattern": "df1.merge(df2, how='cross') + left merge counts + fillna(0)",
            "pitfall": "在日期序列或指标维度补全中，`cross join + left join + fillna(0)` 是极常见的标准套路。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "All student-subject pairs with zero counts",
                "fn_name": "students_and_examinations",
                "input_names": ["students", "subjects", "examinations"],
                "setup_code": (
                    "students = pd.DataFrame({'student_id': [1, 2], 'student_name': ['Alice', 'Bob']})\n"
                    "subjects = pd.DataFrame({'subject_name': ['Math', 'Physics']})\n"
                    "examinations = pd.DataFrame({'student_id': [1, 1], 'subject_name': ['Math', 'Math']})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'student_id': [1, 1, 2, 2],\n"
                    "    'student_name': ['Alice', 'Alice', 'Bob', 'Bob'],\n"
                    "    'subject_name': ['Math', 'Physics', 'Math', 'Physics'],\n"
                    "    'attended_exams': [2, 0, 0, 0],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-pivot-and-melt",
        "track": "dataframe",
        "category": "merge_reshape",
        "order": 3,
        "title": "Long <-> Wide Reshaping (pivot_table & melt)",
        "title_zh": "长宽表互转：pivot_table 与 melt",
        "difficulty": "Medium",
        "source": "LeetCode #1795 & Topfolio 2026 #11",
        "tags": ["pivot_table", "melt", "reshape"],
        "estimated_mins": 12,
        "description": (
            "1) 实现 `wide_to_long(products)`：给定宽表 `products`（列：`product_id`, `store1`, `store2`, `store3`，某些商店价格为 `NaN`），将其转为长表 `['product_id', 'store', 'price']`，丢弃 `price` 为空的行，并按 `product_id`, `store` 升序排列。\n"
            "2) 本题测试 `wide_to_long`（同时参考答案及 Cookbook 也涵盖 `pivot_table`）。"
        ),
        "hints": [
            "`pd.melt(products, id_vars=['product_id'], value_vars=['store1', 'store2', 'store3'], var_name='store', value_name='price').dropna(subset=['price'])`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def wide_to_long(products: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def wide_to_long(products: pd.DataFrame) -> pd.DataFrame:\n"
            "    store_cols = [c for c in products.columns if c != 'product_id']\n"
            "    long_df = pd.melt(\n"
            "        products,\n"
            "        id_vars=['product_id'],\n"
            "        value_vars=store_cols,\n"
            "        var_name='store',\n"
            "        value_name='price',\n"
            "    ).dropna(subset=['price'])\n"
            "    long_df['price'] = long_df['price'].astype(int)\n"
            "    return long_df.sort_values(['product_id', 'store']).reset_index(drop=True)\n"
        ),
        "complexity": {
            "pattern": "pd.melt(id_vars=..., value_vars=..., var_name=..., value_name=...)",
            "pitfall": "如果存在重复 `(index, columns)` 键时，`df.pivot()` 会直接报错，而 `df.pivot_table(..., aggfunc='sum')` 可以安全聚合。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Melt store prices dropping nulls",
                "fn_name": "wide_to_long",
                "input_names": ["products"],
                "setup_code": (
                    "products = pd.DataFrame({\n"
                    "    'product_id': [0, 1],\n"
                    "    'store1': [95, 70],\n"
                    "    'store2': [100, None],\n"
                    "    'store3': [105, 80],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'product_id': [0, 0, 0, 1, 1],\n"
                    "    'store': ['store1', 'store2', 'store3', 'store1', 'store3'],\n"
                    "    'price': [95, 100, 105, 70, 80],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-explode-tags",
        "track": "dataframe",
        "category": "merge_reshape",
        "order": 4,
        "title": "Split & Explode Nested Tags + Count",
        "title_zh": "嵌套标签列拆分展开 (str.split + explode)",
        "difficulty": "Medium",
        "source": "Data Engineering ETL 高频面试题",
        "tags": ["explode", "str.split", "value_counts"],
        "estimated_mins": 10,
        "description": (
            "给定文章表 `articles`（列：`article_id`, `tags`），其中 `tags` 是逗号分隔字符串（如 `'python,pandas,sql'`，可能含空格或为空 `None`）。\n"
            "请统计每个标签出现的文章次数（同一篇文章若有重复标签只算 1 次），返回 `['tag', 'count']`，按 `count` 降序、同次数按 `tag` 升序排列。"
        ),
        "hints": [
            "先 `dropna(subset=['tags'])`，用 `.str.split(',')` 拆分成列表再 `.explode()` 炸开成多行，然后 `.str.strip()`，去重 `drop_duplicates(['article_id', 'tag'])` 后统计。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def count_article_tags(articles: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def count_article_tags(articles: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = articles.dropna(subset=['tags']).copy()\n"
            "    df['tag'] = df['tags'].str.split(',')\n"
            "    exploded = df[['article_id', 'tag']].explode('tag')\n"
            "    exploded['tag'] = exploded['tag'].str.strip()\n"
            "    exploded = exploded.loc[exploded['tag'] != ''].drop_duplicates(['article_id', 'tag'])\n"
            "    return (\n"
            "        exploded.groupby('tag', as_index=False)\n"
            "                .agg(count=('article_id', 'count'))\n"
            "                .sort_values(['count', 'tag'], ascending=[False, True])\n"
            "                .reset_index(drop=True)\n"
            "    )\n"
        ),
        "complexity": {
            "pattern": "df['col'].str.split(',').explode().str.strip()",
            "pitfall": "面试中处理 JSON 数组或逗号分隔标签列，绝不要用 `iterrows()`，`.explode()` 一行搞定。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Explode tags with spaces and duplicates",
                "fn_name": "count_article_tags",
                "input_names": ["articles"],
                "setup_code": (
                    "articles = pd.DataFrame({\n"
                    "    'article_id': [1, 2, 3],\n"
                    "    'tags': ['python, pandas, python', 'pandas, sql', None],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'tag': ['pandas', 'python', 'sql'],\n"
                    "    'count': [2, 1, 1],\n"
                    "})"
                ),
            }
        ],
    },

    # ==================== 6. WINDOW, SHIFT, CUT & TIME SERIES ====================
    {
        "id": "df-rolling-expanding",
        "track": "dataframe",
        "category": "window_vec",
        "order": 1,
        "title": "Rolling 3-Day Mean & Expanding Cumulative Sum",
        "title_zh": "滑动窗口均值与累计求和 (rolling & expanding)",
        "difficulty": "Medium",
        "source": "Topfolio 2026 #12 • 金融/业务时间序列",
        "tags": ["rolling", "expanding", "sort_values"],
        "estimated_mins": 12,
        "description": (
            "给定乱序的每日营收表 `revenue`（列：`store_id`, `date`, `amount`）。\n"
            "请按每个 `store_id` 内部按 `date` 升序排列，计算：\n"
            "- `rolling_3d_avg`: 含当日在内最近最多 3 条记录的移动均值（`min_periods=1`，保留 2 位小数）\n"
            "- `cum_revenue`: 该门店从第 1 天起的累计营收（`cumsum`）\n"
            "最后按 `['store_id', 'date']` 升序返回 `['store_id', 'date', 'amount', 'rolling_3d_avg', 'cum_revenue']`。"
        ),
        "hints": [
            "必须先 `df = df.sort_values(['store_id', 'date'])`！",
            "`df.groupby('store_id')['amount'].transform(lambda s: s.rolling(3, min_periods=1).mean().round(2))` 或 `rolling(3, min_periods=1).mean().reset_index(level=0, drop=True)`。",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def add_rolling_metrics(revenue: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def add_rolling_metrics(revenue: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = revenue.copy()\n"
            "    df['date'] = pd.to_datetime(df['date'])\n"
            "    df = df.sort_values(['store_id', 'date']).reset_index(drop=True)\n"
            "    df['rolling_3d_avg'] = (\n"
            "        df.groupby('store_id')['amount']\n"
            "          .rolling(window=3, min_periods=1)\n"
            "          .mean()\n"
            "          .reset_index(level=0, drop=True)\n"
            "          .round(2)\n"
            "    )\n"
            "    df['cum_revenue'] = df.groupby('store_id')['amount'].cumsum()\n"
            "    df['date'] = df['date'].dt.strftime('%Y-%m-%d')\n"
            "    return df[['store_id', 'date', 'amount', 'rolling_3d_avg', 'cum_revenue']]\n"
        ),
        "complexity": {
            "pattern": "sort_values -> groupby().rolling().mean().reset_index(level=0, drop=True)",
            "pitfall": "`groupby().rolling()` 会产生 MultiIndex，需要 `.reset_index(level=0, drop=True)` 才能直接赋回原表列。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Per-store rolling 3d avg & cumsum",
                "fn_name": "add_rolling_metrics",
                "input_names": ["revenue"],
                "setup_code": (
                    "revenue = pd.DataFrame({\n"
                    "    'store_id': ['B', 'A', 'A', 'A', 'A'],\n"
                    "    'date': ['2026-01-01', '2026-01-03', '2026-01-01', '2026-01-02', '2026-01-04'],\n"
                    "    'amount': [50.0, 30.0, 10.0, 20.0, 40.0],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'store_id': ['A', 'A', 'A', 'A', 'B'],\n"
                    "    'date': ['2026-01-01', '2026-01-02', '2026-01-03', '2026-01-04', '2026-01-01'],\n"
                    "    'amount': [10.0, 20.0, 30.0, 40.0, 50.0],\n"
                    "    'rolling_3d_avg': [10.0, 15.0, 20.0, 30.0, 50.0],\n"
                    "    'cum_revenue': [10.0, 30.0, 60.0, 100.0, 50.0],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-sessionization-shift",
        "track": "dataframe",
        "category": "window_vec",
        "order": 2,
        "title": "User Sessionization with shift() & cumsum()",
        "title_zh": "用户行为切分 Session (groupby().shift + cumsum)",
        "difficulty": "Medium",
        "source": "FAANG Product DS & DE 经典面试题",
        "tags": ["shift", "cumsum", "sessionization"],
        "estimated_mins": 15,
        "description": (
            "数据面试最经典的窗口题之一：**Session 切分（等价于 SQL LAG + SUM OVER）**。\n\n"
            "给定用户点击流 `clicks`（列：`user_id`, `ts` 为整数秒时间戳）。\n"
            "规则：同一用户两次相邻点击时间差 **超过 1800 秒（30 分钟）** 则开启一个新 Session，每个用户从 `session_num = 1` 开始编号。\n"
            "请按 `['user_id', 'ts']` 升序排序后，返回包含 `['user_id', 'ts', 'session_num']` 的 DataFrame。"
        ),
        "hints": [
            "按 `['user_id', 'ts']` 排序后，计算时间差：`diff = df.groupby('user_id')['ts'].diff()`。",
            "当 `diff.isna() | (diff > 1800)` 时表示新 Session 开始（布尔列 `is_new`），然后 `df.groupby('user_id')['is_new'].cumsum()` 即为 1, 1, 2...！",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def assign_sessions(clicks: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def assign_sessions(clicks: pd.DataFrame) -> pd.DataFrame:\n"
            "    df = clicks.sort_values(['user_id', 'ts']).reset_index(drop=True).copy()\n"
            "    gap = df.groupby('user_id')['ts'].diff()\n"
            "    is_new = gap.isna() | (gap > 1800)\n"
            "    df['session_num'] = is_new.groupby(df['user_id']).cumsum().astype(int)\n"
            "    return df[['user_id', 'ts', 'session_num']]\n"
        ),
        "complexity": {
            "pattern": "gap = groupby(key)[ts].diff(); is_new = gap.isna() | (gap > thresh); is_new.groupby(key).cumsum()",
            "pitfall": "用 `diff()` + 布尔 `cumsum()` 完全向量化，零循环解决复杂会话切分！",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "30-minute session gap split",
                "fn_name": "assign_sessions",
                "input_names": ["clicks"],
                "setup_code": (
                    "clicks = pd.DataFrame({\n"
                    "    'user_id': ['u1', 'u1', 'u1', 'u2', 'u2'],\n"
                    "    'ts': [100, 500, 3000, 200, 2000],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'user_id': ['u1', 'u1', 'u1', 'u2', 'u2'],\n"
                    "    'ts': [100, 500, 3000, 200, 2000],\n"
                    "    'session_num': [1, 1, 2, 1, 1],\n"
                    "})"
                ),
            }
        ],
    },
    {
        "id": "df-cut-salary-categories",
        "track": "dataframe",
        "category": "window_vec",
        "order": 3,
        "title": "Binning with pd.cut & Preserving Zero Categories",
        "title_zh": "连续数值分箱 pd.cut（保留 0 计数分组）",
        "difficulty": "Medium",
        "source": "LeetCode #1907 • 30 Days of Pandas & Topfolio #19",
        "tags": ["pd.cut", "value_counts", "binning"],
        "estimated_mins": 12,
        "description": (
            "给定银行账户表 `accounts`（列：`account_id`, `income`）。统计三个收入区间的账户数：\n"
            "- `'Low Salary'`: `income < 20000`\n"
            "- `'Average Salary'`: `20000 <= income <= 50000`\n"
            "- `'High Salary'`: `income > 50000`\n"
            "关键要求：**即使某个区间为 0 个账户，也必须出现在结果中！** 返回列 `['category', 'accounts_count']`，顺序按上述三档顺序。"
        ),
        "hints": [
            "使用 `pd.cut(accounts['income'], bins=[-float('inf'), 19999, 50000, float('inf')], labels=['Low Salary', 'Average Salary', 'High Salary'])`。",
            "分类列（Categorical）调用 `.value_counts(sort=False)` 会自动保留计数为 0 的所有类别！",
        ],
        "starter_code": (
            "import pandas as pd\n\n"
            "def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:\n"
            "    # Write your solution here\n"
            "    pass\n"
        ),
        "solution_code": (
            "import pandas as pd\n\n"
            "def count_salary_categories(accounts: pd.DataFrame) -> pd.DataFrame:\n"
            "    labels = ['Low Salary', 'Average Salary', 'High Salary']\n"
            "    cats = pd.cut(\n"
            "        accounts['income'],\n"
            "        bins=[-float('inf'), 19999, 50000, float('inf')],\n"
            "        labels=labels,\n"
            "    )\n"
            "    counts = cats.value_counts(sort=False).reindex(labels, fill_value=0)\n"
            "    return pd.DataFrame({'category': counts.index.astype(str), 'accounts_count': counts.values})\n"
        ),
        "complexity": {
            "pattern": "pd.cut(..., labels=...) + value_counts().reindex(labels, fill_value=0)",
            "pitfall": "注意边界：`pd.cut` 默认右闭区间 `(a, b]`，所以 `19999` 作为上界正好排除 `20000`（若 income 为浮点，可用 `right=False` 配 `[0, 20000)`，或直接 `np.select` + `reindex`）。",
        },
        "test_cases": [
            {
                "kind": "dataframe",
                "name": "Zero count in Average Salary preserved",
                "fn_name": "count_salary_categories",
                "input_names": ["accounts"],
                "setup_code": (
                    "accounts = pd.DataFrame({\n"
                    "    'account_id': [3, 2, 8, 6],\n"
                    "    'income': [108939, 12747, 87709, 91796],\n"
                    "})"
                ),
                "expected_code": (
                    "expected = pd.DataFrame({\n"
                    "    'category': ['Low Salary', 'Average Salary', 'High Salary'],\n"
                    "    'accounts_count': [1, 0, 3],\n"
                    "})"
                ),
            }
        ],
    },
]


DATAFRAME_COOKBOOK: List[Dict[str, Any]] = [
    {
        "id": "cb-inspect",
        "category": "1. 数据探索与类型内存检查 (Inspect & Memory)",
        "summary": "拿到未知 DataFrame 时前 30 秒必敲的检查代码与内存优化。",
        "code": (
            "import pandas as pd\n"
            "import numpy as np\n\n"
            "df = pd.DataFrame({\n"
            "    'id': [1, 2, 3, 4],\n"
            "    'dept': ['Eng', 'Eng', 'Sales', 'HR'],\n"
            "    'salary': [120000.0, 130000.0, None, 95000.0],\n"
            "})\n\n"
            "print('Shape:', df.shape)\n"
            "print('Nulls:\\n', df.isna().sum())\n"
            "print('Dtypes:\\n', df.dtypes)\n"
            "print('Memory (bytes):', df.memory_usage(deep=True).sum())\n"
            "# 优化：低基数字符串转 category，数字 downcast\n"
            "df['dept'] = df['dept'].astype('category')\n"
            "df['id'] = pd.to_numeric(df['id'], downcast='integer')\n"
            "result = df\n"
        ),
    },
    {
        "id": "cb-select-filter",
        "category": "2. 筛选、切片与反连接 (.loc / .iloc / .query / ~isin)",
        "summary": "所有行/列筛选方式及避免 SettingWithCopyWarning 的标准写法。",
        "code": (
            "import pandas as pd\n\n"
            "df = pd.DataFrame({\n"
            "    'user_id': [1, 2, 3, 4],\n"
            "    'country': ['US', 'CA', 'US', 'UK'],\n"
            "    'spend': [250, 80, 120, 300],\n"
            "})\n"
            "banned_ids = [4]\n\n"
            "# 1) .loc 布尔过滤 + 选列（防链式索引）\n"
            "us_high = df.loc[(df['country'] == 'US') & (df['spend'] >= 100), ['user_id', 'spend']]\n\n"
            "# 2) .query()（大表更省内存，可读性强）\n"
            "q_res = df.query(\"country in ['US', 'UK'] and spend > 100\")\n\n"
            "# 3) Anti-Join 反连接（排除黑名单）\n"
            "active = df.loc[~df['user_id'].isin(banned_ids)].copy()\n\n"
            "# 4) .loc 条件原地安全赋值\n"
            "active.loc[active['spend'] >= 200, 'tier'] = 'VIP'\n"
            "active['tier'] = active['tier'].fillna('Regular')\n"
            "print(active)\n"
            "result = active\n"
        ),
    },
    {
        "id": "cb-missing-dedup",
        "category": "3. 缺失值填充与 CDC 去重 (fillna / ffill / drop_duplicates)",
        "summary": "组内中位数填充、前向填充、以及保留每个主键最新一条记录。",
        "code": (
            "import pandas as pd\n\n"
            "df = pd.DataFrame({\n"
            "    'user_id': [1, 1, 2, 2],\n"
            "    'dept': ['Eng', 'Eng', 'Sales', 'Sales'],\n"
            "    'ts': ['2026-01-01', '2026-01-05', '2026-01-02', '2026-01-03'],\n"
            "    'score': [80.0, None, 70.0, 90.0],\n"
            "})\n\n"
            "# 1) 按组均值/中位数填充\n"
            "df['score'] = df['score'].fillna(df.groupby('dept')['score'].transform('median'))\n\n"
            "# 2) 时间序列前向填充（Pandas 2.1+ 用 .ffill() 而非 fillna(method='ffill')）\n"
            "df['score'] = df.groupby('user_id')['score'].ffill()\n\n"
            "# 3) 保留每个 user_id 最新一条记录\n"
            "latest = (\n"
            "    df.assign(ts=lambda d: pd.to_datetime(d['ts']))\n"
            "      .sort_values('ts')\n"
            "      .drop_duplicates(subset=['user_id'], keep='last')\n"
            "      .reset_index(drop=True)\n"
            ")\n"
            "print(latest)\n"
            "result = latest\n"
        ),
    },
    {
        "id": "cb-str-dt",
        "category": "4. 字符串与时间处理 (.str & .dt 向量化)",
        "summary": "清洗文本、正则捕获拆列、高效解析日期与提取周/月/是否周末。",
        "code": (
            "import pandas as pd\n\n"
            "df = pd.DataFrame({\n"
            "    'name': ['  alice smith ', 'BOB JONES'],\n"
            "    'loc': ['Austin, TX', 'Boston, MA'],\n"
            "    'ts': ['2026-10-17 09:30:00', '2026-10-19 14:00:00'],\n"
            "})\n\n"
            "df['clean_name'] = df['name'].str.strip().str.title()\n"
            "df[['city', 'state']] = df['loc'].str.extract(r'([A-Za-z\\s]+),\\s*([A-Z]{2})')\n"
            "dt = pd.to_datetime(df['ts'], format='%Y-%m-%d %H:%M:%S')\n"
            "df['month'] = dt.dt.strftime('%Y-%m')\n"
            "df['is_weekend'] = dt.dt.dayofweek >= 5\n"
            "print(df)\n"
            "result = df\n"
        ),
    },
    {
        "id": "cb-groupby-rank",
        "category": "5. 分组聚合、组内广播与排名 (agg / transform / rank)",
        "summary": "Named Aggregation、组内占比计算、以及组内 Dense Rank Top-K。",
        "code": (
            "import pandas as pd\n\n"
            "df = pd.DataFrame({\n"
            "    'dept': ['Eng', 'Eng', 'Eng', 'Sales', 'Sales'],\n"
            "    'emp': ['A', 'B', 'C', 'D', 'E'],\n"
            "    'salary': [150, 150, 120, 110, 90],\n"
            "})\n\n"
            "# 1) Named Aggregation (折叠为每组一行)\n"
            "summary = df.groupby('dept', as_index=False).agg(\n"
            "    headcount=('emp', 'nunique'),\n"
            "    avg_sal=('salary', 'mean'),\n"
            "    max_sal=('salary', 'max'),\n"
            ")\n"
            "print('Summary:\\n', summary)\n\n"
            "# 2) Transform + Dense Rank (保留明细行)\n"
            "df['dept_total'] = df.groupby('dept')['salary'].transform('sum')\n"
            "df['pct_dept'] = (df['salary'] / df['dept_total']).round(3)\n"
            "df['rank'] = df.groupby('dept')['salary'].rank(method='dense', ascending=False).astype(int)\n"
            "print('Ranked:\\n', df)\n"
            "result = df\n"
        ),
    },
    {
        "id": "cb-merge-reshape",
        "category": "6. 表关联、长宽表互转与展开 (merge / pivot_table / melt / explode)",
        "summary": "inner/left/cross merge + validate 防膨胀、pivot_table、melt 与 explode。",
        "code": (
            "import pandas as pd\n\n"
            "wide = pd.DataFrame({'store': ['S1', 'S2'], 'Q1': [100, 80], 'Q2': [120, 90]})\n"
            "# 宽 -> 长 (melt)\n"
            "long_df = pd.melt(wide, id_vars=['store'], value_vars=['Q1', 'Q2'], var_name='quarter', value_name='rev')\n"
            "print('Long:\\n', long_df)\n\n"
            "# 长 -> 宽 (pivot_table)\n"
            "back_wide = long_df.pivot_table(index='store', columns='quarter', values='rev', aggfunc='sum', fill_value=0).reset_index()\n"
            "back_wide.columns.name = None\n"
            "print('Wide:\\n', back_wide)\n"
            "result = back_wide\n"
        ),
    },
    {
        "id": "cb-window-vec",
        "category": "7. 滑动窗口、滞后差分、分箱与向量化 (rolling / shift / cut / np.select)",
        "summary": "移动平均、环比增长率 pct_change / shift、分位数分箱 qcut 与无循环条件分支。",
        "code": (
            "import pandas as pd\n"
            "import numpy as np\n\n"
            "df = pd.DataFrame({\n"
            "    'day': pd.date_range('2026-01-01', periods=6, freq='D'),\n"
            "    'sales': [100, 120, 90, 150, 200, 180],\n"
            "})\n\n"
            "df['prev_sales'] = df['sales'].shift(1)\n"
            "df['dod_pct'] = (df['sales'].pct_change() * 100).round(2)\n"
            "df['rolling_3d'] = df['sales'].rolling(3, min_periods=1).mean().round(2)\n"
            "df['cum_sales'] = df['sales'].cumsum()\n"
            "df['tier'] = pd.qcut(df['sales'], q=3, labels=['Low', 'Mid', 'High'])\n"
            "df['alert'] = np.where(df['sales'] < 100, 'DIP', 'OK')\n"
            "print(df)\n"
            "result = df\n"
        ),
    },
]
