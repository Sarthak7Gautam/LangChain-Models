from huggingface_hub import HfApi

api = HfApi()

models = api.list_models(
    filter='text-generation',
    inference='warm',
    limit=20
)

for model in models:
    print(model.modelId)