# JianDou Image

JianDou Image 是一个基于 [mflux](https://github.com/mflux-team/mflux) 的图像生成工具集，支持多种开源图像生成模型。

## 支持的模型

| 模型 | 说明 | 推理步数 |
|------|------|---------|
| [Flux2 Klein](models/flux2_klein/) | 轻量级图像生成模型，适合快速生成和测试 | 4 |
| [Z-Image Turbo](models/z_image_turbo/) | 阿里云通义实验室开发的高效图像生成模型 | 9 |

## 快速开始

### 环境要求

- Python >= 3.12
- [uv](https://github.com/astral-sh/uv) 包管理器

### 安装依赖

```bash
uv sync
```

### 运行示例

**Flux2 Klein 基础生成：**

```bash
uv run python models/flux2_klein/generate.py
```

**Z-Image Turbo 4-bit 量化版本（推荐，节省内存）：**

```bash
uv run python models/z_image_turbo/z_image_turbo_mflux_4bit.py
```

**图生图功能：**

```bash
uv run python models/z_image_turbo/img2img.py \
  --prompt "你的提示词" \
  --image "参考图路径.png" \
  --output "outputs/z_image_turbo/result.png" \
  --strength 0.7
```

## 目录结构

```text
.
├── models/                  # 模型脚本
│   ├── flux2_klein/         # Flux2 Klein 模型
│   └── z_image_turbo/       # Z-Image Turbo 模型
├── outputs/                 # 生成图像输出目录（自动生成）
└── pyproject.toml           # Python 项目配置
```

## Python 环境规范

本项目使用 `uv` 管理 Python 环境，详见 [CLAUDE.md](./CLAUDE.md)。

**禁止直接使用 `python3`、`pip3` 等系统环境命令。**

```bash
# 正确方式
uv run python models/flux2_klein/generate.py

# 错误方式
python3 models/flux2_klein/generate.py
```

## 贡献与反馈

欢迎为 JianDou Image 做出贡献！如果你发现 bug、有功能建议或想参与开发，请通过以下方式参与：

- **报告 Bug**：在 [Issues](https://github.com/imi4u36d/JianDou-image/issues) 中提交问题描述，尽量包含复现步骤和环境信息。
- **功能建议**：在 [Issues](https://github.com/imi4u36d/JianDou-image/issues) 中描述你的需求和预期效果。
- **提交代码**：Fork 仓库 → 创建分支 → 提交 Pull Request。

## License

本项目采用 Apache-2.0 License。
