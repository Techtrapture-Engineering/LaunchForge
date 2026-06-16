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

"""Pydantic schema models for structuring the LinkedIn Launch Package output."""

from typing import Optional, List
from pydantic import BaseModel, Field


class Hashtags(BaseModel):
    primary: List[str] = Field(..., description="Primary hashtags related directly to brand/launch")
    secondary: List[str] = Field(..., description="Secondary hashtags for broader visibility")
    industry: List[str] = Field(..., description="Industry-specific hashtags")


class CtaPackage(BaseModel):
    book_demo: str = Field(..., description="Book Demo CTA post wording or link text")
    visit_website: str = Field(..., description="Visit Website CTA post wording or link text")
    join_waitlist: str = Field(..., description="Join Waitlist CTA post wording or link text")
    contact_us: str = Field(..., description="Contact Us CTA post wording or link text")


class ProfileOptimization(BaseModel):
    headline: str = Field(..., description="Optimized professional headline")
    about_section: str = Field(..., description="Complete About section text")
    featured_section: List[str] = Field(..., description="Featured section recommendations")
    banner_suggestions: List[str] = Field(..., description="Banner graphics and visual suggestions")


class CalendarDay(BaseModel):
    day: int = Field(..., description="Day number (1 to 30)")
    topic: str = Field(..., description="Topic of the post")
    objective: str = Field(..., description="Objective of the post")

class ContentTone(BaseModel):
    primary_tone: str = Field(
        ...,
        description="Primary content tone"
    )

    secondary_tone: str = Field(
        ...,
        description="Secondary supporting tone"
    )
    writing_style: str = Field(
        ...,
        description="Writing style guidelines"
    )

class LinkedInLaunchPackage(BaseModel):
    founder_introduction_post: str = Field(..., description="Complete founder introduction post text")
    startup_launch_post: str = Field(..., description="Complete startup launch announcement post text")
    product_announcement_post: str = Field(..., description="Complete product announcement post text")
    thought_leadership_post: str = Field(..., description="Complete thought leadership post text")
    customer_pain_point_post: str = Field(..., description="Complete customer pain point post text")
    engagement_post: str = Field(..., description="Complete engagement maximizing post text")
    hashtags: Hashtags
    cta_package: CtaPackage
    linkedin_profile_optimization: ProfileOptimization
    content_calendar: List[CalendarDay]
    content_tone: Optional[ContentTone] = None


