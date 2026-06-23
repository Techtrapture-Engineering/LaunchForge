"""Pydantic schema models for structuring the Brand Identity Package output."""

from typing import List, Optional
from pydantic import BaseModel, Field


class BrandIdentityPackage(BaseModel):
    brand_name_refinement: str = Field(..., description="Refined brand name options and explanation")
    tagline: str = Field(..., description="A catchy, memorable tagline for the brand")
    brand_positioning_statement: str = Field(..., description="A concise positioning statement defining the brand's unique space")
    brand_mission: str = Field(..., description="The brand's mission statement")
    brand_vision: str = Field(..., description="The brand's vision statement")
    color_palette: List[str] = Field(..., description="Color palette with names and hex codes")
    typography_recommendations: List[str] = Field(..., description="Font choices for headings, body, etc. and usage details")
    brand_voice_guidelines: List[str] = Field(..., description="Guidelines for writing/speaking in the brand voice")
    logo_generation_prompt: str = Field(..., description="A detailed image-generation prompt for creating a logo")
    marketing_image_prompt: str = Field(..., description="A detailed image-generation prompt for a main marketing hero image")
    social_media_creative_prompt: str = Field(..., description="A detailed image-generation prompt for a social media ad creative")

    brand_keywords: Optional[List[str]] = Field(
        default=None,
        description="Core brand keywords that describe the brand personality and positioning"
    )

    website_visual_direction: Optional[str] = Field(
        default=None,
        description="Visual direction for website design based on brand identity"
    )

    logo_style: Optional[str] = Field(
        default=None,
        description="Recommended logo style"
    )

    logo_type: Optional[str] = Field(
        default=None,
        description="Recommended logo type"
    )

    logo_visual_direction: Optional[str] = Field(
        default=None,
        description="Detailed visual direction for logo design"
    )
