"""Pydantic schema models for structuring the Asset Manager Package output."""

from typing import List, Dict, Any
from pydantic import BaseModel, Field


class AssetManagerPackage(BaseModel):
    launch_readiness_score: int = Field(..., description="Overall launch readiness score (0-100)")
    missing_assets: List[str] = Field(..., description="List of missing assets or components detected during validation")
    executive_summary: str = Field(..., description="Executive summary of the launch platform readiness")
    brand_assets_summary: str = Field(..., description="Summary of the brand strategy deliverables")
    website_assets_summary: str = Field(..., description="Summary of the website strategy and blueprint deliverables")
    linkedin_assets_summary: str = Field(..., description="Summary of the LinkedIn content deliverables")
    marketing_assets_summary: str = Field(..., description="Summary of the marketing creative image prompts")
    recommended_next_actions: List[str] = Field(..., description="Recommended next actions checklist")
    final_launch_package: Dict[str, Any] = Field(
        ...,
        description="Consolidated final launch package containing business overview, strategies, timeline, and recommendations"
    )
