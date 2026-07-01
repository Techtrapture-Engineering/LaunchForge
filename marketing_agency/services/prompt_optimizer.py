from typing import Dict, Any


class PromptOptimizer:
    def __init__(self):
        self.quality_modifiers = {
            "standard": (
                "high quality, professional photography, clean composition, good lighting, "
                "sharp focus, DSLR camera"
            ),
            "premium": (
                "premium product photography, highly detailed, photorealistic, "
                "cinematic lighting, 8k resolution, commercial advertising photography, "
                "shot on 85mm lens, shallow depth of field, render quality"
            ),
            "enterprise": (
                "award-winning composition, Apple keynote style, commercial campaign, "
                "hyper-realistic, masterful composition, volumetric lighting, shot on 35mm lens, "
                "pristine quality, 8k resolution, ultra-detailed, professional camera, "
                "advertising photography, perfect lighting, maximum depth of field"
            ),
        }

        self.style_profiles = {
            "premium_saas": (
                "clean lines, glowing neon accents, isometric or minimalist "
                "tech aesthetic, corporate blue and slate tones, futuristic "
                "interface elements"
            ),
            "fitness_brand": (
                "high-energy, dynamic action shots, cinematic dramatic lighting, "
                "athletic lifestyle visuals, vibrant contrast, rim lighting"
            ),
            "fintech": (
                "trustworthy, solid geometric shapes, soft professional lighting, "
                "navy blue and gold accents, secure and modern aesthetic"
            ),
            "healthcare": (
                "clean sterile whites and soft blues, compassionate subjects, "
                "bright natural lighting, soft focus background"
            ),
            "ecommerce": (
                "bright punchy colors, clean studio backdrop, product in sharp "
                "focus, dynamic lifestyle lighting"
            ),
            "startup": (
                "vibrant, innovative, collaborative workspace atmosphere, "
                "warm sunlight, energetic composition"
            ),
        }

        self.aspect_ratio_guidance = {
            "16:9": (
                "wide cinematic composition, strong horizontal layout, "
                "space for headline placement"
            ),
            "1:1": (
                "center-focused composition optimized for social media feeds"
            ),
            "4:5": (
                "vertical mobile-first composition optimized for engagement"
            ),
        }

    def generate_negative_prompt(self) -> str:
        return (
            "text artifacts, distorted hands, cropped objects, watermarks, logos, "
            "duplicate products, blurry images, bad anatomy, low quality, "
            "pixelated, ugly, poorly drawn, out of frame, extra limbs, "
            "malformed hands, artifacts, noisy background"
        )

    def apply_brand_guidelines(
        self,
        guidelines: Dict[str, Any],
        prompt: str,
    ) -> str:
        brand_context = ""

        if guidelines:
            colors = guidelines.get("color_palette", [])
            style = guidelines.get("brand_style", "")
            voice = guidelines.get("brand_voice", "")

            if colors:
                if isinstance(colors, list):
                    brand_context += (
                        f" Incorporate brand colors: {', '.join(colors)}."
                    )
                else:
                    brand_context += (
                        f" Incorporate brand colors: {colors}."
                    )

            if style:
                brand_context += (
                    f" Follow visual brand style: {style}."
                )

            if voice:
                brand_context += (
                    f" Visual tone should reflect: {voice}."
                )

        return f"{prompt}{brand_context}"

    def optimize_prompt(
        self,
        base_prompt: str,
        style_profile: str,
        quality_level: str,
        brand_guidelines: Dict[str, Any],
        aspect_ratio: str = "",
    ) -> str:
        optimized_prompt = base_prompt

        # Apply style profile
        style_modifier = self.style_profiles.get(style_profile)
        if style_modifier:
            optimized_prompt += (
                f" Style direction: {style_modifier}."
            )

        # Apply aspect ratio guidance
        ratio_modifier = self.aspect_ratio_guidance.get(aspect_ratio)
        if ratio_modifier:
            optimized_prompt += (
                f" Composition guidance: {ratio_modifier}."
            )

        # Apply brand guidelines
        optimized_prompt = self.apply_brand_guidelines(
            brand_guidelines,
            optimized_prompt,
        )

        # Apply quality level
        quality_modifier = self.quality_modifiers.get(
            quality_level,
            self.quality_modifiers["standard"],
        )

        optimized_prompt += (
            f" Quality requirements: {quality_modifier}."
        )

        return optimized_prompt.strip()

    def validate_prompt_quality(
        self,
        prompt: str,
    ) -> Dict[str, Any]:
        results = {
            "is_valid": True,
            "errors": [],
        }

        if not prompt or not prompt.strip():
            results["is_valid"] = False
            results["errors"].append(
                "Prompt cannot be empty."
            )
            return results

        if len(prompt.strip()) < 30:
            results["is_valid"] = False
            results["errors"].append(
                "Prompt lacks sufficient descriptive detail."
            )

        if len(prompt) > 4000:
            results["is_valid"] = False
            results["errors"].append(
                "Prompt exceeds maximum length."
            )

        return results