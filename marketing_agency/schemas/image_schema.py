from pydantic import BaseModel, Field
from typing import List, Dict, Any

class CreativeAsset(BaseModel):
    asset_id: str = Field(default="", description="Unique identifier")
    asset_type: str = Field(..., description="Type of asset, e.g. Hero Banner")
    platform: str = Field(..., description="Target platform, e.g. LinkedIn")
    title: str = Field(..., description="Human readable title")
    priority: str = Field(default="medium", description="Generation priority")
    aspect_ratio: str = Field(..., description="Target aspect ratio")
    style_profile: str = Field(..., description="Style profile keyword, e.g. fitness_brand")
    quality_level: str = Field(..., description="Quality level, e.g. premium")
    prompt: str = Field(..., description="The main generation prompt")
    negative_prompt: str = Field(default="", description="The negative generation prompt")
    brand_guidelines: Dict[str, Any] = Field(default_factory=dict, description="Brand colors and styles")
    generation_status: str = Field(default="pending_generation", description="Status of generation")
    image_url: str = Field(default="", description="Generated image URL")
    created_at: str = Field(default="", description="Creation timestamp")
    generation_metadata: Dict[str, Any] = Field(default_factory=dict, description="Metadata about the generation")

class MarketingCreativePackage(BaseModel):
    assets: List[CreativeAsset] = Field(..., description="List of creative assets to generate")
