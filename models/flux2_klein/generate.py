from mflux.models.common.config import ModelConfig
from mflux.models.flux2.variants import Flux2Klein

model = Flux2Klein(model_config=ModelConfig.flux2_klein_9b())
image = model.generate_image(
    seed=640563507,
    prompt="",
    num_inference_steps=4,
    width=1280,
    height=720,
)
image.save("outputs/flux2_klein/flux2_klein_output.png")