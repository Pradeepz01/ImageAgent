"""
Automated Verification Test Suite for ImageAgent.
Verifies prompt enhancement, client routing, parallel generation, and end-to-end execution.
"""

import sys
import os
import unittest
from pathlib import Path

# Add ImageAgent root to path
AGENT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(AGENT_DIR))

from image_intelligence import enhance_prompt, add_wordmark, validate_image_integrity, extract_brand_palette
from image_engines import HFSpacesClient, CloudflareAIClient, ParallelImageGenerator
from svg_generator import SVGLogoGenerator, fetch_iconify_svg
from agent import ImageAgent


class TestImageAgent(unittest.TestCase):

    def test_01_prompt_enhancer(self):
        """Test Gemini prompt enhancement."""
        raw = "a majestic glowing cybernetic fox"
        enhanced = enhance_prompt(raw)
        self.assertIsInstance(enhanced, str)
        self.assertGreater(len(enhanced), len(raw))
        print(f"\n[Test 1 PASSED] Enhanced: {enhanced[:100]}...")

    def test_02_spaces_client_schnell(self):
        """Test single model generation with FLUX.1-schnell."""
        client = HFSpacesClient()
        output_file = os.path.join(AGENT_DIR, "generated_images", "unit_test_schnell.png")
        res = client.generate_text_to_image(
            model_id="black-forest-labs/FLUX.1-schnell",
            prompt="A sleek obsidian sports car driving on a futuristic highway, cinematic lighting, 8k",
            output_path=output_file
        )
        self.assertTrue(res["success"], f"Generation failed: {res.get('error')}")
        self.assertTrue(os.path.exists(output_file))
        print(f"\n[Test 2 PASSED] Generated in {res['duration_seconds']}s -> {output_file}")

    def test_03_parallel_generator(self):
        """Test parallel multi-model dispatch."""
        generator = ParallelImageGenerator()
        models = [
            "black-forest-labs/FLUX.1-schnell",
            "Tongyi-MAI/Z-Image-Turbo"
        ]
        prompt = "A glowing magical tree with luminescent leaves, digital art, highly detailed"
        batch = generator.generate_parallel(prompt=prompt, models=models)
        self.assertGreater(batch["successful_count"], 0)
        print(f"\n[Test 3 PASSED] Parallel batch generated {batch['successful_count']}/{len(models)} images in {batch['total_duration_seconds']}s")

    def test_04_agent_end_to_end(self):
        """Test full ImageAgent pipeline."""
        import time
        time.sleep(3)
        agent = ImageAgent()
        manifest = agent.run(
            user_prompt="A cute astronaut cat on Mars looking at Earth",
            models=["black-forest-labs/FLUX.1-schnell"],
            enhance=True
        )
        self.assertIn("enhanced_prompt", manifest)
        self.assertGreater(manifest["successful_images"], 0)
        print(f"\n[Test 4 PASSED] Full agent run complete: {manifest['successful_images']} images created.")

    def test_05_svg_logo_generator(self):
        """Test Saltice-inspired Vector SVG Logo Generator."""
        svg_gen = SVGLogoGenerator()
        res = svg_gen.generate_logo("Cybernetic Falcon vector logo", rasterize_to_png=True)
        self.assertTrue(res["success"])
        self.assertTrue(os.path.exists(res["svg_path"]))
        self.assertGreater(os.path.getsize(res["svg_path"]), 100)
        with open(res["svg_path"], "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("<svg", content)
        self.assertIn("</svg>", content)
        print(f"\n[Test 5 PASSED] SVG Logo generated ({res['source']}) in {res['duration_seconds']}s -> {res['svg_path']}")

    def test_06_iconify_vector_fetch(self):
        """Test Iconify public vector registry fetching."""
        svg = fetch_iconify_svg("rocket")
        self.assertIsNotNone(svg)
        self.assertIn("<svg", svg)
        print(f"\n[Test 6 PASSED] Iconify open-source vector fetched: {len(svg)} bytes.")

    def test_07_cloudflare_client(self):
        """Test Cloudflare Workers AI edge GPU image generation."""
        cf = CloudflareAIClient()
        self.assertTrue(cf.is_configured, "Cloudflare credentials should be configured")
        test_out = os.path.join(AGENT_DIR, "generated_images", "unit_test_cf_flux.png")
        res = cf.generate_image(
            prompt="A minimalist glowing geometric polygon cyber-falcon, dark background, 8k",
            model="@cf/black-forest-labs/flux-1-schnell",
            output_path=test_out
        )
        self.assertTrue(res["success"], f"Cloudflare generation failed: {res.get('error')}")
        self.assertTrue(os.path.exists(test_out))
        self.assertGreater(os.path.getsize(test_out), 1000)
        print(f"\n[Test 7 PASSED] Cloudflare edge FLUX.1 rendered in {res['duration_seconds']}s -> {test_out}")

    def test_08_postprocessor_quality_and_wordmark(self):
        """Test statistical integrity check, brand palette extraction, and Pillow wordmark typesetting."""
        test_img = os.path.join(AGENT_DIR, "generated_images", "unit_test_cf_flux.png")
        if not os.path.exists(test_img):
            test_img = os.path.join(AGENT_DIR, "generated_images", "unit_test_schnell.png")

        # 1. Integrity check
        val = validate_image_integrity(test_img)
        self.assertTrue(val["valid"], f"Integrity check failed: {val.get('reason')}")
        self.assertGreater(val["variance_stddev"], 8.0)

        # 2. Brand palette extraction
        pal = extract_brand_palette(test_img)
        self.assertIn("palette", pal)
        self.assertIn("primary", pal)
        self.assertGreaterEqual(len(pal["palette"]), 3)

        # 3. Pillow typographic wordmark application
        branded = add_wordmark(test_img, text="SALTICE STUDIO", style="glass_pill")
        self.assertTrue(os.path.exists(branded))
        print(f"\n[Test 8 PASSED] Post-processing verified: std-dev={val['variance_stddev']}, primary={pal['primary']}, wordmark={os.path.basename(branded)}")


if __name__ == "__main__":
    unittest.main()
