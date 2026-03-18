# hw01 项目说明

## 1. 项目结构

- `src/`：八皇后求解器代码（queens.py）
- `tests/`：单元测试代码
- `prompt_log.md`：AI交互日志
- `README.md`：项目说明、运行及测试方法

## 2. 实现思路

八皇后问题采用回溯法递归求解，逐行放置皇后，确保列和斜线不冲突，保存所有有效解。

## 3. 运行方式

- 求解八皇后:
  ```bash
  python src/queens.py
  ```
- 执行单元测试:
  ```bash
  python -m unittest tests/test_queens.py
  ```

## 4. Bug处理过程

有关故意引入 Bug 和 AI 自动定位、修复的过程，请见 `prompt_log.md`。
