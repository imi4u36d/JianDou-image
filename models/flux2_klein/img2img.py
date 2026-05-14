import argparse
from PIL import Image
from mflux.models.common.config import ModelConfig
from mflux.models.flux2.variants import Flux2Klein


def img2img(
    prompt: str,
    image_path: str,
    output_path: str = "outputs/flux2_klein/output.png",
    strength: float = 0.7,
    seed: int = 42,
    num_inference_steps: int = 20,
    width: int | None = None,
    height: int | None = None,
):
    """
    参考图生图

    Args:
        prompt: 文本提示词
        image_path: 参考图路径
        output_path: 输出图片路径
        strength: 重绘强度 (0.0-1.0)，值越大变化越大
        seed: 随机种子
        num_inference_steps: 推理步数
        width: 输出宽度（可选，默认使用原图宽度）
        height: 输出高度（可选，默认使用原图高度）
    """
    # 加载模型
    print("Loading model...")
    model = Flux2Klein(model_config=ModelConfig.flux2_klein_9b())

    # 加载参考图
    print(f"Loading image from {image_path}...")
    image = Image.open(image_path).convert("RGB")

    # 获取原图尺寸
    if width is None:
        width = image.width
    if height is None:
        height = image.height

    print(f"Generating image with prompt: {prompt}")
    print(f"Image size: {width}x{height}, strength: {strength}")

    # 使用 image_path 和 image_strength 参数进行 img2img
    result = model.generate_image(
        prompt=prompt,
        seed=seed,
        num_inference_steps=num_inference_steps,
        width=width,
        height=height,
        image_path=image_path,
        image_strength=strength,
    )

    # 保存结果
    result.save(output_path)
    print(f"Image saved to {output_path}")
    return result


def main():
    parser = argparse.ArgumentParser(description="Flux2 Image-to-Image Generation")
    parser.add_argument("--prompt", type=str, default="", help="Text prompt")
    parser.add_argument("--image", type=str, required=True, help="Path to reference image")
    parser.add_argument("--output", type=str, default="outputs/flux2_klein/output.png", help="Output path")
    parser.add_argument("--strength", type=float, default=0.7, help="Denoise strength (0.0-1.0)")
    parser.add_argument("--seed", type=int, default=42, help="Random seed")
    parser.add_argument("--steps", type=int, default=20, help="Number of inference steps")
    parser.add_argument("--width", type=int, default=None, help="Output width")
    parser.add_argument("--height", type=int, default=None, help="Output height")

    args = parser.parse_args()

    img2img(
        prompt=args.prompt,
        image_path=args.image,
        output_path=args.output,
        strength=args.strength,
        seed=args.seed,
        num_inference_steps=args.steps,
        width=args.width,
        height=args.height,
    )


if __name__ == "__main__":
    main()