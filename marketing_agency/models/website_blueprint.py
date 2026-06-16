"""Pydantic schema models for structuring the Website Blueprint output."""

from typing import Optional, List
from pydantic import BaseModel, Field


class WebsiteStrategy(BaseModel):
    website_goal: str = Field(..., description="The main goal of the website")
    target_audience: str = Field(..., description="Target audience description")
    primary_cta: str = Field(..., description="Primary call to action")
    secondary_cta: str = Field(..., description="Secondary call to action")
    key_user_journey: str = Field(..., description="Brief description of the user journey")
    conversion_goal: Optional[str] = Field(default=None,description="Primary business conversion goal")


class HomepageSection(BaseModel):
    purpose: str = Field(..., description="Purpose of this section")
    headline: str = Field(..., description="Section headline")
    supporting_copy: str = Field(..., description="Supporting body copy")
    cta_suggestions: str = Field(..., description="Suggested CTA text/link")


class HomepageStructure(BaseModel):
    hero: HomepageSection
    problem: HomepageSection
    solution: HomepageSection
    features: HomepageSection
    benefits: HomepageSection
    testimonials: HomepageSection
    faq: HomepageSection
    cta: HomepageSection
    footer: HomepageSection


class WebsiteCopy(BaseModel):
    hero_headline: str = Field(..., description="Hero headline text")
    hero_subheadline: str = Field(..., description="Hero subheadline text")
    primary_cta_text: str = Field(..., description="Primary CTA button text")
    secondary_cta_text: str = Field(..., description="Secondary CTA button text")
    about_section_copy: str = Field(..., description="About section body copy")
    services_copy: str = Field(..., description="Services section body copy")
    cta_copy: str = Field(..., description="Final CTA section copy")


class SeoPackage(BaseModel):
    meta_title: str = Field(..., description="SEO Meta Title")
    meta_description: str = Field(..., description="SEO Meta Description")
    seo_keywords: List[str] = Field(..., description="List of primary and secondary keywords")
    search_intent: str = Field(..., description="User search intent description")
    content_recommendations: List[str] = Field(..., description="Recommendations for content optimization")


class UiUxDirection(BaseModel):
    design_style: str = Field(..., description="Overall design style description")
    layout_direction: str = Field(..., description="Layout and grid recommendations")
    visual_hierarchy: str = Field(..., description="Visual hierarchy and spacing tips")
    color_usage: List[str] = Field(..., description="How to apply brand colors based on BrandIdentityPackage")
    typography: List[str] = Field(..., description="Font pairings and scale based on BrandIdentityPackage")
    animations: List[str] = Field(..., description="Micro-interactions and scroll animation suggestions")
    mobile_guidelines: List[str] = Field(..., description="Mobile responsiveness instructions")


class WebsiteBlueprint(BaseModel):
    website_strategy: WebsiteStrategy
    sitemap: List[str]
    homepage_structure: HomepageStructure
    website_copy: WebsiteCopy
    seo_package: SeoPackage
    ui_ux_direction: UiUxDirection
    antigravity_prompt: str = Field(
        ...,
        description="Detailed prompt for Google's Antigravity AI website generator tool"
    )

    estimated_pages: Optional[int] = Field(
        default=None,
        description="Estimated number of website pages"
    )

    recommended_tech_stack: Optional[List[str]] = Field(
        default=None,
        description="Recommended technology stack and integrations"
    )