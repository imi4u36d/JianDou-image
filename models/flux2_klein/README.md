# Flux2 Klein

Flux2 Klein 是一个轻量级图像生成模型，适合快速生成和测试。

## 脚本说明

| 脚本 | 说明 |
|------|------|
| `generate.py` | 基础图像生成 |
| `gen_flux2.py` | 原始生成脚本 |
| `img2img.py` | 图生图功能 |

## 使用方法

### 1. 基础图像生成

```bash
uv run python models/flux2_klein/generate.py
```

### 2. 图生图

```bash
uv run python models/flux2_klein/img2img.py \
  --prompt "你的提示词" \
  --image "参考图路径.png" \
  --output "outputs/flux2_klein/result.png" \
  --strength 0.7
```

## 输出文件

生成的图片保存在 `outputs/flux2_klein/` 目录下。

## 参数说明

### 图像生成

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| `seed` | 随机种子 | 640563507 |
| `num_inference_steps` | 推理步数 | 4 |
| `width` | 输出宽度 | 1280 |
| `height` | 输出高度 | 720 |

### 图生图

| 参数 | 说明 | 推荐值 |
|------|------|--------|
| `--prompt` | 文本提示词 | 自定义 |
| `--image` | 参考图路径 | 必填 |
| `--output` | 输出路径 | outputs/flux2_klein/output.png |
| `--strength` | 重绘强度 | 0.7 |
| `--seed` | 随机种子 | 42 |
| `--steps` | 推理步数 | 20 |