import os

class NormalizerModel:
    def __init__(self, model_dir: str):
        self.model_dir = model_dir
        # In serverless we avoid heavy frameworks; pretend no model is loaded
        self.loaded = False

    def refine(self, text: str) -> str:
        # No-op refinement; plug a remote model call here if needed.
        return text