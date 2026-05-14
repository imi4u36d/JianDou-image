from mflux.models.common.config import ModelConfig
from mflux.models.z_image.variants import ZImageTurbo

model = ZImageTurbo(
    model_config=ModelConfig.z_image_turbo(),
    model_path="filipstrand/Z-Image-Turbo-mflux-4bit",
)
image = model.generate_image(
    seed=456,
    prompt="A beautiful sunset over mountains with vibrant orange and purple colors",
    num_inference_steps=9,
    width=1280,
    height=720,
)
image.save("outputs/z_image_turbo/z_image_turbo_4bit_output.png")