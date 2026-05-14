# Python 环境规范

**重要：此项目必须使用 `uv` 管理 Python 环境**

## 禁止使用系统 Python

严禁直接使用 `python3`、`pip3` 等系统环境命令。

## 正确的命令方式

| 任务 | 正确命令 | 错误命令 |
|------|----------|----------|
| 运行脚本 | `uv run python main.py` | `python3 main.py` |
| 安装依赖 | `uv add package-name` | `pip install package-name` |
| 同步环境 | `uv sync` | `pip install -r requirements.txt` |
| 查看依赖 | `uv pip list` | `pip list` |

## 为什么使用 uv？

- **更快**：比 pip 快 10-100 倍
- **隔离**：每个项目独立环境，避免冲突
- **统一**：与 `pyproject.toml` 无缝集成

## 验证环境

```bash
# 检查当前 Python 版本
uv python list

# 检查项目依赖
uv pip check
```
