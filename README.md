# period-labels

把日期区间格式化成中文标签：

- 整年：`2024年`
- 整月：`2024年1月至6月`（跨年则 `2023年11月至2024年2月`）
- 非整月：`2024年1月1日至2024年6月15日`

并支持 3 种模式：

- `strict`：不做纠偏（必须严格按闭区间才能判定整年/整月）
- `balanced`：最多纠偏一端（`start + 1 天` 或 `end - 1 天`）后可判定整年/整月（默认）
- `flexible`：允许两端都纠偏（同时对 `start`/`end` 做上述处理）

## 安装（从 GitHub）

### 作为“全局 CLI 工具”安装

```bash
uv tool install git+https://github.com/PyBalance/period-labels
```

如果提示 PATH 未包含工具目录，可用：

```bash
uv tool update-shell
```

### 作为依赖安装到某个项目

```bash
uv add git+https://github.com/PyBalance/period-labels
```

或 pip 兼容方式：

```bash
uv pip install "git+https://github.com/PyBalance/period-labels"
```

## 使用

### 作为命令行工具（CLI）

```bash
period-label --start 2023-12-31 --end 2024-12-31 --mode balanced
# 2024年
```

查看帮助：

```bash
period-label --help
```

### 作为库引用（import）

```python
from datetime import date

from period_labels import PeriodLabelMode, period_label

print(period_label(date(2023, 12, 31), date(2024, 12, 31), PeriodLabelMode.BALANCED))
# 2024年
```

## 开发

```bash
uv sync
uv run pytest
```
