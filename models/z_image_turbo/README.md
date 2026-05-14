# Z-Image Turbo

Z-Image Turbo 是阿里云通义实验室开发的高效图像生成模型，支持快速生成高质量图像。

## 模型变体

| 脚本 | 说明 |
|------|------|
| `generate.py` | 使用标准 Z-Image Turbo 模型 |
| `z_image_turbo_mflux_4bit.py` | 使用 4-bit 量化版本（推荐，节省内存） |
| `img2img.py` | 图生图功能 |

## 使用方法

### 1. 使用 4-bit 量化版本（推荐）

```bash
uv run python models/z_image_turbo/z_image_turbo_mflux_4bit.py
```

### 2. 使用标准版本

```bash
uv run python models/z_image_turbo/generate.py
```

### 3. 图生图

```bash
uv run python models/z_image_turbo/img2img.py \
  --prompt "你的提示词" \
  --image "参考图路径.png" \
  --output "outputs/z_image_turbo/result.png" \
  --strength 0.7
```

## 输出文件

生成的图片保存在 `outputs/z_image_turbo/` 目录下。

## 参数说明

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| `seed` | 随机种子 | 456 |
| `num_inference_steps` | 推理步数 | 9 |
| `width` | 输出宽度 | 1280 |
| `height` | 输出高度 | 720 |

### 图生图参数

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| `--prompt` | 文本提示词 | 自定义 |
| `--image` | 参考图路径 | 必填 |
| `--output` | 输出路径 | outputs/z_image_turbo/output.png |
| `--strength` | 重绘强度 | 0.7 |
| `--seed` | 随机种子 | 42 |
| `--steps` | 推理步数 | 9 |
| `--guidance` | 引导强度 | 自动 |
| `--negative-prompt` | 负向提示词 | 空 |

## 示例效果

Z-Image Turbo 可以在 9 步内生成高质量图像，是目前最快的开源图像生成模型之一。