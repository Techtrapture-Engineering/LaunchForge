"""Pydantic schema models for structuring the Marketing Creative Package output."""

from typing import Optional
from pydantic import BaseModel, Field


class MarketingCreativePackage(BaseModel):
    hero_image_prompt: str = Field(..., description="Detailed prompt for the homepage hero image")
    product_showcase_prompt: str = Field(..., description="Detailed prompt for the product showcase image")
    feature_illustration_prompt: str = Field(..., description="Detailed prompt for the feature illustration image")
    team_image_prompt: str = Field(..., description="Detailed prompt for the team/about us image")
    website_banner_prompt: str = Field(..., description="Detailed prompt for the website banner image")
    linkedin_banner_prompt: str = Field(..., description="Detailed prompt for the LinkedIn profile banner image")
    founder_announcement_prompt: str = Field(..., description="Detailed prompt for the founder announcement creative")
    product_launch_prompt: str = Field(..., description="Detailed prompt for the product launch creative")
    thought_leadership_prompt: str = Field(..., description="Detailed prompt for the thought leadership creative")
    customer_pain_point_prompt: str = Field(..., description="Detailed prompt for the customer pain point creative")
    carousel_prompt: str = Field(..., description="Detailed prompt for a social media carousel template")
    instagram_post_prompt: str = Field(..., description="Detailed prompt for an Instagram post image")
    facebook_ad_prompt: str = Field(..., description="Detailed prompt for a Facebook ad creative")
    google_display_ad_prompt: str = Field(..., description="Detailed prompt for a Google display ad banner")
    email_campaign_prompt: str = Field(..., description="Detailed prompt for the email campaign header image")
    content_tone: Optional[str] = Field(
    default=None,
    description="Visual tone used across generated marketing assets"
)
