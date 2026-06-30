import os
import unittest
from unittest.mock import patch

import config


class ImageConfigTests(unittest.TestCase):
    def test_prefers_env_override_for_image_model(self):
        with patch.dict(os.environ, {"HF_IMAGE_MODEL": "example/override-model"}, clear=False):
            self.assertEqual(config.get_hf_image_model(), "example/override-model")

    def test_uses_supported_fallback_models_when_not_configured(self):
        with patch.dict(os.environ, {}, clear=True):
            models = config.get_hf_image_models()
            self.assertIn("black-forest-labs/FLUX.1-schnell", models)
            self.assertTrue(models)


if __name__ == "__main__":
    unittest.main()
