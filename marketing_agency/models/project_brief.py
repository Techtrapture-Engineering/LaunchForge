# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Pydantic schema models for sharing project brief definitions across agents."""

from typing import List, Optional
from pydantic import BaseModel, Field


class BusinessInfo(BaseModel):
    company_name: str = Field(..., description="Name of the company/product")
    industry: str = Field(..., description="The industry or market vertical")
    description: str = Field(..., description="Detailed description of the product or service")
    usp: str = Field(..., description="Unique Selling Proposition (what makes it different)")
    key_features: List[str] = Field(default_factory=list, description="Key features or offerings")


class TargetAudience(BaseModel):
    demographics: str = Field(..., description="Age, occupation, role, location, etc.")
    pain_points: List[str] = Field(default_factory=list, description="Core struggles/problems the audience faces")
    interests: List[str] = Field(default_factory=list, description="Common interests or behaviors")


class BrandIdentity(BaseModel):
    tone_of_voice: str = Field(..., description="Tone or voice of the brand (e.g. professional, friendly)")
    aesthetic: str = Field(..., description="Visual aesthetic or design style")
    color_palette: List[str] = Field(default_factory=list, description="Preferred colors or color scheme")
    visual_notes: Optional[str] = Field(None, description="Additional notes for brand graphics/logo")


class WebsiteRequirements(BaseModel):
    purpose: str = Field(..., description="Primary goal or call-to-action of the website")
    pages: List[str] = Field(default_factory=list, description="List of pages needed (e.g., home, contact, pricing)")
    features: List[str] = Field(default_factory=list, description="Essential features (e.g. ecommerce, blog, forms)")


class MarketingRequirements(BaseModel):
    channels: List[str] = Field(default_factory=list, description="Target marketing channels (e.g., LinkedIn, Email, SEO)")
    timeline: str = Field(..., description="Target launch timeline or date")
    budget_scale: str = Field(..., description="Estimated budget scale or size (e.g., bootstrapped, enterprise, scale-up)")


class ProjectBrief(BaseModel):
    business_info: BusinessInfo
    target_audience: TargetAudience
    brand_identity: BrandIdentity
    website_requirements: WebsiteRequirements
    marketing_requirements: MarketingRequirements
